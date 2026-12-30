#include "guard.h"
#include <assert.h>
#include <stdio.h>

// Independent oracle: at 1 kHz require four consecutive matching bits
// for a 3 ms span. Count filtered ticks instead of comparing timestamps.
int main(void){
    for(unsigned word=0; word<65536; ++word){
        Guard g;
        assert(configure(&g,3,5,1));
        unsigned history=0, age=0;
        bool down=false;
        for(unsigned i=0;i<16;i++){
            unsigned b=(word>>i)&1;
            history=((history<<1)|b)&15;
            Event expected=QUIET;
            if(!down && history==15){
                down=true;
                age=0;
                expected=PRESS;
            }else if(down && history==0){
                down=false;
                expected=RELEASE;
            }else if(down && ++age==5){
                expected=HOLD;
            }
            assert(sample(&g,UINT32_MAX-7u+i,b)==expected);
            assert(g.down==down);
        }
    }
    puts("PASS 65536 binary traces across wrap");
}
