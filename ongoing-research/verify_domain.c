/* Independent reader: adjacency resources, no constructor or solver linkage. */
#include <stdint.h>
#include <sys/types.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int read_word(FILE *in,uint32_t *answer) {
    unsigned char raw[4];
    if (fread(raw,1,4,in)!=4) return 0;
    *answer=(uint32_t)raw[0]|((uint32_t)raw[1]<<8)|((uint32_t)raw[2]<<16)|((uint32_t)raw[3]<<24);
    return 1;
}
static int decode(const char *line,int n,unsigned char adj[19][19]) {
    if ((unsigned char)line[0]-63!=n) return 0;
    memset(adj,0,19*19);
    int p=0;
    for (int v=1;v<n;++v) for (int u=0;u<v;++u,++p) {
        unsigned char c=line[1+p/6]; if (c<63||c>126) return 0;
        adj[u][v]=adj[v][u]=((c-63)>>(5-p%6))&1;
    }
    int length=1+(p+5)/6;
    if (line[length]!='\n' && !(line[length]=='\r'&&line[length+1]=='\n')) return 0;
    if (p%6 && (((unsigned char)line[length-1]-63)&((1<<(6-p%6))-1))) return 0;
    return 1;
}
static int packing(FILE *in,unsigned char adj[19][19],int n) {
    unsigned char vertices[21],used[19][19]={0};
    if (fread(vertices,1,21,in)!=21) return 0;
    for (int i=0;i<21;i+=3) {
        for (int a=0;a<3;++a) if (vertices[i+a]>=n) return 0;
        for (int a=0;a<3;++a) for (int b=a+1;b<3;++b) {
            int u=vertices[i+a],v=vertices[i+b];
            if (u==v||!adj[u][v]||used[u][v]) return 0;
            used[u][v]=used[v][u]=1;
        }
    }
    return 1;
}
int main(int argc,char **argv) {
    if (argc!=7) return 2;
    int n=atoi(argv[1]),minimum=atoi(argv[2]),maximum=atoi(argv[6]);
    if (n!=16) return 3;
    FILE *cores=fopen(argv[3],"r"),*proof=fopen(argv[4],"rb"),*marked=fopen(argv[5],"r");
    if (!cores||!proof||!marked) return 4;
    unsigned long long discarded=0,pruned=0,retained=0,cuts=0,below=0,by_edges[182]={0};
    uint32_t ci=0;
    char line[128],image[128];
    while (fgets(line,sizeof(line),cores)) {
        unsigned char base[19][19],adj[19][19],other[19][19];
        int degree[19]={0},e0=0;
        if (!decode(line,n-1,base)) return 5;
        for (int u=0;u<n-1;++u) for (int v=u+1;v<n-1;++v) if (base[u][v]) {
            ++e0; ++degree[u]; ++degree[v];
        }
        off_t position=ftello(proof);
        uint32_t actual,mask; int type;
        if (read_word(proof,&actual)&&read_word(proof,&mask)) {
            type=fgetc(proof);
            if (actual==ci&&mask==0&&type==2) {
                if (!packing(proof,base,n-1)) return 6;
                ++discarded; ++ci; continue;
            }
        }
        if (fseeko(proof,position,SEEK_SET)) return 7;
        for (uint32_t neighbors=0;neighbors<(1u<<(n-1));++neighbors) {
            int d=0;
            for (int v=0;v<n-1;++v) d+=(neighbors>>v)&1;
            int e=e0+d;
            if (e<minimum||e>maximum||n*d>2*e) continue;
            int permitted=1;
            for (int v=0;v<n-1;++v) if (degree[v]+(int)(neighbors>>v&1)<d) permitted=0;
            if (!permitted) continue;
            memcpy(adj,base,sizeof(adj));
            for (int v=0;v<n-1;++v) adj[v][n-1]=adj[n-1][v]=(neighbors>>v)&1;
            if (!read_word(proof,&actual)||!read_word(proof,&mask)) return 8;
            type=fgetc(proof);
            if (actual!=ci||mask!=neighbors) return 9;
            if (type==1) {
                if (!packing(proof,adj,n)) return 10;
                ++pruned;
            } else if (type==0) {
                uint32_t side;
                if (!read_word(proof,&side)) return 11;
                int gate=(n*(n-1)/2+14)/2;
                if (e>=gate && side==UINT32_MAX) return 12;
                if (side!=UINT32_MAX) {
                    if (side>=(1u<<(n-1))) return 13;
                    int cost=0;
                    for (int u=0;u<n;++u) for (int v=u+1;v<n;++v)
                        if (adj[u][v] && ((side>>u&1)==(side>>v&1))) ++cost;
                    if (cost>12) return 14;
                    ++cuts;
                } else ++below;
                if (!fgets(image,sizeof(image),marked)||!decode(image,n,other)||memcmp(adj,other,sizeof(adj))) return 15;
                ++retained; ++by_edges[e];
            } else return 16;
        }
        ++ci;
    }
    if (fgetc(proof)!=EOF||fgetc(marked)!=EOF||ferror(cores)||ferror(proof)||ferror(marked)) return 17;
    fclose(cores); fclose(proof); fclose(marked);
    printf("{\"cores\":%u,\"core_pruning\":%llu,\"extension_pruning\":%llu,\"retained\":%llu,\"cuts\":%llu,\"below_gate\":%llu,\"by_edges\":{",ci,discarded,pruned,retained,cuts,below);
    int first=1;
    for (int e=0;e<182;++e) if (by_edges[e]) { printf("%s\"%d\":%llu",first?"":",",e,by_edges[e]); first=0; }
    puts("}}"); return 0;
}
