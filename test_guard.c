#include "guard.h"
#include <assert.h>
#include <stdio.h>
int main(void){
    Guard g;
    assert(!configure(NULL,1,1,1));
    assert(!configure(&g,0,1,1));
    assert(!configure(&g,1,UINT32_MAX,1));
    assert(!configure(&g,1,1,0));
    assert(configure(&g,3,4,2));
    assert(sample(&g,UINT32_MAX-1,true)==QUIET);
    assert(sample(&g,0,true)==QUIET);
    assert(sample(&g,1,true)==PRESS);
    assert(sample(&g,3,true)==QUIET);
    assert(sample(&g,5,true)==HOLD);
    assert(sample(&g,7,true)==QUIET);
    assert(sample(&g,10,true)==GAP && !g.down);
    assert(sample(&g,12,true)==QUIET);
    assert(sample(&g,13,true)==PRESS);
    assert(sample(&g,14,false)==QUIET);
    assert(sample(&g,16,false)==QUIET);
    assert(sample(&g,17,false)==RELEASE);
    puts("PASS configuration, rollover, hold, gap, release priority");
}
