#include "guard.h"
#include <stdio.h>
#include <stdlib.h>
#include <inttypes.h>
#include <ctype.h>

static uint32_t number(char **p){
    char *end;
    if (!isdigit((unsigned char)**p)) goto bad;
    uintmax_t n = strtoumax(*p,&end,10);
    if (n > UINT32_MAX) goto bad;
    *p=end;
    return (uint32_t)n;
bad:
    fputs("Expected unsigned 32-bit decimal\n",stderr);
    exit(2);
}

int main(int argc, char **argv){
    Guard g;
    uint32_t params[]={5,20,3};
    if (argc!=1 && argc!=4){
        fputs("usage: replay [debounce hold max_gap] < samples.csv\n",stderr);
        return 2;
    }
    for(int i=1;i<argc;i++){
        char *p=argv[i];
        params[i-1]=number(&p);
        if (*p) return 2;
    }
    if(!configure(&g,params[0],params[1],params[2])) return 2;
    const char *names[]={"-","PRESS","RELEASE","HOLD","GAP"};
    char line[80];
    puts("ms,raw,filtered,event");
    while(fgets(line,sizeof line,stdin)){
        char *p=line;
        uint32_t t=number(&p);
        if (*p++!=',') return 2;
        uint32_t bit=number(&p);
        if(bit>1 || (*p!='\n' && *p!='\0') || (!*p && !feof(stdin))) return 2;
        Event event=sample(&g,t,bit);
        printf("%" PRIu32 ",%" PRIu32 ",%d,%s\n",t,bit,g.down,names[event]);
    }
    return ferror(stdin) ? 1 : 0;
}
