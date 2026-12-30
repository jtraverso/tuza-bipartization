// Four monochromatic light triples at order 19. Indices 16 to 24. See TWO-LAYERS-19.md.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdio>
#include <cstdlib>
#include <vector>

using std::min;
using std::max;
using std::vector;
using std::array;
using std::popcount;
using std::countr_zero;
using std::countl_zero;

struct Pair{int x,y;};
using M=unsigned;
M bit(int i){return 1u<<i;}
int pc(M s){return popcount(s);}
int n,a,b,xmin,na,nb,va,vb,idx,crossingTarget,leaveSize=59;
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
    if(X!=crossingTarget)return;
    ++matrices;
    M g[24]={},possible[24]={};
    for(int i=0;i<a;i++)g[i]=R[i]<<a;
    for(int i=0;i<b;i++)g[a+i]=C[i];
    int places=0;
    for(int i=0;i<n;i++)for(int j=0;j<i;j++)
        if((j<a)==(i<a)&&!selected(i,j)&&!(g[i]&g[j])){
            possible[i]|=bit(j);possible[j]|=bit(i);places++;
        }
    int need=leaveSize-X;
    int cap=min(7,need);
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

constexpr M triples[2]={7,25};
struct Witnesses {
    M pair[2]={};
    int count[2]={};
};
bool addWitness(Witnesses& stats,M mask,bool repeat) {
    for(int i=0;i<2;i++){
        M picks=mask&triples[i];
        if(pc(picks)<2)continue;
        if(stats.count[i]&&(!repeat||stats.count[i]>=2||pc(picks)!=2||stats.pair[i]!=picks))
            return false;
        stats.pair[i]=picks;
        ++stats.count[i];
    }
    return true;
}
struct Contact {
    array<M,6> masks;
    Witnesses witnesses;
    int edges, extra, center;
};
vector<Contact> contacts[2];
int u,v,ell,requiredX;
int extra(const Witnesses& w){
    return w.count[0]+w.count[1]+(w.pair[0]==7)+(w.pair[1]==25);
}
bool canonical(array<M,6> key,int count) {
    for(int change=1;change<8;change++){
        array<M,6> other={};
        for(int j=0;j<count;j++) {
            M mask=key[j];
            if(change&1)mask=(mask&~6u)|((mask&2u)<<1)|((mask&4u)>>1);
            if(change&2)mask=(mask&~24u)|((mask&8u)<<1)|((mask&16u)>>1);
            if(change&4)mask=(mask&1u)|((mask&6u)<<2)|((mask&24u)>>2);
            other[j]=mask;
        }
        std::sort(other.begin(),other.begin()+count);
        if(other<key)return false;
    }
    return true;
}
void outside(int side,int pos,int count,int first,int edges,int center,
             bool allowRepeat,Witnesses w,array<M,6>& masks) {
    if(edges+2*(count-pos)+4-extra(w)<2*count+crossingTarget-32-u*v+ell)return;
    if(pos==count){
        if(canonical(masks,count))contacts[side].push_back({masks,w,edges,extra(w),center});
        return;
    }
    for(M mask=first;mask<32;mask++){
        auto t=w;
        if(!addWitness(t,mask,allowRepeat))continue;
        masks[pos]=mask;
        outside(side,pos+1,count,mask,edges+pc(mask),center+int(mask&1),allowRepeat,t,masks);
    }
}
long long crossMatrices=0,gaps=0;
bool potentialInside() {
    int base=0;
    for(int i=0;i<5;i++)for(int j=0;j<i;j++){
        if(!selected(i,j)&&!(R[i]&R[j]))base++;
        if(!selected(a+i,a+j)&&!(C[i]&C[j]))base++;
    }
    int dp[5]={};
    for(int row=5;row<a;row++){
        int next[5]={};
        for(M missing=0;missing<bit(v);missing++){
            int used=pc(missing);
            if(used>ell)continue;
            int val=0;
            for(int i=0;i<5;i++)
                if(!((R[i]&31u)&R[row])&&!((R[i]>>5)&~missing))val++;
            for(int g=used;g<=ell;g++)next[g]=max(next[g],dp[g-used]+val);
        }
        for(int g=0;g<=ell;g++)dp[g]=next[g];
    }
    base+=dp[ell];
    for(int g=0;g<=ell;g++)dp[g]=0;
    for(int col=5;col<b;col++){
        int next[5]={};
        for(M missing=0;missing<bit(u);missing++){
            int used=pc(missing);
            if(used>ell)continue;
            int val=0;
            for(int j=0;j<5;j++)
                if(!((C[j]&31u)&C[col])&&!((C[j]>>5)&~missing))val++;
            for(int g=used;g<=ell;g++)next[g]=max(next[g],dp[g-used]+val);
        }
        for(int g=0;g<=ell;g++)dp[g]=next[g];
    }
    return base+dp[ell]+(ell>=u?v-1:0)>=leaveSize-crossingTarget;
}
bool noThirdWitness(const M* across,int cols) {
    for(M triangle:triples){
        int first=-1;
        for(int f=0;f<cols;f++){
            M seen=across[f]&triangle;
            if(pc(seen)<2)continue;
            if(first>=0&&(across[f]&across[first])!=seen)return false;
            first=f;
        }
    }
    return true;
}
void holes(int pos,int left){
    if(left<0||left>(a-pos)*v)return;
    if(pos==a){
        if(left||!noThirdWitness(C,b)||!noThirdWitness(R,a))return;
        ++gaps;
        visit(crossingTarget);
        return;
    }
    for(M missing=0;missing<bit(v);missing++){
        if(pc(missing)>left)continue;
        M see=(bit(v)-1)^missing;
        R[pos]|=see<<5;
        for(M t=see;t;t&=t-1)C[5+countr_zero(t)]|=bit(pos);
        holes(pos+1,left-pc(missing));
        for(M t=see;t;t&=t-1)C[5+countr_zero(t)]^=bit(pos);
        R[pos]^=see<<5;
    }
}
Witnesses leftWitness;
int cntAV,cntBU,extrasAV,extrasBU,centerAV,centerBU;
void core(int row,int left,Witnesses rightWitness){
    if(left<0||left>5*(5-row))return;
    const int S=crossingTarget-28-u*v+ell;
    const int capI=min(14-extrasAV-requiredX,extrasBU+4-centerAV-centerBU-S);
    const int capJ=min(14-extrasBU-requiredX,extrasAV+4-centerAV-centerBU-S);
    const bool needXY=2*S>4+extrasAV+extrasBU-2*centerAV-2*centerBU;
    if(pc(C[0]&31u)>capJ)return;
    if(row==5){
        if(left)return;
        auto w=leftWitness;
        for(int j=0;j<5;j++)if(!addWitness(w,C[j]&31u,true))return;
        const int aextra=extrasAV,bextra=extrasBU;
        const int p=centerAV,q=centerBU, i=pc(R[0]&31),j=pc(C[0]&31);
        const int S=crossingTarget-28-u*v+ell, eps=R[0]&1;
        if(S>4+min(bextra-i,aextra-j)-p-q)return;
        if(2*S>4+aextra+bextra+2*eps-2*p-2*q)return;
        if(!noThirdWitness(C,b)||!noThirdWitness(R,a))return;
        if(!potentialInside())return;
        ++crossMatrices;
        holes(5,ell);
        return;
    }
    for(M mask=0;mask<32;mask++){
        int k=pc(mask);
        if(k>left||(row==0&&(k>capI||(needXY&&!(mask&1)))))continue;
        auto t=rightWitness;
        if(!addWitness(t,mask,true))continue;
        R[row]|=mask;
        for(M q=mask;q;q&=q-1)C[countr_zero(q)]|=bit(row);
        auto check=leftWitness;
        bool ok=true;
        for(int j=0;j<5;j++)if(!addWitness(check,C[j]&31u,true)){
            // A partial column can only add contacts. An incompatible repeat cannot be repaired.
            ok=false;break;
        }
        if(ok)core(row+1,left-k,t);
        for(M q=mask;q;q&=q-1)C[countr_zero(q)]^=bit(row);
        R[row]^=mask;
    }
}
int main(int argc,char** argv){
    if(argc<2||argc>3)return 2;
    crossingTarget=atoi(argv[1]);
    if(argc==3)leaveSize=atoi(argv[2]);
    if((leaveSize!=58&&leaveSize!=59)||crossingTarget<leaveSize-7||crossingTarget>53)return 2;
    n=19;na=nb=2;idx=24;
    Ar[0]=Br[0]=3;
    Ar[1]=Ar[2]=Br[1]=Br[2]=1;
    Ar[3]=Ar[4]=Br[3]=Br[4]=2;
    A[0]=B[0]=7;A[1]=B[1]=25;
    for(u=3;u<=4;u++){
        v=9-u;a=5+u;b=5+v;
        chosen[0]=7;chosen[1]=25;chosen[2]=7u<<a;chosen[3]=25u<<a;
        for(ell=0;ell<=35+u*v-crossingTarget;ell++){
            array<M,6> masks={};
            contacts[0].clear();contacts[1].clear();
            outside(0,0,v,0,0,0,ell>=u,{},masks);
            masks={};
            outside(1,0,u,0,0,0,ell>=v,{},masks);
            const int S=crossingTarget-28-u*v+ell;
            requiredX=0;
            for(const auto& x:contacts[0]){
                cntAV=x.edges;extrasAV=x.extra;centerAV=x.center;
                leftWitness=x.witnesses;
                for(int j=0;j<v;j++){
                    C[5+j]=x.masks[j];
                    for(M t=x.masks[j];t;t&=t-1)R[countr_zero(t)]|=bit(5+j);
                }
                for(const auto& y:contacts[1]){
                    cntBU=y.edges;extrasBU=y.extra;centerBU=y.center;
                    if(2*S>6+extrasAV+extrasBU-2*centerAV-2*centerBU)continue;
                    if(S>4+min(extrasAV,extrasBU)-centerAV-centerBU)continue;
                    requiredX=crossingTarget-u*v+ell-cntAV-cntBU;
                    if(requiredX>14-max(extrasAV,extrasBU))continue;
                    for(int i=0;i<u;i++){
                        R[5+i]=y.masks[i];
                        for(M t=y.masks[i];t;t&=t-1)C[countr_zero(t)]|=bit(5+i);
                    }
                    core(0,requiredX,y.witnesses);
                    for(int i=0;i<u;i++){
                        for(M t=y.masks[i];t;t&=t-1)C[countr_zero(t)]^=bit(5+i);
                        R[5+i]=0;
                    }
                }
                for(int j=0;j<v;j++){
                    for(M t=x.masks[j];t;t&=t-1)R[countr_zero(t)]^=bit(5+j);
                    C[5+j]=0;
                }
            }
            printf("ROW X=%d u=%d l=%d configs=%zu,%zu core=%lld holes=%lld complete=%lld tests=%lld\n",
                   crossingTarget,u,ell,contacts[0].size(),contacts[1].size(),crossMatrices,gaps,complete,tests);
            fflush(nullptr);
            crossMatrices=gaps=complete=tests=0;
        }
    }
}
