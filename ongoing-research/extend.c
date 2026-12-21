/* Complete minimum-degree augmentation; only positive physical pruning. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { uint64_t w[3]; } Bits;
static Bits triangles[969];
static unsigned char vertices[969][3],chosen[21];
static int nt,budget;

static Bits edge(int u,int v) {
    if (u>v) { int t=u; u=v; v=t; }
    int p=v*(v-1)/2+u;
    Bits b={{0,0,0}}; b.w[p/64]=(uint64_t)1<<(p%64); return b;
}
static Bits join(Bits a,Bits b) {
    for (int k=0;k<3;++k) a.w[k]|=b.w[k]; return a;
}
static int intersects(Bits a,Bits b) {
    return (a.w[0]&b.w[0])||(a.w[1]&b.w[1])||(a.w[2]&b.w[2]);
}
static void list(uint32_t *adj,int n) {
    nt=0;
    for (int u=0;u<n;++u) for (int v=u+1;v<n;++v) if (adj[u]>>v&1)
        for (int w=v+1;w<n;++w) if ((adj[u]>>w&1)&&(adj[v]>>w&1)) {
            triangles[nt]=join(join(edge(u,v),edge(u,w)),edge(v,w));
            vertices[nt][0]=u; vertices[nt][1]=v; vertices[nt++][2]=w;
        }
}
static int greedy(void) {
    for (int start=0;start<nt;++start) {
        Bits used={{0,0,0}}; int k=0;
        for (int step=0;step<nt;++step) {
            int i=(start+step)%nt;
            if (intersects(used,triangles[i])) continue;
            used=join(used,triangles[i]); memcpy(chosen+3*k,vertices[i],3);
            if (++k==7) return 1;
        }
    }
    return 0;
}
static int seven(int start,int need,Bits used) {
    if (!need) return 1;
    if (budget==0) return 0;
    if (budget>0) --budget;
    int available=0;
    for (int i=start;i<nt;++i) available+=!intersects(used,triangles[i]);
    if (available<need) return 0;
    for (int i=start;i<=nt-need;++i) {
        if (intersects(used,triangles[i])) continue;
        memcpy(chosen+3*(7-need),vertices[i],3);
        if (seven(i+1,need-1,join(used,triangles[i]))) return 1;
        if (!budget) break;
    }
    return 0;
}
static int physical_seven(uint32_t *adj,int n,int limit) {
    list(adj,n); if (greedy()) return 1;
    budget=limit; Bits used={{0,0,0}}; return seven(0,7,used);
}
static void word(FILE *out,uint32_t x) {
    for (int k=0;k<4;++k) fputc((x>>(8*k))&255,out);
}
static void header(FILE *out,int core,int mask,int kind) {
    word(out,core); word(out,mask); fputc(kind,out);
}
static void encode(FILE *out,uint32_t *adj,int n) {
    fputc(n+63,out); int byte=0,fill=0;
    for (int v=1;v<n;++v) for (int u=0;u<v;++u) {
        byte=(byte<<1)|(adj[u]>>v&1);
        if (++fill==6) { fputc(byte+63,out); byte=0; fill=0; }
    }
    if (fill) fputc((byte<<(6-fill))+63,out); fputc('\n',out);
}
int main(int argc,char **argv) {
    if (argc!=8) return 2;
    int n=atoi(argv[1]),minimum=atoi(argv[2]),maximum=atoi(argv[7]);
    if (n!=16) return 3;
    FILE *in=fopen(argv[3],"r"),*log=fopen(argv[4],"wb"),*keep=fopen(argv[5],"w");
    if (!in||!log||!keep) return 4;
    int exact_limit=atoi(argv[6]),core=0;
    unsigned long long cuts=0,prunes=0,core_prunes=0,unpaid=0;
    int sides=1<<(n-1); int *cut=malloc(sides*sizeof(int));
    if (!cut) return 5;
    char line[128];
    while (fgets(line,sizeof(line),in)) {
        if (line[0]-63!=n-1) return 6;
        uint32_t base[19]={0}; int degree[19]={0},e0=0;
        for (int v=1;v<n-1;++v) for (int u=0;u<v;++u) {
            int p=v*(v-1)/2+u;
            if (((line[1+p/6]-63)>>(5-p%6))&1) {
                base[u]|=1u<<v; base[v]|=1u<<u; ++degree[u]; ++degree[v]; ++e0;
            }
        }
        if (physical_seven(base,n-1,exact_limit)) {
            header(log,core,0,2); fwrite(chosen,1,21,log); ++core_prunes; ++core; continue;
        }
        for (uint32_t mask=0;mask<(uint32_t)sides;++mask) {
            int d=__builtin_popcount(mask),e=e0+d;
            if (e<minimum||e>maximum||n*d>2*e) continue;
            int ok=1;
            for (int u=0;u<n-1;++u) if (degree[u]+(int)(mask>>u&1)<d) { ok=0; break; }
            if (!ok) continue;
            uint32_t adj[19]; memcpy(adj,base,sizeof(adj)); adj[n-1]=mask;
            for (int u=0;u<n-1;++u) if (mask>>u&1) adj[u]|=1u<<(n-1);
            if (physical_seven(adj,n,exact_limit)) {
                header(log,core,mask,1); fwrite(chosen,1,21,log); ++prunes; continue;
            }
            int gate=(n*(n-1)/2+14)/2,side=-1;
            if (e>=gate) {
                cut[0]=0;
                for (int s=0;s<sides;++s) {
                    if (s) {
                        int v=__builtin_ctz((unsigned)s),rest=s&(s-1);
                        cut[s]=cut[rest]+__builtin_popcount(adj[v])-2*__builtin_popcount(adj[v]&rest);
                    }
                    if (e-cut[s]<=12) { side=s; break; }
                }
                if (side<0 && physical_seven(adj,n,-1)) {
                    header(log,core,mask,1); fwrite(chosen,1,21,log); ++prunes; continue;
                }
                if (side<0) ++unpaid; else ++cuts;
            }
            header(log,core,mask,0); word(log,side<0?UINT32_MAX:(uint32_t)side);
            encode(keep,adj,n);
        }
        ++core;
        if (core%1000==0) { fprintf(stderr,"core=%d keep_cuts=%llu prune=%llu core_prune=%llu unpaid=%llu\n",core,cuts,prunes,core_prunes,unpaid); fflush(stderr); }
    }
    if (ferror(in)||ferror(log)||ferror(keep)||fclose(log)||fclose(keep)) return 7;
    fclose(in); free(cut);
    printf("{\"cores\":%d,\"cuts\":%llu,\"extension_pruning\":%llu,\"core_pruning\":%llu,\"unpaid\":%llu}\n",core,cuts,prunes,core_prunes,unpaid);
    return 0;
}
