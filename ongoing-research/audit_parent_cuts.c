#define main enumeration_main
#include "parent_cuts.c"
#undef main
#include <assert.h>
#ifdef NDEBUG
#error Assertions must be enabled
#endif

// Count internal edges directly, using the 15 bits of a labeled graph.
static int cost(unsigned graph, unsigned side) {
    int r=0;
    for(int j=1,t=0;j<6;j++)for(int i=0;i<j;i++,t++)
        r+=((graph>>t)&1) && !(((side>>i)^(side>>j))&1);
    return r;
}
int main(void) {
    int checks=0;
    for(unsigned parent=0;parent<1024;parent++){
        made[5]=0;
        for(unsigned s=0;s<32;s++){
            unsigned graph=parent|(s<<10);
            memset(A,0,sizeof(A));
            for(int j=1,t=0;j<6;j++)for(int i=0;i<j;i++,t++)
                if((graph>>t)&1){A[i]|=1u<<j;A[j]|=1u<<i;}
            int opt=15;
            for(unsigned side=0;side<32;side++)opt=min(opt,cost(graph,side));
            for(int stop=-1;stop<=15;stop++){
                int b=fromParent(6,pc(graph),stop);
                assert(b==cost(graph,chosen[6]));
                assert(b==opt || (b>opt && b<=stop));
                checks++;
            }
        }
    }
    printf("PASS %d cut checks\n",checks);
    return 0;
}
