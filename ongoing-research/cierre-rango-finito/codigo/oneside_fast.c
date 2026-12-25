// Test "one-sided T1" statement on every graph of the region e-nu >= M(n):
//   exists bipartition (A,B) and a side S such that  uncut(A,B) <= 2 * nu1(S),
//   nu1(S) = max number of edge-disjoint triangles having exactly two vertices in S (one edge inside S, apex across).
// Output per graph class: counts of  ok_maxcut / ok_anycut / fail ; failing graphs printed (graph6) to stderr.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
static int n, ne;
static int eu[64], ev[64], eid[16][16];
static u64 tri[512]; static int ntri; static int tv[512][3];
static int etri[64][16], netri[64];
static u64 vmask[16];
static int best, target; static unsigned char allowed[512];
static void rec(u64 avail, int cnt){
  if(cnt>best) best=cnt;
  if(best>=target) return;
  for(;;){
    if(!avail) return;
    int ub=__builtin_popcountll(avail)/3;
    if(cnt+ub<=best) return;
    int s=0; for(int v=0;v<n;v++) s+=__builtin_popcountll(avail&vmask[v])/2;
    if(cnt+s/3<=best) return;
    int e=__builtin_ctzll(avail);
    int k=0; int list[16];
    for(int i=0;i<netri[e];i++){ int id=etri[e][i]; u64 t=tri[id]; if(allowed[id]&&(t&avail)==t) list[k++]=id; }
    if(k==0){ avail&=avail-1; continue; }
    for(int i=0;i<k;i++){ rec(avail&~tri[list[i]],cnt+1); if(best>=target) return; }
    avail&=avail-1;
  }
}
static int nu_all(int tgt){ for(int i=0;i<ntri;i++) allowed[i]=1; best=0; target=tgt; rec(ne==64?~0ULL:((1ULL<<ne)-1),0); return best; }
static int nu1(uint32_t S,int tgt){ // triangles with exactly two vertices in S
  u64 av=0; for(int i=0;i<ntri;i++){ int c=(S>>tv[i][0]&1)+(S>>tv[i][1]&1)+(S>>tv[i][2]&1); allowed[i]=(c==2); if(c==2) av|=tri[i]; }
  best=0; target=tgt; rec(av,0); return best; }
static long okmax, okany, fail, total;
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
      tri[ntri]=(1ULL<<e1)|(1ULL<<e2)|(1ULL<<e3); tv[ntri][0]=a; tv[ntri][1]=b2; tv[ntri][2]=c;
      etri[e1][netri[e1]++]=ntri; etri[e2][netri[e2]++]=ntri; etri[e3][netri[e3]++]=ntri; ntri++;
    }
    int Mn=n*(n-1)/4+1; if(ne<Mn) continue;
    int nu=nu_all(ne-Mn+1);   /* stops as soon as a packing proves the graph is outside the region */
    if(ne-nu < Mn) continue;
    total++;
    // pass 1: find b ; pass 2: test cuts
    uint32_t full=(1u<<n)-1, lim=1u<<(n-1);
    int bestb=1000;
    for(int pass=0;pass<3;pass++){
      uint32_t side=0; int uncut=ne; int found=0;
      for(uint32_t g=0;g<lim;g++){
        if(g){ int v=__builtin_ctz(g);
          uint32_t same=(side>>v&1)?(adj[v]&side):(adj[v]&~side&full);
          int sm=__builtin_popcount(same), all=__builtin_popcount(adj[v]);
          uncut+=(all-sm)-sm; side^=1u<<v; }
        if(pass==0){ if(uncut<bestb) bestb=uncut; continue; }
        if(pass==1 && uncut!=bestb) continue;
        if(pass==2 && (uncut==bestb || uncut>2*nu)) continue;
        if(uncut==0){ found=1; break; }
        int need=(uncut+1)/2;
        // edges inside side / other
        int ea=0; for(int e=0;e<ne;e++) if((side>>eu[e]&1)&&(side>>ev[e]&1)) ea++;
        int eb=uncut-ea;
        if(ea>=need && nu1(side,need)>=need){ found=1; break; }
        if(eb>=need && nu1(~side&full,need)>=need){ found=1; break; }
      }
      if(pass==1 && found){ okmax++; break; }
      if(pass==2){ if(found) okany++; else { fail++; fprintf(stderr,"FAIL n=%d e=%d nu=%d b=%d %s",n,ne,nu,bestb,line); } }
    }
  }
  printf("region graphs %ld : ok with a max cut %ld, ok only with another cut %ld, FAIL %ld\n",total,okmax,okany,fail);
  return 0;
}
