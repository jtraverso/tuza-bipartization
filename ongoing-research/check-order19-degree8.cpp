#include <algorithm>
#include <array>
#include <bit>
#include <cstdlib>
#include <iostream>
#include <vector>
using M=unsigned;
int minimum;
int boundAlpha;
int totalEdges;
int maxCross;

// Entries used only in the 109-edge packing-number-23 check.
std::array<std::vector<M>,28> triangles;
using EdgeIndex=std::array<std::array<int,8>,8>;

struct Cut {
    unsigned side;
    M edges;
};

struct CutBudget {
    unsigned side;
    std::array<unsigned,17> parity{};
};

using MedianTable=std::array<std::array<unsigned,93>,65>;

MedianTable medianTable(){
    MedianTable table{};
    for(int L=0;L<=64;++L)for(int eta=-46;eta<=46;++eta){
        for(int m=-8;m<=8;++m){
            const int slack=L-std::abs(m);
            if(std::abs(eta-11*m)>slack)continue;
            for(int odd=0;odd<=11;++odd){
                const int changes=m%2?11-odd:odd;
                if(changes<=slack && (odd-eta)%2==0)table[L][eta+46]|=1u<<odd;
            }
        }
    }
    return table;
}

bool packs(M H,int target){
    if(!target)return true;
    if(std::popcount(H)<3*target)return false;
    int best=0,minCount=57,eligible=0;
    for(M edges=H;edges;edges&=edges-1){
        int i=std::countr_zero(edges), count=0;
        for(M tri:triangles[i])count+=((H&tri)==tri);
        if(count)++eligible;
        if(count<minCount){minCount=count;best=i;}
    }
    if(eligible<3*target)return false;
    for(M tri:triangles[best])if((H&tri)==tri && packs(H^tri,target-1))return true;
    return packs(H^(1u<<best),target);
}

int matching(M H,const EdgeIndex& edge,unsigned vertices){
    if(!vertices)return 0;
    int u=std::countr_zero(vertices);
    unsigned others=vertices&(vertices-1);
    int best=matching(H,edge,others);
    for(unsigned left=others;left;left&=left-1){
        int v=std::countr_zero(left);
        if(H&(1u<<edge[u][v]))best=std::max(best,1+matching(H,edge,others^(1u<<v)));
    }
    return best;
}

using Overlap=std::array<std::array<int,8>,8>;
bool reservesFour(M graph,const EdgeIndex& edge,int v,unsigned neighbors,const std::array<int,8>& a,const Overlap& overlap){
    for(unsigned use=neighbors;;use=(use-1)&neighbors){
        unsigned inside=neighbors^use;
        int size=std::popcount(use);
        if(size<=a[v]){
            std::array<int,8> bounds{};
            int j=0;
            for(unsigned bits=use;bits;bits&=bits-1) bounds[j++]=overlap[v][std::countr_zero(bits)];
            std::sort(bounds.begin(),bounds.begin()+size);
            bool hall=true;
            for(int k=0;k<size;++k) if(bounds[k]<=k) hall=false;
            if(hall && size+matching(graph,edge,inside)+(a[v]-size)/2>=4)return true;
        }
        if(!use) break;
    }
    return false;
}

bool stronger(M graph,const EdgeIndex& edge,const std::array<int,8>& a,const std::array<int,8>& need,const std::array<unsigned,8>& neighbors){
    // A single common neighbor suffices when the rest of a pivot link
    // can already supply the other bases. Such row pairs must be disjoint.
    std::array<unsigned,8> forbidden{};
    bool hasPivot=false;
    for(int v=0;v<8;++v)if(a[v]==need[v]) {
        hasPivot=true;
        for(unsigned left=neighbors[v];left;left&=left-1){
            const int u=std::countr_zero(left);
            if(a[v]>=1 && matching(graph,edge,neighbors[v]^(1u<<u))+(a[v]+1)/2>=4){
                forbidden[v]|=1u<<u; forbidden[u]|=1u<<v;
            }
        }
    }
    if(!hasPivot)return false;
    std::array<int,256> weight{};
    std::array<bool,256> clique{};clique[0]=true;
    for(unsigned S=1;S<256;++S){
        int v=std::countr_zero(S);unsigned R=S&(S-1);
        weight[S]=a[v]+weight[R];
        clique[S]=clique[R] && !(R&~forbidden[v]);
        if(clique[S] && weight[S]>11)return false;
    }
    // A clique of forbidden rows uses disjoint sets of clique neighbors.
    // Its whole union is unavailable to any row forbidden to all of it.
    Overlap overlap{};
    for(int u=0;u<8;++u)for(int v=u+1;v<8;++v){
        int saved=0;
        unsigned common=forbidden[u]&forbidden[v];
        for(unsigned S=common;S;S=(S-1)&common)if(clique[S])saved=std::max(saved,weight[S]);
        overlap[u][v]=overlap[v][u]=a[u]+a[v]-11+saved;
    }
    for(int v=0;v<8;++v)if(a[v]==need[v] && reservesFour(graph,edge,v,neighbors[v],a,overlap))return false;
    if(totalEdges!=109 || !packs(graph,3))return true;
    // Four interlocking overlaps reserve the four edges of a cycle in A.
    for(int u=0;u<8;++u)for(int v=u+1;v<8;++v)for(int x=u+1;x<8;++x)for(int y=u+1;y<8;++y){
        if(v==x || v==y || x==y || v>y)continue;
        std::array<int,4> thresholds{overlap[u][v],overlap[v][x],overlap[x][y],overlap[y][u]};
        std::sort(thresholds.begin(),thresholds.end());
        if(thresholds[0]>=1 && thresholds[1]>=2 && thresholds[2]>=3 && thresholds[3]>=4)return false;
    }
    return true;
}

bool search(int v,int surplus,const std::array<int,8>& need,std::array<int,8>& a,
            const std::array<unsigned,8>& neighbors,M graph,const EdgeIndex& edge,
            const std::vector<CutBudget>& cuts){
    if(v<8){
        const int minExtra=v==7?surplus:0;
        const int maxExtra=std::min(surplus,11-need[v]);
        for(int z=minExtra;z<=maxExtra;++z){
            a[v]=need[v]+z;
            if(search(v+1,surplus-z,need,a,neighbors,graph,edge,cuts))return true;
        }
        return false;
    }
    unsigned parity=(1u<<12)-1;
    for(const auto& cut:cuts){
        int extra=0;
        for(unsigned bits=cut.side;bits;bits&=bits-1){
            const int i=std::countr_zero(bits);
            extra+=a[i]-need[i];
        }
        parity &= cut.parity[extra];
        if(!parity)return false;
    }
    return stronger(graph,edge,a,need,neighbors);
}

bool buildBudgets(M graph,int e,const std::array<int,8>& need,const std::vector<Cut>& cuts,
                  const MedianTable& table,std::vector<CutBudget>& budgets){
    const int w=totalEdges-55-e, surplus=w+2*e-8*minimum;
    const unsigned full=w%2?0xaaau:0x555u;
    for(const auto& cut:cuts){
        const int allowance=2*(maxCross-30)-w-2*std::popcount(graph&cut.edges);
        if(allowance<0)return false;
        int inside=0, outside=0, baseline=0;
        for(int i=0;i<8;++i){
            if(cut.side>>i&1u){
                baseline+=need[i];
                inside+=11-need[i];
            }else outside+=11-need[i];
        }
        CutBudget budget{cut.side};
        unsigned unionMask=0;
        bool unrestricted=true;
        for(int extra=std::max(0,surplus-outside);extra<=std::min(surplus,inside);++extra){
            int eta=2*(baseline+extra)-w;
            budget.parity[extra]=table[allowance][eta+46];
            unionMask|=budget.parity[extra];
            if(budget.parity[extra]!=full)unrestricted=false;
        }
        if(!unionMask)return false;
        if(!unrestricted)budgets.push_back(budget);
    }
    return true;
}

int main(int argc,char** argv){
    if(argc!=2 && argc!=3)return 2;
    int e=std::atoi(argv[1]);
    totalEdges=argc==2?110:109;
    maxCross=argc==2?61:62;
    minimum=argc==2?8:std::atoi(argv[2]);
    boundAlpha=argc==2?4:(minimum==8?6:5);
    if(minimum<8 || minimum>9 || e>(argc==2?19:20) || e<8*minimum-(totalEdges-55))return 2;
    EdgeIndex edge{};
    int m=0;
    for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)edge[i][j]=edge[j][i]=m++;
    for(int i=0;i<8;++i)for(int j=i+1;j<8;++j)for(int k=j+1;k<8;++k){
        int a=edge[i][j], b=edge[j][k], c=edge[i][k];
        M tri=(1u<<a)|(1u<<b)|(1u<<c);
        triangles[a].push_back(tri);triangles[b].push_back(tri);triangles[c].push_back(tri);
    }
    std::vector<Cut> cuts;
    for(int smaller=4;smaller>=1;--smaller){
        for(unsigned side=1;side<128;++side){
            int count=std::popcount(side);
            if(std::min(count,8-count)!=smaller)continue;
            M crossing=0;
            for(int u=0;u<8;++u)for(int v=u+1;v<8;++v){
                if(((side>>u)^(side>>v))&1)crossing|=1u<<edge[u][v];
            }
            cuts.push_back({side,crossing});
        }
    }
    const M limit=1u<<28;
    std::array<M,8> incident{};
    std::vector<M> independent;
    for(int i=0;i<8;++i)for(int j=i+1;j<8;++j){
        incident[i]|=1u<<edge[i][j]; incident[j]|=1u<<edge[i][j];
    }
    for(unsigned mask=0;mask<256;++mask)if(std::popcount(mask)==boundAlpha+1){
        M em=0;
        for(int i=0;i<8;++i)for(int j=i+1;j<8;++j)if((mask>>i&1u)&&(mask>>j&1u))em|=1u<<edge[i][j];
        independent.push_back(em);
    }
    long long scanned=0, candidates=0;
    const MedianTable table=medianTable();
    std::vector<CutBudget> budgets;
    budgets.reserve(cuts.size());
    for(M H=(1u<<e)-1;H<limit;){
        M low=H&-H, high=H+low;
        ++scanned;
        M graph=H;
        H=high|(((H^high)/low)>>2);
        std::array<int,8> need{},a{};
        for(int i=0;i<8;++i)need[i]=minimum-std::popcount(graph&incident[i]);

        if(!std::is_sorted(need.begin(),need.end()))continue;
        if(std::any_of(independent.begin(),independent.end(),[=](M mask){return !(mask&graph);}))continue;
        budgets.clear();
        if(!buildBudgets(graph,e,need,cuts,table,budgets))continue;
        ++candidates;
        std::array<unsigned,8> neighbors{};
        for(int i=0;i<8;++i)for(int j=0;j<8;++j)if(i!=j&&(graph>>edge[i][j]&1u))neighbors[i]|=1u<<j;
        if(totalEdges==109 && packs(graph,4))continue;
        if(search(0,totalEdges-55+e-8*minimum,need,a,neighbors,graph,edge,budgets)){
            std::cout<<"OPEN at "<<e<<" separator edges: mask "<<graph<<"\n";
            return 1;
        }
    }
    long long expected=1;
    for(int i=1;i<=e;++i)expected=expected*(29-i)/i;
    if(scanned!=expected)return 2;
    std::cout<<"PASS at "<<e<<" separator edges: "<<scanned<<" masks and "
             <<candidates<<" candidates after symmetry and cut prefilters\n";
}
