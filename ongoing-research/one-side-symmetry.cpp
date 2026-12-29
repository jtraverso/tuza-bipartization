#include <algorithm>
#include <vector>
#include <limits>
// Four monochromatic light triples at order 19. See PAIRED-BASES.md.
extern "C" int fflush(void*);
extern "C" int printf(const char*,...);
extern "C" int atoi(const char*);
extern "C" void exit(int);
extern "C" void* memset(void*,int,__SIZE_TYPE__);
int min(int a,int b){return a<b?a:b;}
int max(int a,int b){return a>b?a:b;}
template<class T> void fill(T* s,T* end,int v){while(s!=end)*s++=v;}
#define countr_zero __builtin_ctz
#define popcount __builtin_popcount
template<class T>struct vector{
 void clear(){count=0;}
 T data[1400]; int count=0;
 int size()const{return count;}
 void push_back(T x){if(count==1400)exit(5);data[count++]=x;}
 T operator[](int i)const{return data[i];}
 T* begin(){return data;}
 T* end(){return data+count;}
};

extern "C" int scanf(const char*,...);
#define countl_zero __builtin_clz
#define abort() exit(4)
template<class T,int n> struct array{T d[n];T operator[](int i)const{return d[i];}};
struct Pair{int x,y;};
int read(){int x;if(scanf("%d",&x)!=1)exit(3);return x;}
using M=unsigned;
M bit(int i){return 1u<<i;}
int pc(M s){return popcount(s);}
int n,a,b,xmin,na,nb,va,vb,idx,h;
M R[24],C[24],Ar[24],Br[24],A[5],B[5];
vector<array<int,5>> dual[24];
long long nodes,matrices,rich,ok;
struct State {M pair[2]={};int count[2]={};};
bool check(M x,M y,M z){
    M p=x&y,q=x&z,r=y&z;
    return pc(p)<=2&&pc(q)<=2&&pc(r)<=2&&
    ((!!p+!!q+!!r<2)||pc(p|q|r)==1);
}
bool selected(int i,int j){return i<a?(Ar[i]&Ar[j]):(Br[i-a]&Br[j-a]);}
long long complete,tests;
M g2[24],chosen[5];
vector<Pair> inside;
bool admissible(M t,bool light){
    M u=t;
    int hits=0;
    M seen=0;
    for(;u;u&=u-1){
        int x=countr_zero(u);
        M base=t^bit(x);
        if(!base)abort();
        M w=g2[countr_zero(base)]&g2[31-countl_zero(base)];
        if(!w)continue;
        if(light&&pc(w)>2)return false;
        ++hits;seen|=w;
        for(;w;w&=w-1)if(pc(g2[countr_zero(w)])>pc(g2[x])+2)return false;
    }
    return hits<2||pc(seen)==1;
}
bool augmentTwo(M t,M u){
    M meet=t&u;
    if(pc(meet)!=1)return false;
    const int x=countr_zero(meet);
    for(M a=t^meet;a;a&=a-1){
        int v=countr_zero(a);
        for(M b=(u^meet)&g2[v];b;b&=b-1){
            int w=countr_zero(b);
            M g[24];
            for(int i=0;i<n;i++)
                g[i]=g2[i]|((t&bit(i))?(t^bit(i)):0)|((u&bit(i))?(u^bit(i)):0);
            g[x]&=~(bit(v)|bit(w)); g[v]&=~(bit(x)|bit(w)); g[w]&=~(bit(x)|bit(v));
            vector<M> other;
            for(int group=0;group<2;group++){
                M z=group?u:t;
                for(M p=z;p;p&=p-1){
                    int r=countr_zero(p);
                    for(M q=(p&(p-1))&g[r];q;q&=q-1){
                        int h=countr_zero(q);
                        for(M a=g[r]&g[h];a;a&=a-1){
                            M triangle=bit(r)|bit(h)|(a&-a);
                            for(M old:other)if(pc(triangle&old)<2)return true;
                            other.push_back(triangle);
                        }
                    }
                }
            }
        }
    }
    return false;
}

M selectedPack[14];
bool cheapJ(){
    M g[24];
    for(int i=0;i<n;i++)g[i]=g2[i];
    for(M triangle:selectedPack)
        for(M t=triangle;t;t&=t-1){int i=countr_zero(t);g[i]|=triangle^bit(i);}
    M orig=bit(a)-1;
    auto bad=[&](M side){
        int s=0;
        for(int i=0;i<n;i++)
            s+=pc(g[i]&((side&bit(i))?side:~side));
        return s<=56;
    };
    if(bad(orig))return true;
    for(int i=0;i<n;i++){
        if(bad(orig^bit(i)))return true;
        for(int j=0;j<i;j++)if(bad(orig^bit(i)^bit(j)))return true;
    }
    // Try different greedy triangle packings. A successful one supplies
    // a concrete certificate that the proposed fourteen triangles are not maximum.
    for(unsigned seed=1;seed<=24;seed++){
        M g1[24];
        for(int i=0;i<n;i++)g1[i]=g[i];
        for(int step=0;step<15;step++){
            unsigned value=~0u;
            int s=-1,t=-1,u=-1;
            for(int i=0;i<n;i++)for(M l=g1[i]&(bit(i)-1);l;l&=l-1){
                int j=countr_zero(l);
                for(M t0=g1[i]&g1[j]&(bit(j)-1);t0;t0&=t0-1){
                    int k=countr_zero(t0);
                    unsigned hash=seed*1234567u+step*59483u+i*274177u+j*186815u+k*408471u;
                    hash^=hash>>13; hash*=0x7feb352du;hash^=hash>>16;
                    unsigned cost=(pc(g1[i]&g1[j])+pc(g1[j]&g1[k])+pc(g1[k]&g1[i]))*256+(hash&2047u);
                    if(cost<value){value=cost; s=i;t=j;u=k;}
                }
            }
            if(s<0)break;
            if(step==14)return true;
            g1[s]&=~(bit(t)|bit(u));g1[t]&=~(bit(s)|bit(u));g1[u]&=~(bit(s)|bit(t));
        }
    }
    M side=0;
    int cost=0;
    for(int i=0;i<n;i++)cost+=pc(g[i]);
    cost/=2;
    for(unsigned q=1;q<bit(n-1);q++){
        int i=countr_zero(q);
        M same=g[i]&(side&bit(i)?side:~side);
        cost+=pc(g[i])-2*pc(same);
        side^=bit(i);
        if(cost<=28)return true;
    }
    return false;
}
bool extendPacking(const vector<M>& more,int cnt){
    if(cnt<=0)return !cheapJ();
    for(int i=0;i+cnt<=int(more.size());i++){
        vector<M> next;
        for(int j=i+1;j<int(more.size());j++)
            if(pc(more[i]&more[j])<2&&!augmentTwo(more[i],more[j]))next.push_back(more[j]);
        selectedPack[14-cnt]=more[i];
        if(extendPacking(next,cnt-1))return true;
    }
    return false;
}
void inspect(){
    {
    // In a minimum F cut every internal H neighbor forbids its opposite contacts.
    for(int i=0;i<n;i++){
        M side=i<a?bit(a)-1:((bit(n)-1)^(bit(a)-1));
        M opp=(bit(n)-1)^side, same=g2[i]&side;
        M avail=opp;
        for(M t=same;t;t&=t-1)avail&=~g2[countr_zero(t)];
        if(pc(same)>pc(avail))return;
    }
    }
    ++complete;
    for(int i=0;i<na+nb;i++){
        if(!admissible(chosen[i],true))return;
        for(int j=0;j<i;j++)if(augmentTwo(chosen[i],chosen[j]))return;
        selectedPack[i]=chosen[i];
    }
    ++tests;
    M ban[24]={};
    for(int i=0;i<na+nb;i++)for(M v=chosen[i];v;v&=v-1)ban[countr_zero(v)]|=chosen[i];
    vector<M> more;
    for(int i=0;i<n;i++)for(int j=0;j<i;j++){
        if((g2[i]|ban[i])&bit(j))continue;
        M cand=(bit(j)-1)&~(g2[i]|g2[j]|ban[i]|ban[j]);
        for(;cand;cand&=cand-1){
            M t=bit(i)|bit(j)|bit(countr_zero(cand));
            if(!admissible(t,false))continue;
            bool ok=true;
            for(int d=0;d<na+nb;d++)if(augmentTwo(t,chosen[d]))ok=false;
            if(ok)more.push_back(t);
        }
    }
    if(!extendPacking(more,14-na-nb))return;
    printf("OPEN %d %d %d\n",a,b,idx);
    for(int i=0;i<n;i++)printf("%u ",g2[i]);
    printf("\n");
    exit(1);
}
int required[24];
void add(int start,int need,int room,int sum){
    if(sum>2*room)return;
    if(need<=0&&sum==0)inspect();
    if(!room)return;
    for(int k=start;k+max(1,need)<=int(inside.size());k++){
        auto [i,j]=inside[k];
        if(g2[i]&g2[j])continue;
        g2[i]|=bit(j);g2[j]|=bit(i);
        int paid=(required[i]>0)+(required[j]>0);
        --required[i];--required[j];
        add(k+1,need-1,room-1,sum-paid);
        ++required[i];++required[j];
        g2[i]^=bit(j);g2[j]^=bit(i);
    }
}
void visit(int X){
    ++matrices;
    M g[24]={},possible[24]={};
    for(int i=0;i<a;i++)g[i]=R[i]<<a;
    for(int i=0;i<b;i++)g[a+i]=C[i];
    int places=0;
    for(int i=0;i<n;i++)for(int j=0;j<i;j++)
        if((j<a)==(i<a)&&!selected(i,j)&&!(g[i]&g[j])){
            possible[i]|=bit(j);possible[j]|=bit(i);places++;
        }
    int cap=min(7,h-X); // only new two values of h
    int need=h-X;
    if(cap<0||places<need)return;
    ++rich;
    int used=0;
    for(int i=0;i<n;i++){
        int req=0;
        for(int j=0;j<(i<a?na:nb);j++){
            M t=i<a?A[j]:(B[j]<<a);
            if(!(t&bit(i)))continue;
            t^=bit(i);
            if(!t)abort();
            M w=g[countr_zero(t)]&g[31-countl_zero(t)];
            for(;w;w&=w-1)req=max(req,pc(g[countr_zero(w)])-pc(g[i])-2);
        }
        if(req>pc(possible[i]))return;
        used+=req;required[i]=req;
    }
    if(used>2*cap)return;
    ++ok;
    inside.clear();
    for(int i=0;i<n;i++)for(M t=possible[i]&(bit(i)-1);t;t&=t-1)inside.push_back({i,countr_zero(t)});
    for(int i=0;i<n;i++)g2[i]=g[i];
    add(0,need,cap,used);
}

constexpr int States=625, Impossible=-10000;
constexpr int power[]={1,5,25,125};
struct Column{M mask;int signature,count;};
std::vector<Column> masks;
std::vector<int> signatures;
std::vector<std::vector<M>> automorphisms;
int image[20];
void vertexMaps(const int* relabel,int row,M used){
    if(row==va){
        bool identity=true;
        for(int i=0;i<va;i++)if(i!=image[i])identity=false;
        if(identity)return;
        std::vector<M> map(1<<va);
        for(M mask=1;mask<bit(va);mask++){
            int i=countr_zero(mask);
            map[mask]=map[mask&(mask-1)]|bit(image[i]);
        }
        automorphisms.push_back(map);
        return;
    }
    M mask=0;
    for(int i=0;i<4;i++)if(Ar[row]&bit(i))mask|=bit(relabel[i]);
    for(int i=0;i<va;i++)if(!(used&bit(i))&&Ar[i]==mask){
        image[row]=i;
        vertexMaps(relabel,row+1,used|bit(i));
    }
}
bool canonicalPrefix(int count){
    M key[20];
    for(const auto& map:automorphisms){
        for(int i=0;i<count;i++)key[i]=map[C[i]];
        std::sort(key,key+count);
        for(int i=0;i<count;i++){
            if(key[i]<C[i])return false;
            if(key[i]>C[i])break;
        }
    }
    return true;
}
int nextState[States][States], optimum[20][States], alpha;
int missed[8192], maxByLoss[20][20];
M constraints[4], colMask[20];
int constraintCount;
long long crossingForms=0,completeRectangles=0;

void precompute(){
    int best[States]={};
    for(M mask=0;mask<bit(va);mask++){
        int k=0;
        for(int j=0;j<4;j++){
            M p=mask&A[j];
            if(pc(p)>=2){
                int digit=4;
                if(pc(p)==2){
                    M missing=A[j]^p;
                    digit=1+pc(A[j]&(missing-1));
                }
                k+=power[j]*digit;
            }
        }
        masks.push_back({mask,k,pc(mask)});
        best[k]=max(best[k],pc(mask));
    }
    alpha=best[0];
    int present[States]={};
    for(auto c:masks)present[c.signature]=1;
    for(int k=0;k<States;k++)if(present[k])signatures.push_back(k);
    for(int s=0;s<States;s++)for(int k:signatures){
        int t=0;
        for(int j=0;j<4;j++){
            int d=s/power[j]%5,e=k/power[j]%5;
            if(e&&d){
                if(d==4||d!=e){t=-1;break;}
                d=4;
            }else if(e)d=e;
            t+=d*power[j];
        }
        nextState[s][k]=t;
    }
    for(int s=0;s<States;s++)optimum[0][s]=0;
    for(int left=1;left<n;left++)for(int s=0;s<States;s++){
        int ans=Impossible;
        for(int k:signatures)if(nextState[s][k]>=0)ans=max(ans,best[k]+optimum[left-1][nextState[s][k]]);
        optimum[left][s]=ans;
    }
}
bool partnerRows(){
    constraintCount=0;
    for(M triangle:A){
        if(!triangle)continue;
        int f=-1;
        for(int j=0;j<b;j++)if(pc(C[j]&triangle)>=2){
            if(f>=0){
                if((C[f]&C[j])!=(C[j]&triangle))return false;
                constraints[constraintCount++]=bit(f)|bit(j);
            }
            f=j;
        }
    }
    return true;
}
bool allowedLoss(M lose){
    for(int i=0;i<constraintCount;i++)if(!(constraints[i]&lose))return false;
    return true;
}
void completeU(int row,int left,int first,int X){
    if(left<first*(a-row)||left>(a-row)*b)return;
    if(row==a){
        if(left)return;
        ++completeRectangles;
        visit(X);
        return;
    }
    M needPair=0;
    for(int j=0;j+1<b;j++)if(C[j]==C[j+1])needPair|=bit(j);
    for(M lose=0;lose<bit(b);lose++){
        int used=pc(lose);
        if(used<first||used>left||((lose&needPair)&~(lose>>1))||!allowedLoss(lose))continue;
        M see=(bit(b)-1)^lose;
        R[row]=see;
        for(M m=see;m;m&=m-1)C[countr_zero(m)]|=bit(row);
        completeU(row+1,left-used,used,X);
        for(M m=see;m;m&=m-1)C[countr_zero(m)]^=bit(row);
        R[row]=0;
    }
}
bool possibleInternal(int ell,int u,int target){
    if(ell<u&&constraintCount)return false;
    int allowed[20]={},ww=0;
    for(int i=0;i<va;i++)for(int j=0;j<i;j++)if(!selected(i,j)&&!(R[i]&R[j])){
        ++ww;++allowed[i];++allowed[j];
    }
    int BB=0;
    if(ell>=u)for(int i=0;i<b;i++)for(int j=0;j<i;j++)BB+=!(C[i]&C[j]);
    if(ell==u&&u)BB=min(BB,b-1);
    int budget=0;
    for(int i=0;i<va;i++){
        int req=0;
        for(int j=0;j<na;j++)if(A[j]&bit(i)){
            M pair=A[j]^bit(i);
            M wit=R[countr_zero(pair)]&R[31-countl_zero(pair)];
            for(;wit;wit&=wit-1){
                int w=countr_zero(wit);
                req=max(req,pc(C[w])+max(0,u-ell)-pc(R[i])-2);
            }
        }
        int deg=pc(R[i]);
        if(req>allowed[i]+(deg?min(u,ell/deg):u))return false;
        budget+=req;
    }
    if(budget>2*target)return false;
    if(!u)return ww+BB>=target;
    int best[20];
    std::fill_n(best,b+1,Impossible);
    for(M mask=0;mask<bit(b);mask++){
        int size=pc(mask);
        if(size>ell||!allowedLoss(mask))continue;
        int val=0;
        for(int i=0;i<va;i++)if(!(R[i]&~mask))val++;
        best[size]=max(best[size],val);
    }
    int wU[91],temp[91];
    std::fill_n(wU,ell+1,Impossible);wU[0]=0;
    for(int i=0;i<u;i++){
        std::fill_n(temp,ell+1,Impossible);
        for(int t=0;t<=ell;t++)for(int z=0;z<=min(t,b);z++)temp[t]=max(temp[t],wU[t-z]+best[z]);
        for(int t=0;t<=ell;t++)wU[t]=temp[t];
    }
    int UU=ell>=b?u*(u-1)/2:0;
    return wU[ell]>=0&&ww+BB+UU+wU[ell]>=target;
}
void columns(int col,int first,int s,int edges){
    int u=a-va;
    if(edges+optimum[b-col][s]+u*b<xmin)return;
    if(col==b){
        if(!partnerRows())return;
        ++crossingForms;
        for(int X=xmin;X<=h;X++){
            int ell=u*b+edges-X;
            if(ell>=0&&ell<=u*b&&possibleInternal(ell,u,h-X))completeU(va,ell,0,X);
        }
        return;
    }
    for(int i=first;i<int(masks.size());i++){
        const auto c=masks[i];
        int t=nextState[s][c.signature];
        if(t<0||edges+c.count+optimum[b-col-1][t]+u*b<xmin)continue;
        C[col]=c.mask;
        if(!canonicalPrefix(col+1)){
            C[col]=0;
            continue;
        }
        for(M z=c.mask;z;z&=z-1)R[countr_zero(z)]|=bit(col);
        columns(col+1,i,t,edges+c.count);
        for(M z=c.mask;z;z&=z-1)R[countr_zero(z)]^=bit(col);
        C[col]=0;
    }
}
int main(int argc,char** argv){
    if(argc<2||argc>3)return 2;
    n=19;h=atoi(argv[1])-42;xmin=h-7;
    if(h!=58&&h!=59)return 2;
    for(idx=0;idx<16;idx++){
        fill(Ar,Ar+24,0);fill(Br,Br+24,0);
        na=read();va=read();
        for(int i=0;i<va;i++)Ar[i]=read();
        nb=read();vb=read();
        if(na!=4||nb||vb)return 3;
        if((argc==3&&idx!=atoi(argv[2]))||idx==15)continue;
        fill(A,A+5,0);
        for(int i=0;i<va;i++)for(int j=0;j<na;j++)if(Ar[i]&bit(j))A[j]|=bit(i);
        for(int j=0;j<na;j++)chosen[j]=A[j];
        masks.clear();signatures.clear();
        precompute();
        automorphisms.clear();
        if(va-alpha<6){
            int relabel[]={0,1,2,3};
            do {vertexMaps(relabel,0,0);}while(std::next_permutation(relabel,relabel+4));
        }
        for(a=va;a<n;a++){
            b=n-a;
            if(b*(a-va+alpha)+8<xmin)continue;
            crossingForms=completeRectangles=matrices=rich=ok=complete=tests=0;
            columns(0,0,0,0);
            printf("ROW e=%d idx=%d side=%d support=%lld rect=%lld complete=%lld tests=%lld\n",
                   h+42,idx,a,crossingForms,completeRectangles,complete,tests);
            fflush(nullptr);
        }
        printf("PASS e=%d idx=%d\n",h+42,idx);
        fflush(nullptr);
    }
}
