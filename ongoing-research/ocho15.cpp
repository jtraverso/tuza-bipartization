// Independent of the original cut labels. Input: the retained graph6 stream for n=15.
#include <cstdio>
#include <algorithm>
#include <string>
#include <iostream>
using namespace std;
int main() {
    string s;
    int hist[4][21]={},seen=0;
    while(getline(cin,s)){
        if(!s.empty() && s.back()=='\r')s.pop_back();
        if(s.size()!=19 || s[0]!='N')return 1;
        unsigned adj[15]={};
        int e=0,p=0;
        for(int v=1;v<15;v++)for(int u=0;u<v;u++,p++){
            int m=s[1+p/6]-63;
            if(m<0 || m>63)return 2;
            if(m&(32>>(p%6))){
                adj[v]|=1u<<u;
                adj[u]|=1u<<v;
                e++;
            }
        }
        if(e<59 || e>62)return 3;
        seen++;

        int best=e;
        auto test=[&](unsigned side){
            int cost=0;
            for(int i=0;i<15;i++)
                cost+=__builtin_popcount(adj[i]&((side>>i&1)?side:~side));
            best=min(best,cost/2);
        };
        for(int i=0;i<15 && best>6;i++)test(adj[i]);
        if(best>6){
            int cost=e;
            unsigned side=0;
            for(int j=1;j<16384 && best>6;j++){
                int i=__builtin_ctz(j);
                int change=2*__builtin_popcount(adj[i]&side)-__builtin_popcount(adj[i]);
                cost+=(side>>i&1)?-change:change;
                side^=1u<<i;
                best=min(best,cost);
            }
        }
        if(best>20)return 4;
        hist[e-59][best]++;
        if(best>8)return 5;
    }
    for(int i=0;i<4;i++)for(int j=0;j<=20;j++)
        if(hist[i][j])fprintf(stderr,"e=%d cost=%d count=%d\n",59+i,j,hist[i][j]);
    return !cin.eof() || seen!=85577;
}


