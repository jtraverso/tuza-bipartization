// Dense leaves after the three-witness reduction. See TWELVE.md.
// C++20. All masks below use at most 21 bits.
#include <algorithm>
#include <bit>
#include <iostream>
#include <vector>
#include <cstdlib>
using namespace std;
using Mask = unsigned;
int pc(Mask x){return popcount(x);}
Mask bit(int i){return 1u<<i;}
constexpr int mincost=7;
int n,target,d,k,p,cap,needed;
Mask a[32], adj[32], rows[32];
vector<Mask> pool,flips;
int cost[2048];
long long shapes,eligible,nodes,leaves,risky;

// Test the necessary packing condition on the reconstructed free graph.
bool packs(const vector<Mask>& candidates, int need){
    if(need==0)return true;
    int size=int(candidates.size());
    for(int i=0;i<=size-need;i++){
        vector<Mask> tail;
        for(int j=i+1;j<size;j++)if(pc(candidates[i]&candidates[j])<2)tail.push_back(candidates[j]);
        if(packs(tail,need-1))return true;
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
        int best=0;
        Mask pair=0;
        for(int i=0;i<n;i++)for(int j=0;j<i;j++){
            Mask xy=bit(i)|bit(j);
            int count=0;
            for(int t=0;t<nt;t++)count+=((triples[t]&xy)==xy);
            if(count>best){best=count;pair=xy;}
        }
        int keep=0;
        for(int t=0;t<nt;t++)if((triples[t]&pair)!=pair)triples[keep++]=triples[t];
        nt=keep;
        ++used;
    }
    if(used>=needed && packs(all,needed)){
        // A cut of cost c in the free graph can cost at most c+r+2m
        // after restoring the bases and triangles. The old result covers r below twelve.
        Mask N=((bit(n)-1)^(bit(k+1)-1));
        int mono=0;
        for(Mask T:all)if(!(T&N)||!(T&~N))++mono;
        if(p+2*mono<=12)return;
        for(Mask t:flips){
            int c=cost[t];
            for(int j=0;j<d;j++)c+=min(pc(rows[j]&t),1+pc(rows[j]&~t));
            if(c<mincost)return;
            int m=0;
            for(Mask T:all)if(!(T&(N|t))||!(T&~(N|t)))++m;
            int raw=cost[t];
            for(int j=0;j<d;j++)raw+=pc(rows[j]&t);
            if(raw+2*m<=12)return;
        }
        for(int i=0;i<n;i++)cout<<graph[i]<<' ';
        cout<<endl;
        cout<<"OPEN "<<n<<" "<<target<<" "<<d<<" "<<p<<endl;
        exit(1);
    }
}
// Enumerate rows in decreasing size, breaking ties by the smaller mask.
// adj[i] records the rows already incident to outside vertex i.
Mask twins[32];
int slots[32],begin_size[32];
int nf,base[16],gain[2048][16],high[2048][16],acc[16];
void extend(int start,int left,int need,Mask full){
    ++nodes;
    if(!left){if(!need)visit();return;}
    int end=int(pool.size());
    for(int idx=max(start,begin_size[min(need,k)]);idx<end;idx++){
        Mask S=pool[idx];
        int w=pc(S);
        if(left*w<need)break;
        if(w>need||(S&full))continue;
        Mask larger=full;
        bool ok=true;
        for(Mask x=S;x;x&=x-1){
            int i=countr_zero(x);
            for(Mask y=twins[i]&~S;y;y&=y-1)
                if(adj[i]==adj[countr_zero(y)]){ok=false;break;}
            if(!ok)break;
            if(slots[i]==pc(adj[i])+1)larger|=bit(i);
        }
        if(!ok)continue;
        rows[left-1]=S;
        for(Mask x=S;x;x&=x-1)adj[countr_zero(x)]|=bit(left);
        for(int t=0;t<nf;t++){
            acc[t]+=gain[idx][t];
            if(acc[t]+(left-1)*high[idx][t]<mincost)ok=false;
        }
        if(ok)extend(idx,left-1,need-w,larger);
        for(int t=0;t<nf;t++)acc[t]-=gain[idx][t];
        for(Mask x=S;x;x&=x-1)adj[countr_zero(x)]^=bit(left);
    }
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
    p=0;
    for(int i=0;i<k;i++)p+=pc(a[i]);
    p/=2;
    int need=target-d-p;
    if(p<mincost||need>k*d-2*p||need>d*(d-1))return;
    Mask full=0;
    for(int i=0;i<k;i++){
        slots[i]=d-pc(a[i]);
        if(!slots[i])full|=bit(i);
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
    nf=min(6,int(scores.size()));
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
    fill(adj,adj+n,0);
    extend(0,d,need,full);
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
    cout<<"status n free cap needed shapes eligible nodes leaves cover_tests"<<endl;
    for(n=18;n<=18;n++){
        if(argc>1&&atoi(argv[1])!=n)continue;
        int M=(n-1)*(n-1)/4;
        for(target=n*(n-1)/4-23;target<M-5;target++){
            if(argc>2&&atoi(argv[2])!=target)continue;
            int opened=(target-(n*(n-1)/4-23))/2;
            needed=12-opened;
            cap=2+2*opened;
            shapes=eligible=nodes=leaves=risky=0;
            for(d=(2*target+n-1)/n;d<n;d++){
                if(argc>3&&atoi(argv[3])!=d)continue;
                k=n-1-d;
                if(k>11)abort();
                graphs(0);
            }
            cout<<"PASS "<<n<<" "<<target<<" "<<cap<<" "<<needed<<" "
                <<shapes<<" "<<eligible<<" "<<nodes<<" "<<leaves<<" "<<risky<<endl;
        }
    }
}
