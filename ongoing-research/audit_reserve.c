// Expose the table built by the actual search, without processing any roots.
#include "reserve13.c"
EXPORT unsigned char *forecasts(void){
    static Count stats[35];
    verify(0,0,10,13,stats);
    return (unsigned char *)&need;
}
