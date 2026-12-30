// The three-to-one cut at 19 vertices, 100 edges, and packing number 14.
// See ORDER19-100-CUT-BRIDGE.md for the finite search and its hypotheses.
extern "C" int printf(const char*,...);
extern "C" int atoi(const char*);
extern "C" void abort();
extern "C" void exit(int);
extern "C" int fflush(void*);
extern "C" int strcmp(const char*,const char*);
int min(int a,int b){return a<b?a:b;}
int max(int a,int b){return a>b?a:b;}
#define countr_zero __builtin_ctz
#define countl_zero __builtin_clz
#define popcount __builtin_popcount
template<class T>struct vector{
    T data[1000]; int count=0;
    int size()const{return count;}
    void clear(){count=0;}
    void push_back(T x){if(count==1000)exit(5);data[count++]=x;}
    T operator[](int i)const{return data[i];}
    const T* begin()const{return data;}
    const T* end()const{return data+count;}
};

struct Pair{int x,y;};
using M=unsigned;
M bit(int i){return 1u<<i;}
int pc(M s){return popcount(s);}
int n,a,b,na,nb,idx,crossingTarget;
bool testPairSwitches,reserveOpener,starReserve,arbitraryOpenings;
bool multipleOpenings, multipleSlack, reservePairEarly, reserveCutPrefix;
M prescribedOpener;
int roomByVertex[24];
M crossingOf[24],zeroSlack,oneSlack;
M R[24],C[24],Ar[24],Br[24],A[5],B[5];
long long matrices;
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
struct Opening{int apex,x,y,index;};

bool preservesWitnessRule(M triangle,const M* graph);



// Fix a set of centers on one side of the cut. The crossing neighborhood
// of any one of them is independent. Switching its positive-gain vertices
// with the centers gives a necessary inequality for a minimum cut.
bool toleratesAnchoredSwitches(const M* cross,const int* slack){
    M small[6]={};
    for(int i=0;i<n;i++){
        if(slack[i]<0)return false;
        if(slack[i]<6)small[slack[i]]|=bit(i);
    }
    auto gain=[&](M set,int incidences){
        int result=0;
        for(int i=0;i<2*incidences;i++)result+=(2*incidences-i)*pc(set&small[i]);
        return result;
    };
    for(int i=0;i<n;i++)for(int j=0;j<i;j++){
        if((i<a)!=(j<a))continue;
        const M first=cross[i],second=cross[j],common=first&second;
        const int internal=2*int(bool(g2[i]&bit(j)));
        const int room=slack[i]+slack[j]+internal;
        const int base=gain(common,2);
        if(base+max(gain(first&~second,1),gain(second&~first,1))>room)return false;
        for(int k=0;k<j;k++){
            if((i<a)!=(k<a))continue;
            const M third=cross[k];
            const int totalRoom=room+slack[k]+2*int(bool(g2[i]&bit(k)))+2*int(bool(g2[j]&bit(k)));
            const M all=common&third;
            const int shared=gain(all,3);
            const int firstGain=shared+gain(first&(second^third),2)+gain(first&~(second|third),1);
            if(firstGain>totalRoom)return false;
            const int secondGain=shared+gain(second&(first^third),2)+gain(second&~(first|third),1);
            if(secondGain>totalRoom)return false;
            const int thirdGain=shared+gain(third&(first^second),2)+gain(third&~(first|second),1);
            if(thirdGain>totalRoom)return false;
        }
    }
    return true;
}

bool compatibleCollection(){
    const M left=bit(a)-1;
    Opening choices[14];
    int count=0;
    M required=0;
    for(int i=0;i<14;i++){
        const M triangle=selectedPack[i];
        for(M t=triangle;t;t&=t-1){
            const int apex=countr_zero(t);
            const M base=triangle^bit(apex);
            const int x=countr_zero(base),y=31-countl_zero(base);
            const M witnesses=g2[x]&g2[y];
            const int q=pc(witnesses);
            if(q<2)continue;
            bool exceptional=q>=3;
            if(q==2){
                const M common=g2[countr_zero(witnesses)]&g2[31-countl_zero(witnesses)];
                exceptional=bool(common&~base);
            }
            if(i<na+nb||((x<a)==(apex<a))||((y<a)==(apex<a))){
                if(exceptional)return false;
                continue;
            }
            if(exceptional)required|=bit(count);
            choices[count++]={apex,x,y,i};
        }
    }
    if(count<2||pc(required)>=9)return false;
    const M options=(bit(count)-1)&~required;
    for(M extra=options;;extra=(extra-1)&options){
        const M selected=extra|required;
        const int q=pc(selected);
        if(q>=2&&q<=8){
            M graph[24],used=0;
            for(int i=0;i<n;i++)graph[i]=g2[i];
            bool legal=true;
            for(M s=selected;s;s&=s-1){
                const Opening o=choices[countr_zero(s)];
                if((graph[o.apex]&graph[o.x])||(graph[o.apex]&graph[o.y])){legal=false;break;}
                graph[o.apex]|=bit(o.x)|bit(o.y);
                graph[o.x]|=bit(o.apex);graph[o.y]|=bit(o.apex);
                used|=bit(o.index);
            }
            if(legal){
                int slack[24];
                M cross[24],zero=0,one=0;
                for(int i=0;i<n;i++){
                    const M own=i<a?left:~left;
                    cross[i]=graph[i]&~own;
                    slack[i]=pc(cross[i])-pc(graph[i]&own);
                    if(slack[i]==0)zero|=bit(i);
                    if(slack[i]==1)one|=bit(i);
                }
                for(int i=0;i<n;i++)if(slack[i]<2*pc(cross[i]&zero)+pc(cross[i]&one)){legal=false;break;}
                if(reserveCutPrefix&&legal&&!toleratesAnchoredSwitches(cross,slack))legal=false;
                if(legal)for(int i=0;i<14;i++)if(!(used&bit(i))&&!preservesWitnessRule(selectedPack[i],graph)){legal=false;break;}
                if(legal)return true;
            }
        }
        if(!extra)return false;
    }
}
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
    if(cnt<=0)return (!multipleOpenings||compatibleCollection())&&!cheapJ();
    for(int i=0;i+cnt<=int(more.size());i++){
        vector<M> next;
        for(int j=i+1;j<int(more.size());j++)
            if(pc(more[i]&more[j])<2&&!augmentTwo(more[i],more[j]))next.push_back(more[j]);
        selectedPack[14-cnt]=more[i];
        if(extendPacking(next,cnt-1))return true;
    }
    return false;
}
vector<M> openers;
bool oneOpeningSuppliesDeficits(){
    openers.clear();
    const M whole=bit(n)-1, sideA=bit(a)-1, sideB=whole^sideA;
    int gain[24];
    M deficient=0, requiresApex=0;
    for(int i=0;i<n;i++){
        const M same=i<a?sideA:sideB;
        const int deficit=gain[i]=2*pc(g2[i]&same)-pc(g2[i]);
        if(deficit>2)return false;
        if(deficit>0)deficient|=bit(i);
        if(deficit==2)requiresApex|=bit(i);
    }
    if(pc(requiresApex)>1||pc(deficient)>3)return false;
    struct Move{M vertices;int gain;};
    vector<Move> improvements;
    if(testPairSwitches)for(int i=0;i<n;i++)for(int j=0;j<i;j++){
        if(gain[i]+gain[j]<-1)continue;
        int saved=gain[i]+gain[j];
        if(g2[i]&bit(j))saved+=((i<a)==(j<a))?-2:2;
        if(saved>2)return false;
        if(saved>0)improvements.push_back({bit(i)|bit(j),saved});
        if(saved==2&&((i<a)!=(j<a))){
            M apexPair=bit(i)|bit(j);
            if(requiresApex && !(requiresApex&apexPair))return false;
            if(!requiresApex)requiresApex=apexPair;
            else requiresApex&=apexPair;
        }
    }
    if(!reserveOpener&&!deficient&&!improvements.size())return true;
    for(int z=0;z<n;z++){
        const M own=z<a?sideA:sideB, other=whole^own;
        if((deficient&own&~bit(z))||(requiresApex&&!(requiresApex&bit(z))))continue;
        M allowed=other&~g2[z];
        for(M w=allowed;w;w&=w-1){
            int x=countr_zero(w);
            if(g2[z]&g2[x])allowed^=bit(x);
        }
        for(M w=allowed;w;w&=w-1){
            int x=countr_zero(w);
            for(M t=w&(w-1)&~g2[x];t;t&=t-1){
                int y=countr_zero(t);
                if(selected(x,y))continue;
                const M moved=bit(z)|bit(x)|bit(y);
                if(prescribedOpener&&moved!=prescribedOpener)continue;
                if((deficient&~moved)||pc(g2[x]&g2[y])<2)continue;
                bool legal=true;
                for(Move move:improvements){
                    const M vertices=move.vertices;
                    const int added=pc(vertices&(bit(x)|bit(y)));
                    if(((vertices&bit(z))?2-added:added)<move.gain){legal=false;break;}
                }
                if(legal){
                    if(!reserveOpener)return true;
                    if(admissible(moved,false))openers.push_back(moved);
                }
            }
        }
    }
    return openers.size()>0;
}

bool preservesWitnessRule(M t,const M* freeGraph){
    M witnesses=0;
    int witnessedSides=0;
    for(M a=t;a;a&=a-1){
        const M side=t^(a&-a);
        const M w=freeGraph[countr_zero(side)]&freeGraph[31-countl_zero(side)];
        if(w){witnesses|=w;++witnessedSides;}
    }
    return witnessedSides<2||pc(witnesses)==1;
}
bool extendWithOpener(const vector<M>& more){
    for(M opener:openers){
        bool legal=true;
        for(int i=0;i<na+nb;i++)if(pc(opener&chosen[i])>1||augmentTwo(opener,chosen[i])){legal=false;break;}
        if(!legal)continue;
        M enlarged[24];
        for(int i=0;i<n;i++)enlarged[i]=g2[i];
        const M first=opener&(bit(a)-1),second=opener^first;
        for(M t=first;t;t&=t-1)enlarged[countr_zero(t)]|=second;
        for(M t=second;t;t&=t-1)enlarged[countr_zero(t)]|=first;
        for(int i=0;i<na+nb;i++)if(!preservesWitnessRule(chosen[i],enlarged)){legal=false;break;}
        if(!legal)continue;
        vector<M> remaining;
        for(M t:more)if(pc(opener&t)<2&&!augmentTwo(opener,t)&&preservesWitnessRule(t,enlarged))remaining.push_back(t);
        selectedPack[na+nb]=opener;
        if(extendPacking(remaining,13-na-nb))return true;
    }
    return false;
}

bool enoughCrossingOpenings(){
    const M left=bit(a)-1,full=bit(n)-1;
    M possible[24]={}, singleton[24]={}, pairing[24][24]={};
    vector<M> openable;
    bool independentPair=false;
    for(int z=0;z<n;z++){
        const M across=z<a?full^left:left;
        M spokes=across&~g2[z];
        for(M v=spokes;v;v&=v-1){
            const int x=countr_zero(v);
            if(g2[z]&g2[x])spokes^=bit(x);
        }
        for(M v=spokes;v;v&=v-1){
            const int x=countr_zero(v);
            for(M w=(v&(v-1))&~g2[x];w;w&=w-1){
                const int y=countr_zero(w);
                if(selected(x,y)||pc(g2[x]&g2[y])<2)continue;
                const M triangle=bit(z)|bit(x)|bit(y);
                if(!admissible(triangle,false))continue;
                bool legal=true;
                for(int i=0;i<na+nb;i++)if(augmentTwo(triangle,chosen[i])){legal=false;break;}
                if(!legal)continue;
                possible[z]|=bit(x)|bit(y);
                possible[x]|=bit(z);possible[y]|=bit(z);
                singleton[x]|=bit(z);singleton[y]|=bit(z);
                pairing[z][x]|=bit(y);pairing[z][y]|=bit(x);
                if(!independentPair)for(M earlier:openable)if(pc(triangle&earlier)<=1){independentPair=true;break;}
                if(!independentPair)openable.push_back(triangle);
            }
        }
    }
    if(!independentPair)return false;
    M zero=0,one=0,oldCrossing[24];
    int limit[24];
    for(int i=0;i<n;i++){
        const M own=i<a?left:full^left;
        oldCrossing[i]=g2[i]&~own;
        limit[i]=pc(oldCrossing[i]|possible[i])-pc(g2[i]&own);
        if(limit[i]<0)return false;
        if(limit[i]==0)zero|=bit(i);
        if(limit[i]==1)one|=bit(i);
    }
    for(int i=0;i<n;i++)if(limit[i]<2*pc(oldCrossing[i]&zero)+pc(oldCrossing[i]&one))return false;
    if(!reservePairEarly)return true;
    zero=one=0;
    for(int i=0;i<n;i++){
        if(possible[i]!=singleton[i]){
            // At i a leaf contributes a singleton and an apex contributes
            // two distinct endpoints. The options in an actual collection
            // must be disjoint even when we forget every other constraint.
            M slots[24];
            int count=0;
            for(M t=possible[i];t;t&=t-1)slots[count++]=t&-t;
            int memo[2048]={};
            M pairs[12]={}, singles=0;
            for(int j=0;j<count;j++){
                if(singleton[i]&slots[j])singles|=bit(j);
                for(int p=0;p<j;p++)if(pairing[i][countr_zero(slots[j])]&slots[p]){
                    pairs[j]|=bit(p);pairs[p]|=bit(j);
                }
            }
            for(M set=1;set<bit(count);set++){
                const int j=countr_zero(set);
                const M rest=set&(set-1);
                memo[set]=memo[rest]+bool(singles&bit(j));
                for(M available=rest&pairs[j];available;available&=available-1)
                    memo[set]=max(memo[set],2+memo[rest^(available&-available)]);
            }
            limit[i]-=count-memo[bit(count)-1];
        }
        if(limit[i]<0)return false;
        if(limit[i]==0)zero|=bit(i);
        if(limit[i]==1)one|=bit(i);
    }
    for(int i=0;i<n;i++)if(limit[i]<2*pc(oldCrossing[i]&zero)+pc(oldCrossing[i]&one))return false;
    return !reserveCutPrefix||toleratesAnchoredSwitches(oldCrossing,limit);
}

void inspect(){
    if(multipleSlack&&!enoughCrossingOpenings())return;
    if(!arbitraryOpenings&&!oneOpeningSuppliesDeficits())return;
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
    if(reserveOpener?!extendWithOpener(more):!extendPacking(more,14-na-nb))return;
    printf("OPEN %d %d %d\n",a,b,idx);
    for(int i=0;i<n;i++)printf("%u ",g2[i]);
    printf("\n");
    exit(1);
}
int required[24];
void lowerSlack(int v){
    --roomByVertex[v];
    if(roomByVertex[v]==1)oneSlack|=bit(v);
    if(roomByVertex[v]==0){oneSlack^=bit(v);zeroSlack|=bit(v);}
}
void raiseSlack(int v){
    if(roomByVertex[v]==1)oneSlack^=bit(v);
    if(roomByVertex[v]==0){zeroSlack^=bit(v);oneSlack|=bit(v);}
    ++roomByVertex[v];
}
bool balancedStars(M sites){
    for(M t=sites;t;t&=t-1){
        const int v=countr_zero(t);
        if(2*pc(crossingOf[v]&zeroSlack)+pc(crossingOf[v]&oneSlack)>roomByVertex[v])return false;
    }
    return true;
}

M fixedCross[24], addedSpokes[24];
bool canExtendTheCut(){
    const M left=bit(a)-1,full=bit(n)-1;
    int upper[24];
    M zero=0,one=0;
    for(int i=0;i<n;i++){
        const M own=i<a?left:full^left;
        M inside=g2[i]&own;
        M possible=fixedCross[i]|addedSpokes[i];
        for(M t=inside;t;t&=t-1)possible&=~fixedCross[countr_zero(t)];
        upper[i]=pc(possible)-pc(inside)-max(0,required[i]);
        if(upper[i]<0)return false;
        if(upper[i]==0)zero|=bit(i);
        if(upper[i]==1)one|=bit(i);
    }
    for(int i=0;i<n;i++)
        if(upper[i]<2*pc(fixedCross[i]&zero)+pc(fixedCross[i]&one))return false;
    return true;
}

void add(int start,int need,int room,int sum){
    if(sum>2*room)return;
    if(reserveCutPrefix&&!canExtendTheCut())return;
    if(need<=0&&sum==0)inspect();
    if(!room)return;
    for(int k=start;k+max(1,need)<=int(inside.size());k++){
        auto [i,j]=inside[k];
        if(g2[i]&g2[j])continue;
        if(starReserve){
            if(!roomByVertex[i]||!roomByVertex[j])continue;
            lowerSlack(i);lowerSlack(j);
            M changed=bit(i)|bit(j);
            if(roomByVertex[i]<=1)changed|=crossingOf[i];
            if(roomByVertex[j]<=1)changed|=crossingOf[j];
            if(!balancedStars(changed)){raiseSlack(i);raiseSlack(j);continue;}
        }
        g2[i]|=bit(j);g2[j]|=bit(i);
        int paid=(required[i]>0)+(required[j]>0);
        --required[i];--required[j];
        add(k+1,need-1,room-1,sum-paid);
        if(starReserve){raiseSlack(i);raiseSlack(j);}
        ++required[i];++required[j];
        g2[i]^=bit(j);g2[j]^=bit(i);
    }
}
void atOpener(const M* g,const M* possible,const int* originalReq,int major,int x,int y,int need,int used){
    if(selected(x,y))return;
    if(pc(g[x]&g[y])+pc(possible[x]&possible[y])<2)return;
    M extended[24],available[24]={};
    for(int i=0;i<n;i++)extended[i]=g[i];
    extended[major]|=bit(x)|bit(y);
    extended[x]|=bit(major);extended[y]|=bit(major);
    inside.clear();
    for(int i=0;i<n;i++){
        M own=possible[i];
        if(i==x)own&=~bit(y);
        if(i==y)own&=~bit(x);
        for(M t=own&(bit(i)-1);t;t&=t-1){
            const int j=countr_zero(t);
            if(extended[i]&extended[j])continue;
            available[i]|=bit(j);available[j]|=bit(i);
            inside.push_back({i,j});
        }
    }
    if(inside.size()<need||pc(g[x]&g[y])+pc(available[x]&available[y])<2)return;
    zeroSlack=oneSlack=0;
    for(int i=0;i<n;i++){
        crossingOf[i]=extended[i];
        roomByVertex[i]=pc(extended[i]);
        if(roomByVertex[i]==0)zeroSlack|=bit(i);
        if(roomByVertex[i]==1)oneSlack|=bit(i);
        required[i]=originalReq[i];
        if(required[i]>pc(available[i])||required[i]>roomByVertex[i])return;
        g2[i]=g[i];
    }
    if(!balancedStars(bit(n)-1))return;
    prescribedOpener=bit(major)|bit(x)|bit(y);
    add(0,need,need,used);
}


// Every completion in this branch has two edge-disjoint packed triangles
// opening across the cut. Requiring those two before placing internal edges
// only uses conditions forced by this pair, independent of later openings.
bool canReserveTwo(const M* crossing,const M* possible,const int* required,int need){
    const M left=bit(a)-1,clique=bit(n)-1;
    vector<Opening> choices;
    for(int i=0;i<n;i++){fixedCross[i]=crossing[i];addedSpokes[i]=0;}
    for(int z=0;z<n;z++){
        const M opposite=z<a?clique^left:left;
        for(M first=opposite&~crossing[z];first;first&=first-1){
            const int x=countr_zero(first);
            for(M rest=first&(first-1);rest;rest&=rest-1){
                const int y=countr_zero(rest);
                if(selected(x,y))continue;
                const M across=crossing[x]&crossing[y];
                if(pc(across|(possible[x]&possible[y]))<2)continue;
                bool valid=true;
                for(M t=across;t;t&=t-1){
                    if(pc(crossing[countr_zero(t)])>pc(crossing[z])+min(need,pc(possible[z]))+2){
                        valid=false;
                        break;
                    }
                }
                if(valid){
                    choices.push_back({z,x,y,-1});
                    addedSpokes[z]|=bit(x)|bit(y);
                    addedSpokes[x]|=bit(z);
                    addedSpokes[y]|=bit(z);
                }
            }
        }
    }
    for(int i=0;i<choices.size();i++){
        const Opening u=choices[i];
        const M first=bit(u.apex)|bit(u.x)|bit(u.y);
        for(int j=0;j<i;j++){
            const Opening v=choices[j];
            const M second=bit(v.apex)|bit(v.x)|bit(v.y);
            if(pc(first&second)>1)continue;
            M enlarged[24],available[24];
            for(int w=0;w<n;w++)enlarged[w]=crossing[w];
            const Opening chosenPair[2]={u,v};
            for(const Opening cut:chosenPair){
                enlarged[cut.apex]|=bit(cut.x)|bit(cut.y);
                enlarged[cut.x]|=bit(cut.apex);
                enlarged[cut.y]|=bit(cut.apex);
            }
            int room=0;
            bool legal=true;
            for(int t=0;t<na+nb;t++)if(!preservesWitnessRule(chosen[t],enlarged)){
                legal=false;
                break;
            }
            if(!legal)continue;
            for(int w=0;w<n;w++){
                available[w]=possible[w];
                if(w==u.x)available[w]&=~bit(u.y);
                if(w==u.y)available[w]&=~bit(u.x);
                if(w==v.x)available[w]&=~bit(v.y);
                if(w==v.y)available[w]&=~bit(v.x);
                for(M t=enlarged[w];t;t&=t-1){
                    const int x=countr_zero(t);
                    // Only new crossing edges can invalidate a pair that
                    // was allowed by the original crossing matrix.
                    available[w]&=~enlarged[x];
                }
                const int capacity=pc(available[w]);
                if(required[w]>capacity){legal=false;break;}
                room+=capacity;
            }
            if(!legal||room<2*need)continue;
            for(const Opening cut:chosenPair){
                M witnesses=(crossing[cut.x]&crossing[cut.y])
                           |(available[cut.x]&available[cut.y]);
                if(pc(witnesses)<2){legal=false;break;}
                const int maxApex=pc(crossing[cut.apex])+min(need,pc(available[cut.apex]));
                for(M t=crossing[cut.x]&crossing[cut.y];t;t&=t-1)
                    if(pc(crossing[countr_zero(t)])>maxApex+2){legal=false;break;}
                if(!legal)break;
            }
            if(legal)return true;
        }
    }
    return false;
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
    const int need=58-crossingTarget;
    if(places<need)return;
    int used=0,originalReq[24];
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
        used+=req;required[i]=originalReq[i]=req;
    }
    if(used>2*need)return;
    if(reservePairEarly&&!canReserveTwo(g,possible,required,need))return;
    if(starReserve){
        const M sideA=bit(a)-1,sideB=(bit(n)-1)^sideA;
        for(int i=0;i<n;i++){
            const M candidates=(i<a?sideB:sideA)&~g[i];
            for(M first=candidates;first;first&=first-1){
                const int x=countr_zero(first);
                for(M second=first&(first-1);second;second&=second-1)
                    atOpener(g,possible,originalReq,i,x,countr_zero(second),need,used);
            }
        }
        return;
    }
    inside.clear();
    for(int i=0;i<n;i++)for(M t=possible[i]&(bit(i)-1);t;t&=t-1)inside.push_back({i,countr_zero(t)});
    for(int i=0;i<n;i++)g2[i]=g[i];
    add(0,need,need,used);
}
// Columns on the six triangle positions. A witness may be duplicated only
// on the same pair, and its two columns then have disjoint U-neighborhoods.
int u,v;
int capBudget;
long long columnForms=0,rowForms=0;
M eligibleA[24],eligibleB[3];
int possibleA,possibleV,needDegree[24],potentialIn[24];
struct Wits{M pair[3]={};int hits[3]={};};
bool insertWitness(Wits& state,M mask){
    for(int k=0;k<3;k++){
        M h=mask&A[k];
        if(pc(h)<2)continue;
        if(state.hits[k]&&(state.hits[k]==2||pc(h)==3||state.pair[k]!=h))return false;
        state.pair[k]=h;
        state.hits[k]++;
    }
    return arbitraryOpenings||(state.hits[0]==2)+(state.hits[1]==2)+(state.hits[2]==2)<=1;
}
bool witnessColumns(){
    M allcols[12]={};
    for(int j=0;j<b;j++)allcols[j]=C[j]&63u;
    Wits all;
    for(int j=0;j<b;j++)if(!insertWitness(all,allcols[j]))return false;
    for(int k=0;k<3;k++)if(all.hits[k]==2){
        M common=(1u<<a)-1;
        for(int j=0;j<b;j++)if(pc(allcols[j]&A[k])>=2)common&=C[j];
        if(common!=all.pair[k])return false;
    }
    return true;
}
void chooseB(int row,int left,int usedExtra,M firstBase,M usedColors,int needLeft){
    if(needLeft>2*(58-crossingTarget))return;
    if(left<0||left>a-row+2-usedExtra)return;
    if(possibleA+possibleV+pc(eligibleB[0])+pc(eligibleB[1])+pc(eligibleB[2])<58-crossingTarget)return;
    if(row==a){
        if(left||!witnessColumns())return;
        for(int i=0;i<a;i++)if(pc(R[i]&7u)>1)
            for(int j=0;j<i;j++)if(pc(R[j]&7u)>1&&(R[i]&R[j])!=firstBase)return;
        visit(crossingTarget);
        return;
    }
    for(M z=0;z<8;z++){
        int k=pc(z);
        if(k>=2&&usedExtra&&(usedExtra!=1||z!=firstBase))continue;
        if(row>6&&(R[row]>>3)==(R[row-1]>>3)&&z<(R[row-1]&7u))continue;
        if(k>left)continue;
        M nextColors=usedColors|z;
        if(nextColors!=bit(pc(nextColors))-1)continue;
        int need=max(0,needDegree[row]-pc(R[row]>>3)-k);
        if(need>potentialIn[row])continue;
        M prior[3]={eligibleB[0],eligibleB[1],eligibleB[2]};
        M blocked=0;
        for(int j=0;j<3;j++)if(z&bit(j)){
            blocked|=C[j]&eligibleA[row];
            C[j]|=bit(row);
            eligibleB[j]&=~(R[row]>>3);
        }
        possibleA-=pc(blocked);
        R[row]|=z;
        bool legal=true;
        Wits tmp;
        for(int j=0;j<b;j++)if(!insertWitness(tmp,C[j]&63u)){legal=false;break;}
        if(legal)chooseB(row+1,left-k,usedExtra+max(0,k-1),k>=2?z:firstBase,nextColors,needLeft+need);
        for(int j=0;j<3;j++){
            if(z&bit(j))C[j]^=bit(row);
            eligibleB[j]=prior[j];
        }
        possibleA+=pc(blocked);
        R[row]^=z;
    }
}
void chooseU(int row,unsigned first,int left,int g){
    if(left<0||left>(a-row)*v)return;
    if(row==a){
        if(left)return;
        if(!witnessColumns())return;
        ++rowForms;
        possibleA=possibleV=0;
        for(int i=0;i<a;i++)potentialIn[i]=needDegree[i]=0;
        for(int i=0;i<a;i++){
            eligibleA[i]=0;
            for(int j=0;j<i;j++)if(!selected(i,j)&&!(R[i]&R[j]))eligibleA[i]|=bit(j);
            possibleA+=pc(eligibleA[i]);
            potentialIn[i]+=pc(eligibleA[i]);
            for(M bits=eligibleA[i];bits;bits&=bits-1)potentialIn[countr_zero(bits)]++;
            for(int k=0;k<3;k++)if(A[k]&bit(i)){
                const M pair=A[k]^bit(i);
                for(int j=3;j<b;j++)if((C[j]&pair)==pair)
                    needDegree[i]=max(needDegree[i],pc(C[j])-2);
            }
        }
        for(int i=3;i<b;i++)for(int j=3;j<i;j++)if(!(C[i]&C[j]))++possibleV;
        for(int j=0;j<3;j++)eligibleB[j]=bit(v)-1;
        chooseB(0,u+8-g,0,0,0,0);return;
    }
    for(M miss=first;miss<bit(v);miss++){
        int d=pc(miss);
        if(d>left)continue;
        M contacts=(bit(v)-1)^miss;
        R[row]=contacts<<3;
        for(M q=contacts;q;q&=q-1)C[3+countr_zero(q)]|=bit(row);
        chooseU(row+1,miss,left-d,g);
        for(M q=contacts;q;q&=q-1)C[3+countr_zero(q)]^=bit(row);
        R[row]=0;
    }
}
void chooseV(int col,M first,Wits state,int contact,int ell,int g){
    const int remaining=v-col;
    if(remaining==0){
        if(contact)return;
        ++columnForms;
        chooseU(6,0,ell,g);return;
    }
    int spent=0;
    for(int j=0;j<3;j++)spent+=state.hits[j]+(state.pair[j]==A[j]);
    if(contact<0||contact>3*remaining+(6-spent)/2)return;
    for(M mask=first;mask<64;mask++){
        int d=pc(mask);
        if(d>contact)continue;
        Wits next=state;
        if(!insertWitness(next,mask))continue;
        if(ell<u&&(next.hits[0]+next.hits[1]+next.hits[2]>3||
                  next.hits[0]==2||next.hits[1]==2||next.hits[2]==2))continue;
        C[col+3]=mask;
        for(M q=mask;q;q&=q-1)R[countr_zero(q)]|=bit(col+3);
        chooseV(col+1,mask,next,contact-d,ell,g);
        for(M q=mask;q;q&=q-1)R[countr_zero(q)]^=bit(col+3);
        C[col+3]=0;
    }
}
int main(int argc,char** argv){
    if(argc>=3&&!strcmp(argv[argc-1],"--reserve-cut-prefix")){
        arbitraryOpenings=multipleOpenings=multipleSlack=reservePairEarly=reserveCutPrefix=true;
        --argc;
    }else if(argc>=3&&!strcmp(argv[argc-1],"--reserve-opening-pair")){
        arbitraryOpenings=multipleOpenings=multipleSlack=reservePairEarly=true;
        --argc;
    }else if(argc>=3&&(!strcmp(argv[argc-1],"--multiple-openings")||
                 !strcmp(argv[argc-1],"--multiple-openings-slack"))){
        arbitraryOpenings=multipleOpenings=true;
        multipleSlack=!strcmp(argv[argc-1],"--multiple-openings-slack");
        --argc;
    }else if(argc>=3&&!strcmp(argv[argc-1],"--arbitrary-openings")){
        arbitraryOpenings=true;
        --argc;
    }else if(argc>=3&&!strcmp(argv[argc-1],"--reserve-stars")){
        starReserve=reserveOpener=testPairSwitches=true;
        --argc;
    }else if(argc>=3&&!strcmp(argv[argc-1],"--reserve-opener")){
        reserveOpener=testPairSwitches=true;
        --argc;
    }else if(argc>=3&&!strcmp(argv[argc-1],"--two-vertex")){
        testPairSwitches=true;
        --argc;
    }
    if(argc!=2&&argc!=3&&argc!=5)return 2;
    crossingTarget=atoi(argv[1]);
    if(arbitraryOpenings?(crossingTarget<51||crossingTarget>57):crossingTarget!=51)return 2;
    if(multipleOpenings&&crossingTarget!=51)return 2;
    n=19;idx=19;na=3;nb=1;
    Ar[0]=3;Ar[1]=5;Ar[2]=6;Ar[3]=1;Ar[4]=2;Ar[5]=4;
    Br[0]=Br[1]=Br[2]=1;
    A[0]=bit(0)|bit(1)|bit(3);
    A[1]=bit(0)|bit(2)|bit(4);
    A[2]=bit(1)|bit(2)|bit(5);
    B[0]=7;
    for(u=2;u<=6;u++){
        if(argc>=3&&u!=atoi(argv[2]))continue;
        a=u+6;b=19-a;v=b-3;
        for(int j=0;j<3;j++)chosen[j]=A[j];
        chosen[3]=B[0]<<a;
        capBudget=57-crossingTarget-(u-4)*(u-4);
        for(int ell=0;ell<=capBudget;ell++)for(int g=0;g<=capBudget-ell;g++){
            if(argc==5&&(ell!=atoi(argv[3])||g!=atoi(argv[4])))continue;
            int d=capBudget-ell-g;
            chooseV(0,0,{},3*v+3-d,ell,g);
            printf("ROW u=%d l=%d g=%d d=%d columns=%lld rectangles=%lld matrices=%lld complete=%lld tests=%lld\n",
                   u,ell,g,d,columnForms,rowForms,matrices,complete,tests);
            fflush(nullptr);
            columnForms=rowForms=matrices=complete=tests=0;
        }
    }
}
