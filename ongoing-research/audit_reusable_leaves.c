#define main enumeration_main
#include "reusable_leaves.c"
#undef main
#include <assert.h>
static unsigned tr[20];
static int nt;
static int optimum(unsigned g, int start) {
    int m=0;
    for(int i=start;i<nt;i++)if((tr[i]&g)==tr[i]){
        int z=1+optimum(g^tr[i],i+1);
        if(z>m)m=z;
    }
    return m;
}
static unsigned edge(int i,int j){return 1u<<((j*(j-1))/2+i);}
int main(void) {
    for(int k=2;k<6;k++)for(int j=1;j<k;j++)for(int i=0;i<j;i++)
        tr[nt++]=edge(i,j)|edge(j,k)|edge(i,k);
    unsigned long long checks=0;
    for(unsigned h=0;h<1024;h++){
        int opt[32];for(unsigned s=0;s<32;s++)opt[s]=optimum(h|(s<<10),0);
        for(unsigned s=0;s<32;s++){
            memset(A,0,sizeof(A));
            for(int j=1;j<5;j++)for(int i=0;i<j;i++)if(h&edge(i,j)){
                A[i]|=1u<<j;A[j]|=1u<<i;
            }
            for(int i=0;i<5;i++)if(s>>i&1)A[i]|=1u<<10;
            A[10]=s;
            Mask orig[17];memcpy(orig,A,sizeof(A));len[10]=0;
            for(int target=0;target<=opt[s]+1;target++){
                budget=-1;
                int ok=search(11,target);
                assert(ok==(target<=opt[s]));
                assert(!memcmp(A,orig,sizeof(A)));
                if(!ok)continue;
                save(11,target);
                Spare *p=&bank[10][len[10]-1];
                unsigned u=0;
                for(int j=0;j<10;j++){
                    assert(!(p->row[j]&~(orig[j]&1023)));
                    for(int i=0;i<j;i++){
                        assert((p->row[i]>>j&1)==(p->row[j]>>i&1));
                        if(p->row[j]>>i&1)u|=edge(i,j);
                    }
                }
                assert(p->base>=0&&optimum(h^u,0)>=p->base);
                for(unsigned t=0;t<32;t++){
                    assert(extend(p->row,t,p->base)<=opt[t]);checks++;
                }
            }
        }
    }
    printf("PASS 32768 graphs, %llu neighborhood checks\n",checks);
}
