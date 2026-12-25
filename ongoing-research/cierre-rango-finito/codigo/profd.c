// Exhaustive profile table: for each graph (graph6 on stdin) compute e, nu (max edge-disjoint
// triangle packing, exact), b (min uncut edges over bipartitions, exact).
// Output: lines "e nu b count" aggregated.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
static int n, ne;
static int eu[64], ev[64], eid[16][16];
static u64 tri[512]; static int ntri;
static int etri[64][16], netri[64];
static u64 vmask[16];
static int best;
static void rec(u64 avail, int cnt){
  if(cnt>best) best=cnt;
  for(;;){
    if(!avail) return;
    int ub=__builtin_popcountll(avail)/3;
    if(cnt+ub<=best) return;
    int s=0; for(int v=0;v<n;v++) s+=__builtin_popcountll(avail&vmask[v])/2;
    if(cnt+s/3<=best) return;
    int e=__builtin_ctzll(avail);
    int k=0; int list[16];
    for(int i=0;i<netri[e];i++){ u64 t=tri[etri[e][i]]; if((t&avail)==t) list[k++]=etri[e][i]; }
    if(k==0){ avail&=avail-1; continue; }
    for(int i=0;i<k;i++) rec(avail&~tri[list[i]],cnt+1);
    avail&=avail-1; // edge unused
  }
}
static int nu_of(u64 avail){ best=0; rec(avail,0); return best; }
static int bip(const uint16_t *adj, int nn){
  // min uncut over cuts of vertices 0..nn-1 (adj restricted)
  uint32_t side=0; int uncut=0;
  for(int v=0;v<nn;v++) uncut+=__builtin_popcount(adj[v]);
  uncut/=2; int bestb=uncut;
  uint32_t lim=1u<<(nn-1);
  for(uint32_t g=1;g<lim;g++){
    int v=__builtin_ctz(g);
    uint32_t same = (side>>v&1) ? (adj[v]&side) : (adj[v]&~side);
    int sm=__builtin_popcount(same), all=__builtin_popcount(adj[v]);
    uncut += (all-sm)-sm; side^=1u<<v;
    if(uncut<bestb) bestb=uncut;
  }
  return bestb;
}
static signed char mx[64][24][12]; static long cn[64][24][12];
int main(int argc,char**argv){
  char line[256];
  while(fgets(line,sizeof line,stdin)){
    n=line[0]-63; uint16_t adj[16]; memset(adj,0,sizeof adj);
    int bit=0; const char*p=line+1; ne=0;
    for(int j=1;j<n;j++) for(int i=0;i<j;i++){
      int x=(p[bit/6]-63)>>(5-bit%6)&1; bit++;
      if(x){ adj[i]|=1<<j; adj[j]|=1<<i; eu[ne]=i; ev[ne]=j; eid[i][j]=eid[j][i]=ne; ne++; }
    }
    for(int v=0;v<n;v++) vmask[v]=0;
    for(int e=0;e<ne;e++){ vmask[eu[e]]|=1ULL<<e; vmask[ev[e]]|=1ULL<<e; netri[e]=0; }
    ntri=0;
    for(int a=0;a<n;a++) for(int b2=a+1;b2<n;b2++) if(adj[a]>>b2&1) for(int c=b2+1;c<n;c++) if((adj[a]>>c&1)&&(adj[b2]>>c&1)){
      int e1=eid[a][b2],e2=eid[a][c],e3=eid[b2][c];
      tri[ntri]=(1ULL<<e1)|(1ULL<<e2)|(1ULL<<e3);
      etri[e1][netri[e1]++]=ntri; etri[e2][netri[e2]++]=ntri; etri[e3][netri[e3]++]=ntri; ntri++;
    }
    int nu=nu_of(ne==64?~0ULL:((1ULL<<ne)-1));
    int b=bip(adj,n);
    { int dl=99; for(int v=0;v<n;v++){int dd=__builtin_popcount(adj[v]); if(dd<dl) dl=dd;} if(!cn[ne][nu][dl]||b>mx[ne][nu][dl]) mx[ne][nu][dl]=b; cn[ne][nu][dl]++; }
  }
  for(int e=0;e<64;e++) for(int r=0;r<24;r++) for(int d=0;d<12;d++) if(cn[e][r][d]) printf("%d %d %d %d %ld\n",e,r,d,mx[e][r][d],cn[e][r][d]);
  return 0;
}
