#include <math.h>
#include <string.h>
#include <stdlib.h>
/* maximise -sum M_ij phi(f_i,f_j) - g.f + con over f in {-1,0,1}^d for every sign pattern of the k roots */
static double ph(double a,double b,double K){return a*b-(1+a*b-fabs(a+b))/(K-1);}
double best(int d,int k,double K,const double*M,const double*L,const double*con,int starts,unsigned seed,double*fo,int*so){
  double out=-1e300; double P[3][3]; for(int i=0;i<3;i++)for(int j=0;j<3;j++)P[i][j]=ph(i-1,j-1,K);
  srand(seed);
  for(int s=0;s<(1<<(k-1));s++){ double g[256]; for(int a=0;a<d;a++){double t=0;for(int i=0;i<k;i++)if(a>>i&1)t+=(i&&(s>>(i-1)&1))?-1:1; g[a]=L[a]*t;}
    for(int t=0;t<starts;t++){ int f[256]; for(int a=0;a<d;a++)f[a]=t?(rand()>>7)%3:(g[a]>0?0:2);
      /* H[a][y]= sum_b!=a 2M[a][b]P[y][f_b] */
      for(int it=0;it<40;it++){int ch=0; for(int a=0;a<d;a++){ double c[3]={0,0,0}; const double*m=M+a*d; double w[3]={0,0,0}; for(int b=0;b<d;b++)w[f[b]]+=m[b]; w[f[a]]-=m[a];
          for(int y=0;y<3;y++)c[y]=2*(w[0]*P[y][0]+w[1]*P[y][1]+w[2]*P[y][2])+m[a]*P[y][y]+g[a]*(y-1);
          int y=f[a]; for(int z=0;z<3;z++)if(c[z]<c[y]-1e-10)y=z; if(y!=f[a]){f[a]=y;ch=1;} } if(!ch)break;}
      double v=con[s]; for(int a=0;a<d;a++){v-=g[a]*(f[a]-1); const double*m=M+a*d; for(int b=0;b<d;b++)v-=m[b]*P[f[a]][f[b]];}
      if(v>out){out=v;*so=s;for(int a=0;a<d;a++)fo[a]=f[a]-1;} } }
  return out;}
