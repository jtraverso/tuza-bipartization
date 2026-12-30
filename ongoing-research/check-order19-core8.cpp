#include <algorithm>
#include <array>
#include <bit>
#include <cstdlib>
#include <iostream>
#include <vector>
using M=unsigned;
std::array<std::vector<M>,28> triangles;
using EdgeIndex=std::array<std::array<int,8>,8>;

struct Cut {
    unsigned side;
    M edges;
};

bool packs(M H, int p){
    if(p==0) return true;
    if(std::popcount(H)<3*p) return false;
    int best=0, t=57, viable=0;
    for(M left=H;left;left&=left-1){
        int i=std::countr_zero(left), degree=0;
        for(M T:triangles[i]) degree+=((T&H)==T);
        if(degree>0)++viable;
        if(degree<t){t=degree;best=i;}
    }
    if(viable<3*p)return false;
    for(M T:triangles[best]) if((T&H)==T && packs(H^T,p-1))return true;
    return packs(H^(1u<<best),p);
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

bool coreExcluded(M graph,int e,const EdgeIndex& edge,const std::vector<Cut>& cuts,
                  const std::array<int,77>& dispersion){
    std::array<int,8> degreeNeed{};
    unsigned forced=0;
    for(int v=0;v<8;++v){
        unsigned neighbors=0;
        for(int u=0;u<8;++u)if(u!=v&&(graph&(1u<<edge[u][v])))neighbors|=1u<<u;
        degreeNeed[v]=9-std::popcount(neighbors);
        if(degreeNeed[v]/2+matching(graph,edge,neighbors)>=4)forced|=1u<<v;
    }
    int surplus=e-17;
    if(std::popcount(forced)>surplus)return true;
    int spokes=55-e;
    std::array<int,256> need{},cutCost{};
    for(unsigned side=1;side<128;++side)
        need[side]=need[side&(side-1)]+degreeNeed[std::countr_zero(side)];
    for(const auto& cut:cuts)cutCost[cut.side]=spokes+2*std::popcount(graph&cut.edges);
    for(int first=0;first<(surplus?8:1);++first){
        for(int second=first;second<(surplus==2?8:first+1);++second){
            unsigned lifted=surplus?(1u<<first):0;
            if(surplus==2)lifted|=1u<<second;
            if(forced&~lifted)continue;
            bool possible=true;
            for(const auto& cut:cuts){
                unsigned side=cut.side;
                int arms=need[side]+(surplus>=1?((side>>first)&1u):0)
                                  +(surplus==2?((side>>second)&1u):0);
                if(cutCost[side]+dispersion[2*arms-spokes+38]>62){
                    possible=false;
                    break;
                }
            }
            if(possible)return false;
        }
    }
    return true;
}

int main(int argc,char** argv){
    int e=argc==2?std::atoi(argv[1]):21;
    if(argc>2 || e<17 || e>21)return 2;
    EdgeIndex edge{};
    int m=0;
    for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)edge[i][j]=edge[j][i]=m++;
    for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)for(int k=j+1;k<8;k++){
        int a=edge[i][j],b=edge[i][k],c=edge[j][k];
        M T=(1u<<a)|(1u<<b)|(1u<<c);
        triangles[a].push_back(T);triangles[b].push_back(T);triangles[c].push_back(T);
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
    std::array<int,77> dispersion{};
    for(int eta=-38;eta<=38;++eta){
        int value=100;
        for(int median=-8;median<=8;++median)
            value=std::min(value,std::abs(median)+std::abs(eta-11*median));
        dispersion[eta+38]=value;
    }
    const M limit=1u<<28;
    long long checked=0, nonPacking=0;
    for(M hole=(1u<<(28-e))-1;hole<limit;){
        M H=(limit-1)^hole;
        bool excluded=e<=19?coreExcluded(H,e,edge,cuts,dispersion):
            e==20&&std::any_of(cuts.begin(),cuts.end(),
                [=](const Cut& cut){return std::popcount(cut.edges&H)>=14;});
        if(excluded)++nonPacking;
        else if(!packs(H,5)){
            std::cout<<"OPEN "<<e<<" edges, missing-edge mask "<<hole<<"\n";
            return 1;
        }
        ++checked;
        M low=hole&-hole;
        M high=hole+low;
        hole=high|(((hole^high)/low)>>2);
    }
    long long expected=1;
    for(int i=1;i<=28-e;++i)expected=expected*(29-i)/i;
    if(checked!=expected)return 2;
    std::cout<<"PASS "<<checked<<" labelled "<<e<<"-edge graphs on eight vertices";
    if(e<21)std::cout<<" ("<<nonPacking<<" cut or link witnesses, "<<checked-nonPacking<<" packing witnesses)";
    std::cout<<"\n";
}
