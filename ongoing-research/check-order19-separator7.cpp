#include <algorithm>
#include <array>
#include <bit>
#include <cstdlib>
#include <iostream>
#include <vector>
using M=unsigned;
using Row=std::array<int,10>;
using Adj=std::array<M,10>;
struct Cut { M side; int count; };
using EdgeIndex=std::array<std::array<int,7>,7>;
struct Budget { M side; std::array<M,8> parity{}; };
using Table=std::array<std::array<M,133>,85>;

Table makeTable(){
    Table T{};
    for(int l=0;l<=84;++l)for(int eta=-66;eta<=66;++eta)for(int m=-10;m<=10;++m){
        int budget=l-std::abs(m);
        if(std::abs(eta-9*m)>budget)continue;
        for(int odd=0;odd<=9;++odd){
            int mismatch=m%2?9-odd:odd;
            if(mismatch<=budget && (odd-eta)%2==0)T[l][eta+66]|=1u<<odd;
        }
    }
    return T;
}

void add(Adj& g,int u,int v){g[u]|=1u<<v;g[v]|=1u<<u;}

bool perfect(M inside,const Adj& adj){
    if(!inside)return true;
    int v=std::countr_zero(inside);
    inside &= inside-1;
    for(M p=inside&adj[v];p;p&=p-1)if(perfect(inside^(p&-p),adj))return true;
    return false;
}

bool link(const Adj& adj,const Row& a,int v){
    M neighbors=adj[v];
    for(M X=neighbors;;X=(X-1)&neighbors){
        int n=std::popcount(X);
        if(n<=a[v] && (a[v]-n)%2==0){
            Row bound{};
            int i=0;
            for(M p=X;p;p&=p-1)bound[i++]=a[v]+a[std::countr_zero(p)]-9;
            std::sort(bound.begin(),bound.begin()+n);
            bool hall=true;
            for(int j=0;j<n;++j)if(bound[j]<=j)hall=false;
            if(hall && perfect(neighbors^X,adj))return true;
        }
        if(!X)return false;
    }
}

bool allocation(int v,int spare,Row& extra,const Row& need,M forced,M possiblePivots,const Adj& adj,
                const std::vector<Budget>& tests){
    if(v<7){
        int min=(forced>>v)&1u;
        int max=std::min(spare,9-need[v]);
        if(v==6){if(spare<min)return false;min=spare;}
        for(int z=min;z<=max;++z){
            extra[v]=z;
            if(allocation(v+1,spare-z,extra,need,forced,possiblePivots,adj,tests))return true;
        }
        return false;
    }
    unsigned parity=1023;
    for(const auto& test:tests){
        int q=0;
        for(M p=test.side&127;p;p&=p-1)q+=extra[std::countr_zero(p)];
        if(!(parity &= test.parity[q]))return false;
    }
    Row a=need;
    M pivots=0;
    for(int i=0;i<7;++i){a[i]+=extra[i];if(!extra[i] && (possiblePivots>>i&1u))pivots|=1u<<i;}
    if(!pivots)return false;
    for(M p=pivots;p;p&=p-1)if(link(adj,a,std::countr_zero(p)))return false;
    return true;
}

// The three vertices of W have identical neighbors in the nine-clique.
bool excludeAttachments(int s,int z,M mask,const Adj& separator,const std::vector<Cut>& cuts,
                        const Table& table,long long& parityChecks,bool packing23){
    Adj core=separator;
    if(z>=1)add(core,7,8);
    if(z>=2)add(core,7,9);
    if(z==3)add(core,8,9);
    const int allowanceConstant=82+2*int(packing23);
    long long left=0;
    std::vector<Budget> tests;
    tests.reserve(512);
    for(M w0=0;w0<128;++w0)for(M w1=z<=1 || z==3?w0:0;w1<128;++w1){
      for(M w2=z==1?0:w1;w2<128;++w2){
        std::array<M,3> W{w0,w1,w2};
        std::array<int,3> wDegree{std::popcount(w0),std::popcount(w1),std::popcount(w2)};
        const int w=74-int(packing23)-z-s-wDegree[0]-wDegree[1]-wDegree[2];
        bool failed=false;
        for(const auto& cut:cuts){
            std::array<int,3> leftEdges{};
            for(int j=0;j<3;++j)leftEdges[j]=std::popcount(cut.side&W[j]);
            int best=0;
            for(M T=0;T<8;++T){
                int c=0;
                if(z && ((T^(T>>1))&1u))++c;
                if(z>=2 && ((T^(T>>2))&1u))++c;
                if(z==3 && (((T>>1)^(T>>2))&1u))++c;
                for(int j=0;j<3;++j)c+=T>>j&1u?wDegree[j]-leftEdges[j]:leftEdges[j];
                best=std::max(best,c);
            }
            if(w+2*(best+cut.count)>allowanceConstant){failed=true;break;}
        }
        if(failed)continue;
        Adj adj=core;
        Row need{};
        int surplus=w-27;
        M pivots=0,forced=0;
        for(int j=0;j<3;++j){
            need[7+j]=9;
            for(M p=W[j];p;p&=p-1)add(adj,std::countr_zero(p),7+j);
        }
        for(int i=0;i<7;++i){
            int d=std::popcount(adj[i]);
            need[i]=std::max(0,8-d);
            if(d<=8)pivots|=1u<<i;
            surplus-=need[i];
        }
        if(surplus<0 || !pivots)continue;
        for(M p=pivots;p;p&=p-1){int i=std::countr_zero(p);if(link(adj,need,i))forced|=1u<<i;}
        if(std::popcount(forced)>surplus)continue;
        tests.clear();
        for(const auto& cut:cuts){
          if(failed)break;
          for(M T=0;T<8;++T){
            M side=cut.side|(T<<7);
            if(!side)continue;
            int c=0, arms=0;
            for(M p=side;p;p&=p-1){int v=std::countr_zero(p);c+=std::popcount(adj[v]&(1023^side));arms+=need[v];}
            int allowance=allowanceConstant-w-2*c;
            if(allowance<0){failed=true;break;}
            Budget test{side};
            M validity=0;
            for(int extra=0;extra<=surplus;++extra){
                const int eta=2*(arms+extra)-w;
                if(std::abs(eta)<=w)test.parity[extra]=table[allowance][eta+66];
                validity |= test.parity[extra];
            }
            if(!validity){failed=true;break;}
            tests.push_back(test);
          }
        }
        if(failed)continue;
        ++left;
        Row extra{};
        if(allocation(0,surplus,extra,need,forced,pivots,adj,tests)){
            std::cout<<"OPEN at "<<s<<' '<<z<<" with separator mask "<<mask
                     <<" and attachment masks "<<w0<<' '<<w1<<' '<<w2<<'\n';
            return false;
        }
      }
    }
    parityChecks+=left;
    return true;
}

M nextMask(M mask){
    const M first=mask&-mask;
    const M carry=mask+first;
    return carry|(((carry^mask)/first)>>2);
}

void markRelabelings(M mask,const std::vector<std::pair<int,int>>& edges,const EdgeIndex& index,
                     std::vector<bool>& seen){
    std::array<int,7> permutation{0,1,2,3,4,5,6};
    do{
        M moved=0;
        for(M left=mask;left;left&=left-1){
            const auto [u,v]=edges[std::countr_zero(left)];
            moved |= 1u<<index[permutation[u]][permutation[v]];
        }
        seen[moved]=true;
    }while(std::next_permutation(permutation.begin(),permutation.end()));
}

bool packsFour(M mask,const std::vector<M>& triangles,int need=4,std::size_t first=0){
    if(!need)return true;
    if(std::popcount(mask)<3*need)return false;
    for(std::size_t i=first;i<triangles.size();++i){
        const M t=triangles[i];
        if((mask&t)==t && packsFour(mask^t,triangles,need-1,i+1))return true;
    }
    return false;
}

int main(int argc,char** argv){
    if(argc!=2 && argc!=3)return 2;
    const bool packing23=argc==3 && std::atoi(argv[2])==23;
    if(argc==3 && !packing23)return 2;
    const int s=std::atoi(argv[1]);
    const int minEdges=9+int(packing23);
    const int maxZ=2+int(packing23);
    const int cutTerm=3+3*int(packing23);
    if(s<minEdges || s>15)return 2;
    const Table table=makeTable();
    std::vector<std::pair<int,int>> edges;
    EdgeIndex index{};
    for(int u=0;u<7;++u)for(int v=u+1;v<7;++v){
        index[u][v]=index[v][u]=static_cast<int>(edges.size());
        edges.emplace_back(u,v);
    }
    std::vector<M> triangles;
    for(int i=0;i<7;++i)for(int j=i+1;j<7;++j)for(int k=j+1;k<7;++k)
        triangles.push_back((1u<<index[i][j])|(1u<<index[i][k])|(1u<<index[j][k]));
    std::vector<M> independent;
    for(M mask=31;mask<128;mask=nextMask(mask)){
        M pairs=0;
        for(unsigned i=0;i<edges.size();++i){
            const auto [u,v]=edges[i];
            if((mask>>u&1u) && (mask>>v&1u))pairs|=1u<<i;
        }
        independent.push_back(pairs);
    }
    std::vector<bool> seen(1u<<21);
    std::array<long long,4> types{},parityChecks{};
    long long scanned=0;
    for(M mask=(1u<<s)-1;mask<(1u<<21);mask=nextMask(mask)){
        ++scanned;
        if(seen[mask])continue;
        if(!packing23 && std::any_of(independent.begin(),independent.end(),[=](M set){return !(mask&set);}))continue;
        Adj separator{};
        for(M left=mask;left;left&=left-1){
            const auto [u,v]=edges[std::countr_zero(left)];
            add(separator,u,v);
        }
        std::vector<Cut> cuts;
        int maxCut=0;
        for(M side=0;side<64;++side){
            int count=0;
            for(M p=side;p;p&=p-1)count+=std::popcount(separator[std::countr_zero(p)]&(127^side));
            cuts.push_back({side,count});
            maxCut=std::max(maxCut,count);
        }
        if(2*maxCut>s+std::min(maxZ,s-minEdges)+cutTerm)continue;
        markRelabelings(mask,edges,index,seen);
        if(packing23 && packsFour(mask,triangles))continue;
        std::sort(cuts.begin(),cuts.end(),[](const Cut& a,const Cut& b){return a.count>b.count;});
        for(int z=0;z<=maxZ;++z){
            if(s<minEdges+z || 2*maxCut>s+z+cutTerm)continue;
            ++types[z];
            if(!excludeAttachments(s,z,mask,separator,cuts,table,parityChecks[z],packing23))return 1;
        }
    }
    long long expected=1;
    for(int i=1;i<=s;++i)expected=expected*(22-i)/i;
    if(scanned!=expected)return 2;
    std::cout<<"PASS at "<<s<<" separator edges: "<<scanned<<" masks";
    for(int z=0;z<=maxZ;++z)std::cout<<", z="<<z<<": "<<types[z]<<" types and "<<parityChecks[z]<<" attachments passed to the allocation check";
    std::cout<<'\n';
}
