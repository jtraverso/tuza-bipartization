#include <algorithm>
#include <array>
#include <bit>
#include <iostream>
#include <vector>
using M=unsigned;
std::array<std::vector<M>,28> triangles;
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
int main(){
    int edge[8][8]={},m=0;
    for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)edge[i][j]=m++;
    for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)for(int k=j+1;k<8;k++){
        int a=edge[i][j],b=edge[i][k],c=edge[j][k];
        M T=(1u<<a)|(1u<<b)|(1u<<c);
        triangles[a].push_back(T);triangles[b].push_back(T);triangles[c].push_back(T);
    }
    const M limit=1u<<28;
    long long checked=0;
    for(M hole=(1u<<7)-1;hole<limit;){
        M H=(limit-1)^hole;
        if(!packs(H,5)){
            std::cout<<"OPEN "<<hole<<"\n";
            return 1;
        }
        ++checked;
        M low=hole&-hole;
        M high=hole+low;
        hole=high|(((hole^high)/low)>>2);
    }
    if(checked!=1184040)return 2;
    std::cout<<"PASS "<<checked<<" labelled 21-edge graphs on eight vertices\n";
}
