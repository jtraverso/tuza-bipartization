// All minimum-degree histories, with a canonical tie condition. Orders at most 14.
#ifdef _WIN32
#define EXPORT __declspec(dllexport)
int entry(void *h, unsigned int why, void *arg){return 1;}
#else
#define EXPORT
#endif
typedef unsigned long long Count;
typedef unsigned int Mask;
#define pc(x) __builtin_popcount(x)
#define bit(x) __builtin_ctz(x)
#define each(a,set) for(Mask a=(set);a;a&=a-1)
static int min(int x,int y){return x<y?x:y;}
static int max(int x,int y){return x>y?x:y;}
static int N,T;
static Mask A[16],leave[16][16],chosen[16];
static Count *c;
static int greedy(int n){
    Mask *F=leave[n]; int r=0;
    for(int i=0;i<n;++i)F[i]=A[i];
    for(int i=0;i<n;++i){
        Mask a=F[i] & (~1u<<i);
        while(a){
            int j=bit(a); a&=a-1;
            Mask t=a&F[j];
            if(!t)continue;
            int k=bit(t);
            a^=1u<<k;
            F[i]^=(1u<<j)|(1u<<k);
            F[j]^=(1u<<i)|(1u<<k);
            F[k]^=(1u<<i)|(1u<<j);
            ++r;
        }
    }
    return r;
}
// Return a witness and retain its unused edges.
static int pack(int n,int goal){
    if(goal==0){
        for(int i=0;i<n;i++)leave[n][i]=A[i];
        return 1;
    }
    int cap=0,u=-1,v=-1,best=n;
    for(int i=0;i<n;i++){
        cap+=pc(A[i])/2;
        if(best<=1)continue;
        each(a,A[i]&(~1u<<i)){
            int j=bit(a),t=pc(A[i]&A[j]);
            if(t<best){best=t;u=i;v=j;if(!best)break;}
        }
    }
    if(cap<3*goal||u<0)return 0;
    A[u]^=1u<<v; A[v]^=1u<<u;
    int ok=0;
    each(a,A[u]&A[v]){
        int k=bit(a);
        A[u]^=1u<<k;A[v]^=1u<<k; A[k]^=(1u<<u)|(1u<<v);
        ok=pack(n,goal-1);
        A[u]^=1u<<k;A[v]^=1u<<k; A[k]^=(1u<<u)|(1u<<v);
        if(ok)break;
    }
    if(!ok)ok=pack(n,goal);
    A[u]^=1u<<v; A[v]^=1u<<u;
    return ok;
}
static int bestCut(int n,int e,int stop){
    // Try a local improvement from the inherited cut first.
    Mask S=chosen[n-1]; int cross=0;
    for(int pass=0;pass<3;pass++){
        int changes=0;
        for(int i=0;i<n;i++){
            int d=pc(A[i]),b=pc(A[i]&S);
            if((S>>i&1)?2*b>d:2*b<d){S^=1u<<i;changes++;}
        }
        if(!changes)break;
    }
    each(a,S)cross+=pc(A[bit(a)]&~S);
    if(e-cross<=stop)return e-cross;
    chosen[n]=S;
    // Gray code. One vertex flips each step, vertex n-1 fixed.
    int x=0; S=0;
    for(unsigned j=1;j<(1u<<(n-1));j++){
        int v=bit(j),gain=pc(A[v])-2*pc(A[v]&S);
        x+=(S>>v&1)?-gain:gain; S^=1u<<v;
        if(x>cross){cross=x;chosen[n]=S;if(e-x<=stop)break;}
    }
    return e-cross;
}
static int walk(int n,int e,int lower){
    c[n]++;
    int delta=n;Mask low=0;
    for(int i=0;i<n;i++){
        int d=pc(A[i]);
        if(d<delta){low=0;delta=d;}
        if(d==delta)low|=1u<<i;
    }
    int D=n==N?0:delta+(pc(low)<=delta+1);
    int g=0,witness=0,B=0;
    for(int d=D;d>=0;--d){
        int f=d,E=e+d,L=d/2;
        for(int j=n+1;j<N;j++){
            f=min(f+1,2*E/(j-1));
            E+=f; L+=f/2;
        }
        int limit=E-T;
        if(limit<=lower)return 1;
        if(d==D){
            witness=greedy(n);
            g=max(lower,witness);
            if(limit<=g)return 1;
            if(limit<=g+1 && pack(n,limit))return 1;
            B=bestCut(n,e,2*g-L);
            if(B+L<=2*g)return 1;
            int need=min(limit,(B+L+1)/2);
            if((need!=limit||limit>g+1) && pack(n,need))return 1;
            if(n==N)return 0;
            if(need-1>witness && pack(n,need-1))witness=need-1;
            g=max(witness,g);
            c[16+n]++;
        }
        if(limit<=g||B+L<=2*g)return 1;
        Mask must=d>delta?low:0,eq=0;
        for(int i=0;i<n;i++)if(pc(A[i])==d)eq|=1u<<i;
        Mask opt=((1u<<n)-1)^must;
        int a=pc(must),take=d-a;
        for(Mask s=opt;;s=(s-1)&opt){
            if(pc(s)==take){
                Mask set=s|must,ties=must|(eq&~set);
                if(a>=2){
                    each(u,ties){
                        int i=bit(u);
                        if(pc(A[i]&ties)+((set>>i)&1u)<(unsigned)a)goto next;
                    }
                }
                c[32]++;
                int h=witness;
                for(Mask u=set;u;){
                    int i=bit(u);u&=u-1;
                    Mask t=u&leave[n][i];
                    if(t){u^=t&-t;h++;}
                }
                if(limit>h && B+L>2*h){
                    A[n]=set;
                    each(u,set)A[bit(u)]|=1u<<n;
                    if(!walk(n+1,e+d,max(h,g)))return 0;
                    each(u,set)A[bit(u)]^=1u<<n;
                }
            }
            next: if(!s)break;
        }
    }
    return 1;
}
// Input is concatenated graph6 records without line separators.
EXPORT int verify(const unsigned char *data,int count,int k,int target,Count *stats){
    c=stats;N=target;T=N*(N-1)/4;
    if(k<2||k>10||N<k||N>14)return -1;
    for(int r=0;r<count;r++){
        if(data[0]!=63+k)return -2;
        for(int i=0;i<16;i++){A[i]=0;chosen[i]=0;}
        int e=0,p=0;
        for(int j=1;j<k;j++)for(int i=0;i<j;i++,p++){
            int code=data[1+p/6]-63;
            if(code<0||code>63)return -3;
            if(code&(32>>(p%6))){A[i]|=1u<<j; A[j]|=1u<<i;e++;}
        }
        if(!walk(k,e,0))return r+1;
        data+=1+(p+5)/6;
    }
    return 0;
}
