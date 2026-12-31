#include <algorithm>
#include <array>
#include <bit>
#include <cstdlib>
#include <iostream>
#include <vector>
using M=unsigned;
using EdgeIndex=std::array<std::array<int,8>,8>;

struct Cut {
    unsigned side;
    M edges;
};

struct CutBudget {
    unsigned side;
    std::array<unsigned,11> parity{};
};

using MedianTable=std::array<std::array<unsigned,93>,63>;

MedianTable medianTable(){
    MedianTable table{};
    for(int L=0;L<=62;++L)for(int eta=-46;eta<=46;++eta){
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

bool perfectLink(M graph,const EdgeIndex& edge,int v,unsigned neighbors,const std::array<int,8>& a){
    for(unsigned use=neighbors;;use=(use-1)&neighbors){
        unsigned inside=neighbors^use;
        int size=std::popcount(use);
        if(!(std::popcount(inside)%2) && size<=a[v]){
            std::array<int,8> bounds{};
            int j=0;
            for(unsigned bits=use;bits;bits&=bits-1) bounds[j++]=a[v]+a[std::countr_zero(bits)]-11;
            std::sort(bounds.begin(),bounds.begin()+size);
            bool hall=true;
            for(int k=0;k<size;++k) if(bounds[k]<=k) hall=false;
            if(hall && 2*matching(graph,edge,inside)==std::popcount(inside))return true;
        }
        if(!use) break;
    }
    return false;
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
    bool mindeg=false;
    for(int i=0;i<8;++i)if(a[i]==need[i]){
        mindeg=true;
        if(perfectLink(graph,edge,i,neighbors[i],a))return false;
    }
    return mindeg;
}

bool buildBudgets(M graph,int e,const std::array<int,8>& need,const std::vector<Cut>& cuts,
                  const MedianTable& table,std::vector<CutBudget>& budgets){
    const int w=55-e, surplus=e-9;
    const unsigned full=w%2?0xaaau:0x555u;
    for(const auto& cut:cuts){
        const int allowance=62-w-2*std::popcount(graph&cut.edges);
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
    if(argc!=2)return 2;
    int e=std::atoi(argv[1]);
    if(e<9 || e>19)return 2;
    EdgeIndex edge{};
    int m=0;
    for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)edge[i][j]=edge[j][i]=m++;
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
    for(unsigned mask=0;mask<256;++mask)if(std::popcount(mask)==5){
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
        for(int i=0;i<8;++i)need[i]=8-std::popcount(graph&incident[i]);

        if(!std::is_sorted(need.begin(),need.end()))continue;
        if(std::any_of(independent.begin(),independent.end(),[=](M mask){return !(mask&graph);}))continue;
        budgets.clear();
        if(!buildBudgets(graph,e,need,cuts,table,budgets))continue;
        ++candidates;
        std::array<unsigned,8> neighbors{};
        for(int i=0;i<8;++i)for(int j=0;j<8;++j)if(i!=j&&(graph>>edge[i][j]&1u))neighbors[i]|=1u<<j;
        if(search(0,e-9,need,a,neighbors,graph,edge,budgets)){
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
