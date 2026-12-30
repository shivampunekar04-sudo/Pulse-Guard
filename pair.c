// Two independent buttons sharing a tick. A is active-low, B active-high.
#include "guard.h"
#include <stdio.h>

int main(void){
    Guard a,b;
    if(!configure(&a,2,8,1) || !configure(&b,4,8,1)) return 1;
    for(uint32_t t=0;t<18;t++){
        bool pin_a = t<2 || t>=9;
        bool pin_b = t>=1 && t<13;
        Event x=sample(&a,t,!pin_a), y=sample(&b,t,pin_b);
        if(x!=QUIET || y!=QUIET)
            printf("%u A=%d B=%d\n",(unsigned)t,x,y);
    }
}
