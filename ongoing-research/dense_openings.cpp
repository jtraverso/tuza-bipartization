// Dense leaves after the four-witness reduction. See DENSE-OPENINGS.md.
// C++20. All masks below use at most 20 bits.
#include <algorithm>
#include <bit>
#include <iostream>
#include <vector>
#include <cstdlib>
using namespace std;
using Mask = unsigned;
int pc(Mask x){return popcount(x);}
Mask bit(int i){return 1u<<i;}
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
    int nt=0;
    Mask triples[1140];
    for(int i=0;i<n;i++)for(int j=0;j<i;j++){
        if(graph[i]&bit(j))continue;
        Mask x=graph[i]&graph[j];
        if(pc(x)>cap)continue;
        for(int l=0;l<j;l++){
            if((graph[i]|graph[j])&bit(l))continue;
            Mask y=graph[i]&graph[l],z=graph[j]&graph[l];
            if(pc(y)>cap||pc(z)>cap)continue;
            if((!!x+!!y+!!z>=2)&&pc(x|y|z)>1)continue;
            triples[nt++]=bit(i)|bit(j)|bit(l);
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
        for(int i=0;i<n;i++)cout<<graph[i]<<' ';
        cout<<endl;
        cout<<"OPEN "<<n<<" "<<target<<" "<<d<<" "<<p<<endl;
        exit(1);
    }
}
// Enumerate rows in decreasing size, breaking ties by the smaller mask.
// adj[i] records the rows already incident to outside vertex i.
void extend(int start,int left,int need){
    ++nodes;
    if(!left){if(!need)visit();return;}
    for(int idx=start;idx<(int)pool.size();idx++){
        Mask S=pool[idx];
        int w=pc(S);
        if(left*w<need)break;
        if(w>need)continue;
        bool ok=true;
        for(int i=0;i<k;i++)if((S&bit(i))&&pc(a[i])+pc(adj[i])>=d){ok=false;break;}
        if(!ok)continue;
        // Twins of the outside graph with equal prefixes can be interchanged.
        for(int j=1;j<k;j++)if(S&bit(j))
            for(int i=0;i<j;i++)
                if(!(S&bit(i)) && a[i]==a[j] && adj[i]==adj[j])ok=false;
        if(!ok)continue;
        rows[left-1]=S;
        for(int i=0;i<k;i++)if(S&bit(i))adj[i]|=bit(left);
        for(Mask t:flips){
            int f=cost[t];
            for(int i=0;i<k;i++)if(t&bit(i))f+=pc(adj[i]);
            if(f+(left-1)*min(w,pc(t))<3){ok=false;break;}
        }
        if(ok)extend(idx,left-1,need-w);
        for(int i=0;i<k;i++)adj[i]&=~bit(left);
    }
}
void shape(){
    ++shapes;
    p=0;
    for(int i=0;i<k;i++)p+=pc(a[i]);
    p/=2;
    int need=target-d-p;
    if(p<3||need>k*d-2*p||need>d*(d-1))return;
    pool.clear();flips.clear();
    for(Mask s=0;s<bit(k);s++){
        int cross=0,twice=0;
        for(int i=0;i<k;i++)if(s&bit(i)){
            cross+=pc(a[i]&~s);
            twice+=pc(a[i]&s);
        }
        cost[s]=p-cross;
        if(cost[s]<3)flips.push_back(s);
        if(!twice&&pc(s)<d)pool.push_back(s);
    }
    sort(pool.begin(),pool.end(),[](Mask x,Mask y){return pc(x)!=pc(y)?pc(x)>pc(y):x<y;});
    if(d*pc(pool[0])<need)return;
    ++eligible;
    fill(adj,adj+n,0);
    extend(0,d,need);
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
    for(n=18;n<=20;n++){
        if(argc>1&&atoi(argv[1])!=n)continue;
        int M=(n-1)*(n-1)/4;
        for(target=n*(n-1)/4-17;target<M-5;target++){
            int opened=(target-(n*(n-1)/4-17))/2;
            needed=9-opened;
            cap=3+2*opened;
            shapes=eligible=nodes=leaves=risky=0;
            for(d=(2*target+n-1)/n;d<n;d++){
                k=n-1-d;
                if(k>11)abort();
                graphs(0);
            }
            cout<<"PASS "<<n<<" "<<target<<" "<<cap<<" "<<needed<<" "
                <<shapes<<" "<<eligible<<" "<<nodes<<" "<<leaves<<" "<<risky<<endl;
        }
    }
}
