// All minimum-degree histories, with a canonical tie condition. Orders at most 15. Targets s=10.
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
enum {N=15};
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
static int budget;
static int search(int n,int goal){
    if(budget>=0 && budget--==0){budget=0;return 0;}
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
            if(t>0 && t<best){best=t;u=i;v=j;if(best==1)break;}
        }
    }
    if(cap<3*goal||u<0)return 0;
    A[u]^=1u<<v; A[v]^=1u<<u;
    int ok=0;
    each(a,A[u]&A[v]){
        int k=bit(a);
        A[u]^=1u<<k;A[v]^=1u<<k; A[k]^=(1u<<u)|(1u<<v);
        ok=search(n,goal-1);
        A[u]^=1u<<k;A[v]^=1u<<k; A[k]^=(1u<<u)|(1u<<v);
        if(ok)break;
    }
    if(!ok)ok=search(n,goal);
    A[u]^=1u<<v; A[v]^=1u<<u;
    return ok;
}
static int pack(int n,int goal){
    budget=n==N?-1:2000;
    return search(n,goal);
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


// For each exact degree sequence, consecutive rises force a clique of new vertices.
// Use only new edges and spokes to old vertices to pack triangles there.
static int gain[6][16],required[16][16][128],fee[16][16][128];
static int hall(int s,int t,int m){
    if(s<2)return 0;
    // Turan bound for a graph with clique number w.
    int h=s*(s-1)/2;
    for(int w=2;w<=s;w++){
        int singles=0;
        for(int j=0;j<w;j++){int u=(s+j)/w;singles+=u*(u-1)/2;}
        h=min(h,singles+max(0,(w*t-m+w-2)/(w-1)));
    }
    return h;
}
static void forecast(int m,int d,int e,int j,int f,int E,int L,int run,int p){
    if(j==N){
        if(E!=62)return;
        int *a=&required[m][d][e],*b=&fee[m][d][e];
        *a=max(*a,10-p+1);
        *b=max(*b,L);
        return;
    }
    int top=min(f+1,2*E/(j-1));
    // For fixed f, the largest choice without a rise dominates the smaller
    // choices only if their later rises are also accounted for. Enumerate all.
    for(int z=top;z>=0;z--){
        int s=z==f+1?run+1:1;
        int c=max(0,2*(z-(j-m))-m);
        int cost=max(gain[s][c],hall(s,z-(j-m),m));
        if(s>1)cost-=max(gain[s-1][c],hall(s-1,z-(j-m),m));
        forecast(m,d,e,j+1,z,E+z,L+z/2,s,p+cost);
    }
}
static void initTail(int k){static int last; if(last==N)return;last=N;
    for(int s=1;s<=5;s++)for(int a=0;a<16;a++){
        int h=a ? s/2 : 0;
        // Take a fixed matching. With more common neighbors use a path
        // or the whole clique by the greedy edge coloring bound.
        if(a>=2)h=max(h,s-1);
        if(a>=2*s-3)h=s*(s-1)/2;
        if(s>=3)h=max(h,1);
        if(s==5)h=max(h,2);
        gain[s][a]=h;
    }
    for(int m=k;m<N;m++)for(int e=0;e<=m*(m-1)/2;e++)
        for(int d=0;d<=min(m,2*e/(m-1));d++)
            forecast(m,d,e,m+1,d,e+d,d/2,1,0);
}
static int walk(int n,int e){
    if(n<10||n>15)return 0;
    c[n]++;
    int delta=n;Mask low=0;
    for(int i=0;i<n;i++){
        int d=pc(A[i]);
        if(d>9 || d+15-n<7)return 1;
        if(d<delta){low=0;delta=d;}
        if(d==delta)low|=1u<<i;
    }
    if(n==N && (delta!=7 || pc(low)!=2))return 1;
    if(n<N && e+7+9*(14-n)<62)return 1;
    int D=n==N?0:min(2*e/(n-1),delta+(pc(low)<=delta+1));

    int R=required[n][D][e]-1;
    if(R<0)return 1;
    int witness=greedy(n);
    if(witness>R)return 1;
    if(n==N){
        int b=bestCut(n,e,17);
        if(b<=17)return 1;
        return pack(n,11);
    }
    if(pack(n,R+1))return 1;
    if(witness<R && pack(n,R))witness=R;
    int stop=17-fee[n][D][e];
    int cost=stop>=0 ? bestCut(n,e,stop) : e;
    if(cost+fee[n][D][e]<=17)return 1;
    c[16+n]++;
    for(int d=D;d>=0;--d){
        if(required[n][d][e]<=witness || cost+fee[n][d][e]<=17)return 1;
        Mask must=d>delta?low:0,eq=0;
        for(int i=0;i<n;i++)if(pc(A[i])==d)eq|=1u<<i;
        Mask opt=((1u<<n)-1)^must;
        int a=pc(must),take=d-a;
        for(Mask s=opt;;s=(s-1)&opt){
            if(pc(s)==take){
                Mask set=s|must,ties=must|(eq&~set);
                if(ties){
                    int score=0;
                    each(u,set)score+=pc(A[bit(u)]&set);
                    each(u,ties){
                        int i=bit(u);
                        int rank=pc(A[i]&ties)+((set>>i)&1u);
                        if(rank<a)goto next;
                        if(rank==a){
                            int v=2*pc(A[i]&set)*((set>>i)&1u);
                            each(b,A[i])v+=pc(A[bit(b)]&A[i]);
                            if(v<score)goto next;
                        }
                    }
                }
                c[32]++;
                int h=witness;
                for(Mask u=set;u;){
                    int i=bit(u);u&=u-1;
                    Mask t=u&leave[n][i];
                    if(t){u^=t&-t;h++;}
                }


                int dn=min(d+1,2*(e+d)/n);
                if(required[n+1][dn][e+d]>h){
                    A[n]=set;
                    each(u,set)A[bit(u)]|=1u<<n;
                    if(!walk(n+1,e+d))return 0;
                    each(u,set)A[bit(u)]^=1u<<n;
                }
            }
            next: if(!s)break;
        }
    }
    return 1;
}
EXPORT int verify(const unsigned char *data,int count,int k,int target,Count *stats){
    c=stats;
    if(k!=10||target!=N)return -1;

    initTail(k);
    for(int e=62;e<=62;e++)required[N][0][e]=10+1;
    for(int m=k;m<=N;m++)for(int e=0;e<=m*(m-1)/2;e++)for(int i=1;i<=m;i++){
        required[m][i][e]=max(required[m][i][e],required[m][i-1][e]);
        fee[m][i][e]=max(fee[m][i][e],fee[m][i-1][e]);
    }
    for(int r=0;r<count;r++){
        if(data[0]!=63+k)return -2;
        for(int i=0;i<16;i++){A[i]=0;chosen[i]=0;}
        int e=0,p=0;
        for(int j=1;j<k;j++)for(int i=0;i<j;i++,p++){
            int code=data[1+p/6]-63;
            if(code<0||code>63)return -3;
            if(code&(32>>(p%6))){A[i]|=1u<<j; A[j]|=1u<<i;e++;}
        }
        if(!walk(k,e))return r+1;
        data+=1+(p+5)/6;
    }
    return 0;
}
