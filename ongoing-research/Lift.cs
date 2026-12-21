// Exact small-order test for the residual implication. No external libraries.
using System;
using System.IO;
using System.IO.Compression;
class Lift {
    static readonly int[] pc=new int[65536], bit=new int[65536], cut=new int[65536];
    static readonly int[] adj=new int[16], free=new int[16];
    static readonly int[] counts={1,1,2,4,11,34,156,1044,12346,274668,12005168};
    static int target;
    static readonly long[] active=new long[17], passed=new long[17];
    static readonly int[][] keep=new int[17][];
    static long total,dense,live,hard,failed,children;
    static int greedy(int n) {
        Array.Copy(adj,free,n);
        int r=0;
        for(int i=0;i<n;i++) {
            int a=free[i]&(-2<<i);
            while(a!=0) {
                int j=bit[a&-a];
                a&=a-1;
                int both=a&free[j];
                if(both==0)continue;
                int t=both&-both,k=bit[t];
                a^=t;
                free[i]^=(1<<j)|t;
                free[j]^=(1<<i)|t;
                free[k]^=(1<<i)|(1<<j);
                ++r;
            }
        }
        return r;
    }
    // A packing either skips the chosen edge or uses one of its common neighbors.
    static bool pack(int n,int goal) {
        if(goal<=0)return true;
        int cap=0,u=-1,v=-1,best=n;
        for(int i=0;i<n;i++) {
            cap+=pc[adj[i]]/2;
            if(best<=1)continue;
            for(int a=adj[i]&(-2<<i);a!=0;a&=a-1) {
                int j=bit[a&-a],t=pc[adj[i]&adj[j]];
                if(t<best){u=i;v=j;best=t;if(best==0)break;}
            }
        }
        if(cap<3*goal || u<0)return false;
        adj[u]^=1<<v; adj[v]^=1<<u;
        bool ok=false;
        for(int a=adj[u]&adj[v];a!=0&&!ok;a&=a-1) {
            int k=bit[a&-a];
            adj[u]^=1<<k; adj[v]^=1<<k; adj[k]^=(1<<u)|(1<<v);
            ok=pack(n,goal-1);
            adj[u]^=1<<k; adj[v]^=1<<k; adj[k]^=(1<<u)|(1<<v);
        }
        if(!ok)ok=pack(n,goal);
        adj[u]^=1<<v; adj[v]^=1<<u;
        return ok;
    }
    static int internalCost(int n,int e,int stop) {
        int best=e;
        for(int s=1;s<(1<<(n-1));s++) {
            int a=s&(s-1),i=bit[s^a];
            cut[s]=cut[a]+pc[adj[i]]-2*pc[adj[i]&a];
            best=Math.Min(best,e-cut[s]);
            if(best<=stop)break;
        }
        return best;
    }
    static void check(int n,int e,int lower) {
        total++;
        int limit=e-n*(n-1)/4;
        if(limit<=lower)return;
        dense++;
        int g=Math.Max(lower,greedy(n));
        if(g>=limit)return;
        live++;
        int b=internalCost(n,e,2*g);
        if(b<=2*g)return;
        hard++;
        if(!pack(n,Math.Min(limit,(b+1)/2))) {
            failed++;
            if(failed<=8)Console.WriteLine("CANDIDATE n={0} e={1} b={2} adj={3}",n,e,b,String.Join(",",adj));
        }
    }
    static void extend(int n,int e,int lower) {
        if(n==target){check(n,e,lower);return;}
        active[n]++;
        int delta=n;
        for(int i=0;i<n;i++)delta=Math.Min(delta,pc[adj[i]]);
        int maxD=Math.Min(delta+1,2*e/(n-1));
        int g=lower,b=e,basePack=0;
        for(int d=maxD;d>=0;d--) {
            int f=d,edges=e+d,loss=d/2;
            for(int m=n+1;m<target;m++) {
                f=Math.Min(f+1,2*edges/(m-1));
                edges+=f; loss+=f/2;
            }
            int lim=edges-target*(target-1)/4;
            if(lim<=g)return;
            if(d==maxD) {
                basePack=greedy(n);
                g=Math.Max(lower,basePack);
                if(lim<=g)return;
                b=internalCost(n,e,2*g-loss);
                if(b+loss<=2*g)return;
                if(pack(n,Math.Min(lim,(b+loss+1)/2)))return;
                passed[n]++;
                Array.Copy(free,keep[n],n);
            }
            if(b+loss<=2*g||lim<=g)return;
            int must=0;
            for(int i=0;i<n;i++)if(pc[adj[i]]<d)must|=1<<i;
            int opt=((1<<n)-1)^must;
            for(int s=opt;;s=(s-1)&opt) {
                if(pc[s]+pc[must]==d) {
                    children++;
                    int set=s|must,lo=0;
                    for(int a=set;a!=0;) {
                        int i=bit[a&-a]; a&=a-1;
                        int t=a&keep[n][i];
                        if(t!=0){a^=t&-t;lo++;}
                    }
                    lo=Math.Max(g,lo+basePack);
                    if(lim>lo && b+loss>2*lo) {
                        adj[n]=set;
                        for(int i=0;i<n;i++)if((set&(1<<i))!=0)adj[i]|=1<<n;
                        extend(n+1,e+d,lo);
                        for(int i=0;i<n;i++)adj[i]&=~(1<<n);
                    }
                }
                if(s==0)break;
            }
        }
    }
    public static int Main(string[] args) {
        for(int x=1;x<65536;x++)pc[x]=pc[x>>1]+(x&1);
        for(int x=2;x<65536;x*=2)bit[x]=1+bit[x>>1];
        int n=int.Parse(args[0]);
        target=int.Parse(args[1]);
        if(n<2||n>10||target<n||target>16)throw new Exception();
        for(int i=0;i<16;i++)keep[i]=new int[16];
        long rows=0;
        Stream stream=File.OpenRead("graph"+n+".g6"+(n==10?".gz":""));
        if(n==10)stream=new GZipStream(stream,CompressionMode.Decompress);
        using(var reader=new StreamReader(stream)) {
            string s;
            while((s=reader.ReadLine())!=null) {
                if(s.Length!=1+(n*(n-1)/2+5)/6||s[0]!=n+63)throw new Exception("graph6");
                Array.Clear(adj,0,16);
                int e=0,p=0;
                for(int j=1;j<n;j++)for(int i=0;i<j;i++,p++) {
                    int code=s[1+p/6]-63;
                    if(code<0||code>63)throw new Exception("alphabet");
                    if((code&(32>>(p%6)))!=0){adj[i]|=1<<j;adj[j]|=1<<i;e++;}
                }
                extend(n,e,0);
                rows++;
                if(rows%1000000==0 && target>=13)Console.WriteLine("{0} rows, {1} live, {2} generated, {3} checked",rows,passed[n],children,total);
            }
        }
        for(int i=n;i<target;i++)Console.WriteLine("stage {0}: {1} -> {2}",i,active[i],passed[i]);
        if(rows!=counts[n])throw new Exception("catalogue size");
        Console.WriteLine("n={0} rows={1} parents={2} extensions={3} tested={4} density={5} afterGreedy={6} exactDFS={7} failures={8}",target,rows,passed[n],children,total,dense,live,hard,failed);
        return failed>0?1:0;
    }
}
