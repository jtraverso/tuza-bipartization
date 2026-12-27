#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
// All minimum-degree histories, with a canonical tie condition. Target order 14.
// Adapted from ongoing-research/orden17/walkg.c at 668df37 in tuza-bipartization.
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
static Mask A[17],leave[17][17],chosen[17];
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
// Reuse independent witnesses across extensions of the SAME prefix.
// Delete triangles through its newest vertex and release their base edges.
typedef struct {Mask row[17]; int base;} Spare;
#define CACHE 24
static Spare bank[17][CACHE],recent;
static int len[17];
static void save(int n,int goal){
    if(n<=10||len[n-1]==CACHE)return;
    Spare *s=&bank[n-1][len[n-1]++];
    s->base=goal-recent.base;
    for(int i=0;i<n-1;i++)s->row[i]=(leave[n][i] & ((1u<<(n-1))-1)) | recent.row[i];
}
static inline int extend(const Mask *F,Mask u,int h){
    while(u){
        int i=bit(u);u&=u-1;Mask t=u&F[i];
        if(t){u^=t&-t;h++;}
    }
    return h;
}
static int search(int n,int goal){
    if(budget>=0 && budget--==0){budget=0;return 0;}
    if(goal==0){
        recent.base=0;
        for(int i=0;i<n;i++){leave[n][i]=A[i];recent.row[i]=0;}
        return 1;
    }
    int cap=0,u=-1,v=-1,best=n+1;
    // If a vertex cannot use its full degree, charge it before branching.
    for(int i=0;i<n;i++)cap+=pc(A[i])/2;
    if(cap<3*goal)return 0;
    int slack=cap-3*goal;
    if(slack==0){
        for(int i=0;i<n;i++)if(!(pc(A[i])&1)){
            each(a,A[i]){
                int j=bit(a),t=pc(A[i]&A[j]);
                if(t<best){best=t;u=i;v=j;if(!t)return 0;}
            }
            if(best==1)break;
        }
    }
    if(u<0)
    for(int i=0;i<n;i++){

        if(best<=1)continue;
        each(a,A[i]&(~1u<<i)){
            int j=bit(a),t=pc(A[i]&A[j]);
            if(t>0 && t<best){best=t;u=i;v=j;if(!best)break;}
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
        if(ok){
            if(u==n-1||v==n-1||k==n-1){
                int i=u==n-1?k:u,j=v==n-1?k:v;
                recent.row[i]|=1u<<j;recent.row[j]|=1u<<i;recent.base++;
            }
            break;
        }
    }
    if(!ok && slack>=((pc(A[u])&1)+(pc(A[v])&1)))ok=search(n,goal);
    A[u]^=1u<<v; A[v]^=1u<<u;
    return ok;
}
static int pack(int n,int goal){
    budget=n==N?-1:110;
    return search(n,goal);
}
// Store all parent cuts by internal cost and optimize the new vertex separately.
static int made[16],head[16][110],linkcut[16][8192],floorcost[16];
static Mask cutmask[16][8192];
static int fromParent(int n,int e,int stop){
    int m=n-1,d=pc(A[m]);
    Mask U=(1u<<m)-1;
    if(!made[m]){
        int cost=e-d;
        Mask S=0;
        for(int t=0;t<=cost;t++)head[m][t]=-1;
        floorcost[m]=cost;
        for(int j=0;j<(1<<(m-1));j++){
            if(j){
                int v=bit(j);
                int change=2*pc(A[v]&S)-pc(A[v]&U);
                cost+=(S>>v&1)?-change:change;
                S^=1u<<v;
            }
            cutmask[m][j]=S;
            linkcut[m][j]=head[m][cost];head[m][cost]=j;
            floorcost[m]=min(cost,floorcost[m]);
        }
        made[m]=1;
    }
    int best=e+1;
    for(int t=floorcost[m];t<best&&t<=e-d;t++)
      for(int j=head[m][t];j>=0;j=linkcut[m][j]){
        Mask S=cutmask[m][j];
        int z=pc(S&A[m]),value=t+min(z,d-z);
        if(value<best){
            chosen[n]=S|((Mask)(2*z<d)<<m);
            best=value;
            if(best<=stop || best==t)return best;
        }
      }
    return best;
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
static int gain[7][17];
static unsigned char need[17][17][128][128];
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
        for(int b=0;b<=e;b++){
            int r=need[N][f][E][min(105,b+L)];
            unsigned char *cell=&need[m][d][e][b];
            *cell=max(*cell,r-p);
        }
        return;
    }
    int top=min(f+1,2*E/(j-1));
    // For fixed f, the largest choice without a rise dominates the smaller
    // choices only if their later rises are also accounted for. Enumerate all.
    for(int z=top;z>=0;z--){
        int s=z==f+1?run+1:1;
        int h=j+1-s,t=z+1-s; int c=max(0,2*t-h);
        int cost=max(gain[s][c],hall(s,t,h));
        if(s>1)cost-=max(gain[s-1][c],hall(s-1,t,h));
        forecast(m,d,e,j+1,z,E+z,L+z/2,s,p+cost);
    }
}
static void initTail(int k){static int last; if(last==N)return;last=N;
    {FILE*f=fopen(getenv("NEED"),"r");int E,s,B,dl;
     if(!f)exit(2);
     while(fscanf(f,"%d %d %d %d",&E,&s,&B,&dl)==4)for(int d=dl;d<=dl;d++)for(int b=max(0,B+1);b<=105;b++)need[N][d][E][b]=max(need[N][d][E][b],s+1);
     fclose(f);}
    for(int s=1;s<=6;s++)for(int a=0;a<16;a++){
        int h=a ? s/2 : 0;
        // Take a fixed matching. With more common neighbors use a path
        // or the whole clique by the greedy edge coloring bound.
        if(a>=2)h=max(h,s-1);
        if(a>=2*s-3)h=s*(s-1)/2;
        if(s>=3)h=max(h,1);
        if(s>=5)h=max(h,2);if(s==6)h=max(h,4);
        gain[s][a]=h;
    }
    for(int m=k;m<N;m++)for(int e=0;e<=m*(m-1)/2;e++)
        for(int d=0;d<=min(m,2*e/(m-1));d++)
            forecast(m,d,e,m+1,d,e+d,d/2,1,0);
}
static long nfail,nf0;static FILE*ff;
#ifndef BUD
#define BUD 60
#endif
#ifndef PREP
#define PREP 1
#endif
static int walk(int n,int e,int lower){
    if(n<10||n>N||n>16)return 0;
    c[n]++;
    int delta=n;Mask low=0;
    for(int i=0;i<n;i++){
        int d=pc(A[i]);
        if(d<delta){low=0;delta=d;}
        if(d==delta)low|=1u<<i;
    }
    int D=n==N?delta:min(2*e/(n-1),delta+(pc(low)<=delta+1));
    unsigned char *req=need[n][D][e];
    if(req[e]<=lower)return 1;
    int witness=greedy(n),g=max(lower,witness);
    if(req[e]<=g)return 1;
    { // Try inherited cuts and bounded witness search first.
        Mask S=chosen[n-1];
        for(int pass=0;pass<4;pass++){int ch=0;for(int i=0;i<n;i++){int d=pc(A[i]),b=pc(A[i]&S);if((S>>i&1)?2*b>d:2*b<d){S^=1u<<i;ch++;}}if(!ch)break;}
        int x=0;each(a,S)x+=pc(A[bit(a)]&~S);
        int tg=req[e-x]; if(tg<=g)return 1;
        budget=BUD; if(search(n,tg)){save(n,tg);return 1;}
    }

    int stop=0;
    while(stop<e&&req[stop+1]<=g)stop++;
    int B=n>=11?fromParent(n,e,stop):bestCut(n,e,stop);
    int target=req[B];
    if(target<=g)return 1; if(pack(n,target)){save(n,target);return 1;}
    if(n==N){nfail++;static int seen[130][17][64];if(seen[e][delta][B]!=1){ // Recover the packing number for a failed assertion.
            int nv=target-1;while(!pack(n,nv))nv--;
            if(seen[e][delta][B]==0||nv+1<seen[e][delta][B]){seen[e][delta][B]=nv+1;fprintf(ff,"%d %d %d %d",e,nv,delta,B);for(int i=0;i<n;i++)fprintf(ff," %x",A[i]);fprintf(ff,"\n");fflush(ff);}}
            return nfail-nf0<300;}
    if(target-1>witness && pack(n,target-1)){witness=target-1;save(n,witness);}
    g=max(g,witness);
    c[17+n]++;
    len[n]=0;made[n]=0;
    Mask prev[17];
    for(int i=0;i<n;i++){prev[i]=0;for(int j=i-1;j>=0;j--)if(((A[i]^A[j])&~(1u<<i)&~(1u<<j))==0){prev[i]=1u<<j;break;}}
    Mask tw=0;for(int i=0;i<n;i++)if(prev[i])tw|=1u<<i;
    for(int d=D;d>=0;--d){
        if(need[n][d][e][B]<=g)return 1;
        Mask must=d>delta?low:0,eq=0;
        for(int i=0;i<n;i++)if(pc(A[i])==d)eq|=1u<<i;
        Mask opt=((1u<<n)-1)^must;
        int a=pc(must),take=d-a;
        for(Mask s=opt;;s=(s-1)&opt){
            if(pc(s)==take){
                Mask set=s|must,ties=must|(eq&~set);
                each(tt,set&tw)if(!(prev[bit(tt)]&set))goto next;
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
                c[34]++;
                int h=witness;
                for(Mask u=set;u;){
                    int i=bit(u);u&=u-1;
                    Mask t=u&leave[n][i];
                    if(t){u^=t&-t;h++;}
                }
                // Charge the spokes only once. Recompute on the enlarged core.
                int u=n+1==N?d:min(d+1,2*(e+d)/n);
                int inside=pc(set&chosen[n]);
                int newB=B+min(inside,d-inside);
                h=max(h,g);
                int aim=need[n+1][u][e+d][newB];
                for(int l=0;l<len[n]&&h<aim;l++){
                    Spare *p=&bank[n][l];
                    h=max(h,extend(p->row,set,p->base));
                }
                if(aim>h){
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

int main(int ac,char**av){ // N stride offset maxsec failures < order-10 graph6
    if(ac!=6||atoi(av[1])!=14||!getenv("NEED"))return 2;
    N=atoi(av[1]);long stride=atol(av[2]),off=atol(av[3]);double lim=atof(av[4]);static Count st[40];c=st;int k=10;
    ff=fopen(av[5],"a"); if(!ff)return 2; initTail(k);
    for(int m=k;m<N;m++)for(int e=0;e<=m*(m-1)/2;e++)for(int d=0;d<=m;d++){
        unsigned char *a=need[m][d][e];
        for(int b=0;b<=e;b++){ if(d)a[b]=max(a[b],need[m][d-1][e][b]); if(b)a[b]=max(a[b],a[b-1]); }
    }
    char L[64];long i=0,cnt=0;clock_t t0=clock(),tl=t0;double worst=0;
    while(fgets(L,64,stdin)){
        if(i++%stride!=off)continue;
        for(int q=0;q<17;q++){A[q]=0;chosen[q]=0;}
        int e=0,p=0;
        for(int j=1;j<k;j++)for(int q=0;q<j;q++,p++){int code=L[1+p/6]-63;if(code&(32>>(p%6))){A[q]|=1u<<j;A[j]|=1u<<q;e++;}}
        cnt++;
        nf0=nfail;
        if(!walk(k,e,0))return 1;
        clock_t t=clock();double w=(double)(t-tl)/CLOCKS_PER_SEC;tl=t;if(w>worst)worst=w;if(w>1.0){L[strcspn(L,"\n")]=0;printf("slow %s e=%d %.1fs\n",L,e,w);fflush(stdout);}
        if((double)(t-t0)/CLOCKS_PER_SEC>lim){printf("TIMEOUT\n");break;}
    }
    printf("N=%d roots %ld of %ld read failures %ld seconds %.1f worst %.2f ext %llu visits",N,cnt,i,nfail,(double)(clock()-t0)/CLOCKS_PER_SEC,worst,st[34]);
    for(int q=10;q<=N;q++)printf(" %llu",st[q]);printf(" continued");for(int q=10;q<=N;q++)printf(" %llu",st[17+q]);printf("\n");
}
