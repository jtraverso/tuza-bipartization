// Compatible reservations at order 18. See RESERVE18.md.
#include <algorithm>
#include <bit>
#include <iostream>
#include <vector>
#include <cstdlib>
using namespace std;
using Mask = unsigned;
int pc(Mask x){return popcount(x);}
Mask bit(int i){return 1u<<i;}
constexpr int mincost=6;
int n,target,d,k,p,cap,needed;
Mask a[32], rows[32];
vector<Mask> pool,flips;
int cost[2048];
long long shapes,eligible,nodes,leaves,risky;

// Test the necessary packing condition on the reconstructed free graph.
bool packs(const vector<Mask>& candidates, int need){
    if(need==0)return true;
    int size=int(candidates.size());
    if(size<need)return false;
    // A family of triples through v consumes two distinct other vertices per triple.
    if(size>=22 && need>=4){
        Mask near[18]={};int count[18]={};
        for(Mask T:candidates)for(Mask x=T;x;x&=x-1){
            int v=countr_zero(x);
            near[v]|=T;++count[v];
        }
        int best=0;
        for(int v=0;v<18;v++){
            if(count[v]>count[best])best=v;
            if(count[v] && size-count[v]+(pc(near[v])-1)/2<need)return false;
        }
        int rest=need-(pc(near[best])-1)/2;
        if(rest>1 && 2*count[best]>=size){
            vector<Mask> other;
            for(Mask t:candidates)if(!(t&bit(best)))other.push_back(t);
            if(!packs(other,rest))return false;
        }
    }
    for(int i=0;i<=size-need;i++){
        vector<Mask> tail;
        for(int j=i+1;j<size;j++)if(pc(candidates[i]&candidates[j])<2)tail.push_back(candidates[j]);
        if(packs(tail,need-1))return true;
    }
    return false;
}

// A single opening when f is 53 or 54. At 51 and 52 we have H = F.
bool possibleOriginal(const Mask *g,const vector<Mask>& all){
    Mask H[18];
    auto inspect=[&](Mask wedge){
        auto allowed=[&](Mask w,int x){
            for(;w;w&=w-1)if(pc(H[countr_zero(w)])>pc(H[x])+2)return false;
            return true;
        };
        vector<Mask> keep;
        for(Mask T:all){
            if(pc(T&wedge)>1)continue;
            bool good=true;
            for(Mask u=T;u;u&=u-1){
                int x=countr_zero(u);
                Mask base=T^bit(x);
                if(!base)abort();
                Mask w=H[countr_zero(base)]&H[31-countl_zero(base)];
                if(pc(w)>2||!allowed(w,x)){good=false;break;}
            }
            if(good)keep.push_back(T);
        }
        return packs(keep,needed);
    };
    copy(g,g+n,H);
    if(target<53)return inspect(0);
    for(int u=0;u<n;u++)for(int v=0;v<u;v++){
        Mask w=g[u]&g[v];
        if(pc(w)<4)continue;
        for(Mask s=w;s;s&=s-1){
            int x=countr_zero(s);
            bool ok=true;
            for(Mask t=w^bit(x);t;t&=t-1)if(pc(g[countr_zero(t)])>pc(g[x]))ok=false;
            if(!ok)continue;
            H[x]^=bit(u)|bit(v);H[u]^=bit(x);H[v]^=bit(x);
            if(inspect(bit(x)|bit(u)|bit(v)))return true;
            H[x]=g[x];H[u]=g[u];H[v]=g[v];
        }
    }
    return false;
}
void visit(){
    ++leaves;
    Mask graph[32];
    for(int i=0;i<k;i++) graph[i]=a[i];
    graph[k]=0;
    for(int j=0;j<d;j++){
        graph[k+1+j]=rows[j]|bit(k);
        for(int i=0;i<=k;i++)if(graph[k+1+j]&bit(i))graph[i]|=bit(k+1+j);
    }
    // Pick a pivot minimizing the internal cost among maximum-degree pivots.
    for(int i=0;i<n;i++)if(pc(graph[i])==d){
        int c=target;
        for(Mask x=graph[i];x;x&=x-1)c-=pc(graph[countr_zero(x)]);
        if(c<p)return;
    }
    int nt=0;
    Mask triples[1330],dis[32]={},light[32]={};
    for(int i=0;i<n;i++)for(int j=0;j<i;j++){
        if(graph[i]&bit(j))continue;
        int w=pc(graph[i]&graph[j]);
        if(!w){dis[i]|=bit(j);dis[j]|=bit(i);}
        if(w<=cap){light[i]|=bit(j);light[j]|=bit(i);}
    }
    for(int i=0;i<n;i++){
        Mask possible=light[i]&(bit(i)-1);
        for(;possible;possible&=possible-1){
            int j=countr_zero(possible);
            Mask z=graph[i]&graph[j];
            Mask v=light[i]&light[j]&(bit(j)-1);
            if(!z)v&=dis[i]|dis[j];
            else if(pc(z)>1)v&=dis[i]&dis[j];
            for(;v;v&=v-1){
                int l=countr_zero(v);
                if(z&&((graph[l]&(graph[i]|graph[j]))&~z))continue;
                if(target<=52){
                    if(pc(graph[i])+pc(graph[j])+pc(graph[l])>17)continue;
                    if((z&&pc(graph[countr_zero(z)])>pc(graph[l])+2))continue;
                }
                triples[nt++]=bit(i)|bit(j)|bit(l);
            }
        }
    }
    if(nt<needed)return;
    ++risky;
    vector<Mask> all(triples,triples+nt);
    // The pair chosen most often hits many candidate triples.
    // Any cover of size below needed excludes a packing.
    int used=0;
    while(nt && used<needed){
        if(used+nt<needed)return;
        int best=0,bestid=324,freq[324]={};
        Mask pair=0;
        for(int i=0;i<nt;i++)for(Mask t=triples[i];t;t&=t-1){
            Mask xy=triples[i]^bit(countr_zero(t));
            int id=(31-countl_zero(xy))*18+countr_zero(xy);
            int count=++freq[id];
            if(count>best||(count==best&&id<bestid)){best=count;pair=xy;bestid=id;}
        }
        int keep=0;
        for(int t=0;t<nt;t++)if((triples[t]&pair)!=pair)triples[keep++]=triples[t];
        nt=keep;
        ++used;
    }
    if(used>=needed){
        // A cut of cost c in the free graph can cost at most c+r+2m
        // after restoring the bases and triangles. The old result covers r below thirteen.
        Mask N=((bit(n)-1)^(bit(k+1)-1));
        int mono=0;
        for(Mask T:all)if(!(T&N)||!(T&~N))++mono;
        if(p+2*mono<=13)return;
        for(Mask t:flips){
            int c=cost[t];
            for(int j=0;j<d;j++)c+=min(pc(rows[j]&t),1+pc(rows[j]&~t));
            if(c<mincost)return;
            int m=0;
            for(Mask T:all)if(!(T&(N|t))||!(T&~(N|t)))++m;
            int raw=cost[t];
            for(int j=0;j<d;j++)raw+=pc(rows[j]&t);
            if(raw+2*m<=13)return;
        }
        if(!packs(all,needed))return;
        if(!possibleOriginal(graph,all))return;
        for(int i=0;i<n;i++)cout<<graph[i]<<' ';
        cout<<endl;
        cout<<"OPEN "<<n<<" "<<target<<" "<<d<<" "<<p<<endl;
        exit(1);
    }
}
// Enumerate rows in decreasing size, breaking ties by the smaller mask.
Mask twins[32];
int slots[32],begin_size[32];
int nf,gain[2048][16],high[2048][16],acc[16];
using W=unsigned long long;
struct Info {
    W inc,seen,star,price,high,hit[3],full[3];
    Mask row,tw,sep;
    int size,zeros;
};
Info I[1024];
int slice=0,shards=1;
W initDeg, ppZero, initCost;

Mask twinPrev[12];
long long pruned;
constexpr W top=0x8080808080808080ULL;
struct State{
    W seen,star,block[3],full[3];
    int z;
};
template<int N> inline bool bound(const Info& r,int left,State& s){
    s.seen|=r.seen;
    s.star|=r.star;
    for(int i=0;i<N;i++){
        s.block[i]|=(s.full[i]&r.full[i])|(r.hit[i]&~r.full[i]);
        s.full[i]|=r.full[i];
    }
    s.z+=r.zeros;
    if(left!=1)return true;
    int extra=needed-(s.z+popcount(ppZero&~s.seen))/2-popcount(s.star&~s.seen);
    for(int i=0;i<N;i++)extra-=popcount(s.full[i]&~s.block[i]);
    if(extra<=0)return true;
    if(r.size+pc(rows[1])+pc(rows[2])>k)return false;
    rows[0]=r.row;
    for(int i=0;i+2<d&&pc(rows[i])+pc(rows[i+1])+pc(rows[i+2])<=k;i++)
        for(int j=i+1;j<d;j++)if(!(rows[i]&rows[j]))
            for(int l=j+1;l<d;l++)if(!(rows[l]&(rows[i]|rows[j]))&&!--extra)return true;
    return false;
}
template<int N> void extend(int start,int left,int need,W deg,W cut,Mask split,State s){
    ++nodes;
    int end=int(pool.size());
    for(int idx=max(start,begin_size[min(need,k)]);idx<end;idx++){
        const auto& r=I[idx];
        if(left*r.size<need)break;
        W nd=deg+r.inc;
        if(nd&0x2108421084210ULL)continue;
        if(r.tw&~split)continue;
        W nc=cut+r.price;
        if(((nc+r.high*(left-1))&top)!=top)continue;
        State t=s;
        if(!bound<N>(r,left,t)){++pruned;continue;}
        rows[left-1]=r.row;
        if(left==1)visit();
        else extend<N>(idx,left-1,need-r.size,nd,nc,split|r.sep,t);
    }
}
void prepare(int need){
    int m=int(pool.size());
    initDeg=0;initCost=0;
    for(int j=0;j<k;j++){
        initDeg|=W(15-slots[j])<<(5*j);
        twinPrev[j]=twins[j] ? bit(31-countl_zero(twins[j])):0;
    }
    for(int j=0;j<8;j++)initCost|=W(j<nf?128+acc[j]-mincost:128)<<(8*j);
    Mask tri[165];State initial={};ppZero=0;
    int h=0;
    a[k]=0;
    for(int i=0;i<=k;i++)for(int j=0;j<i;j++)if(!(a[i]&bit(j))&&!(a[i]&a[j]))ppZero|=1ULL<<(i*(i-1)/2+j);
    for(int i=0;i<=k;i++)for(int j=0;j<i;j++)for(int l=0;l<j;l++){
        if((a[i]&(bit(j)|bit(l)))||(a[j]&bit(l)))continue;
        Mask u=a[i]&a[j],v=a[j]&a[l],w=a[l]&a[i];
        if((u|v|w)&&!(u==v&&v==w&&pc(u)==1))continue;
        if(u)initial.full[h/64]|=1ULL<<(h%64);
        tri[h]=bit(i)|bit(j)|bit(l);
        h++;
    }

    for(int i=0;i<m;i++){
        auto& r=I[i];r={};
        Mask x=r.row=pool[i],z=x;
        r.size=pc(x);
        for(int j=0;j<k;j++){
            if(x&bit(j)){r.inc|=1ULL<<(5*j);z|=a[j];}
            if(twinPrev[j]&&bool(x&bit(j))!=bool(x&twinPrev[j])){
                r.sep|=bit(j);if(x&bit(j))r.tw|=bit(j);
            }
        }
        r.zeros=k-pc(z);
        r.seen=W(x)<<(k*(k-1)/2);
        for(int j=0;j<nf;j++){
            r.price|=W(gain[i][j])<<(8*j);
            r.high|=W(high[i][j])<<(8*j);
        }
        for(int j=0;j<k;j++)for(int l=0;l<j;l++){
            W e=1ULL<<(j*(j-1)/2+l);
            if((x&bit(j))&&(x&bit(l)))r.seen|=e;
            if((a[j]&bit(l))||(x&(bit(j)|bit(l))))continue;
            Mask u=a[j]&a[l],v=a[j]&x,w=a[l]&x;
            if(u==v&&v==w&&pc(u)==1)r.star|=e;
        }
        for(int j=0;j<h;j++){
            int c=pc(tri[j]&(x|bit(k)));
            if(c>=2)r.hit[j/64]|=1ULL<<(j%64);
            if(c==3)r.full[j/64]|=1ULL<<(j%64);
        }
    }
    if(h<=64)extend<1>(0,d,need,initDeg,initCost,0,initial);
    else extend<3>(0,d,need,initDeg,initCost,0,initial);
}
void shape(){
    // Refine the comparison only within equal prefixes and equal degrees.
    bool refine=true;
    int weight[24]={};
    for(int i=0;i<k;i++){
        for(Mask x=a[i];x;x&=x-1)weight[i]+=pc(a[countr_zero(x)]);
        for(int j=0;j<i;j++)if(!((a[i]^a[j])&(bit(j)-1))&&pc(a[i])==pc(a[j])&&refine&&weight[i]>weight[j])return;
    }
    ++shapes;
    if(shapes%shards!=slice)return;
    p=0;
    for(int i=0;i<k;i++)p+=pc(a[i]);
    p/=2;
    int need=target-d-p;
    if(p<mincost||need>k*d-2*p||need>d*(d-1))return;
    for(int i=0;i<k;i++){
        slots[i]=d-pc(a[i]);
        twins[i]=0;
        for(int j=0;j<i;j++)if(a[i]==a[j])twins[i]|=bit(j);
    }
    pool.clear();flips.clear();
    for(Mask s=0;s<bit(k);s++){
        int cross=0,twice=0;
        for(int i=0;i<k;i++)if(s&bit(i)){
            cross+=pc(a[i]&~s);
            twice+=pc(a[i]&s);
        }
        cost[s]=p-cross;
        if(cost[s]<mincost)flips.push_back(s);
        if(!twice&&pc(s)<d)pool.push_back(s);
    }
    sort(pool.begin(),pool.end(),[](Mask x,Mask y){return pc(x)!=pc(y)?pc(x)>pc(y):x<y;});
    if(d*pc(pool[0])<need)return;
    for(int s=0,j=int(pool.size());s<=k;s++){
        while(j&&pc(pool[j-1])<=s)--j;
        begin_size[s]=j;
    }
    vector<pair<int,int>> scores;
    for(Mask t:flips){
        int sum=0,best=0;
        for(Mask row:pool){
            if(pc(row)*d<need)break;
            int g=min(pc(row&t),1+pc(row&~t));
            best=max(best,g);sum+=g;
        }
        if(!best){
            bool possible=false;
            for(Mask row:pool)if(row&t)possible=true;
            if(!possible)return;
        }
        scores.emplace_back(32*cost[t]+sum,t);
    }
    sort(scores.begin(),scores.end());
    nf=min(8,int(scores.size()));
    for(int i=0;i<nf;i++){
        Mask t=scores[i].second;
        acc[i]=cost[t];
        int g=0;
        for(int j=int(pool.size())-1;j>=0;j--){
            Mask row=pool[j];
            gain[j][i]=min(pc(row&t),1+pc(row&~t));
            high[j][i]=g=max(g,gain[j][i]);
        }
    }
    ++eligible;
    prepare(need);
}
// P is the graph outside the closed neighborhood of a maximum-degree vertex.
// Maximize each next upper row lexicographically within the preceding prefix classes.
void graphs(int i){
    int last=d;
    if(i<k)for(int l=0;l<i;l++)
        if(((a[l]^a[i])&(bit(l)-1))==0)last=min(last,pc(a[l]));
    if(i==k){shape();return;}
    for(Mask tail=0;tail<bit(k-i-1);tail++){
        Mask s=tail<<(i+1);
        int h=pc(a[i])+pc(s);
        if(h>last)continue;
        bool good=true;
        for(int j=i+1;j<k;j++)if(s&bit(j)){
            if((a[i]&a[j])||pc(a[j])>=d){good=false;break;}
            for(int l=i+1;l<j;l++)if(a[l]==a[j]&&!(s&bit(l))){good=false;break;}
            if(!good)break;
        }
        if(!good)continue;
        a[i]|=s;
        for(int j=i+1;j<k;j++)if(s&bit(j))a[j]|=bit(i);
        graphs(i+1);
        a[i]&=~s;
        for(int j=i+1;j<k;j++)a[j]&=~bit(i);
    }
}
int main(int argc,char** argv){
    if(argc!=5)return 2;
    target=atoi(argv[1]);d=atoi(argv[2]);slice=atoi(argv[3]);shards=atoi(argv[4]);
    if(target<51||target>54||d<7||d>8||slice<0||slice>=shards)return 2;
    n=18;k=17-d;cap=target<53?2:4;needed=target<53?13:12;
    graphs(0);
    cout<<"PASS "<<target<<" "<<d<<" "<<slice<<" "<<shards<<" "<<shapes<<" "<<eligible<<" "<<nodes<<" "<<pruned<<" "<<leaves<<" "<<risky<<endl;
    return 0;
}
