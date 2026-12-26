// Stream the pinned gzipped Matrix Market input via stdin after decompression.
// Only selected nuclei get a count parser or a record in the local scratch file.
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <inttypes.h>
#include <limits.h>

enum { GENES=32031, COLS=1241018, KEPT=253055, NNZ=523335834 };
static uint32_t map[COLS], expected[COLS];
static uint64_t totals[KEPT];

static unsigned number(char **cursor) {
    char *p=*cursor;
    while (*p==' ' || *p=='\t') p++;
    if (*p<'0' || *p>'9') exit(20);
    unsigned val=0;
    while (*p>='0' && *p<='9') {
        unsigned digit=(unsigned)(*p++-'0');
        if (val>(UINT_MAX-digit)/10) exit(21);
        val=10*val+digit;
    }
    *cursor=p;
    return val;
}

int main(int argc,char **argv) {
    if (argc!=2) return 2;
    FILE *f=fopen(argv[1],"rb");
    if (!f || fread(map,4,COLS,f)!=COLS || fread(expected,4,COLS,f)!=COLS) return 3;
    fclose(f);
    char line[256];
    do {if (!fgets(line,sizeof line,stdin)) return 4;} while (line[0]=='%');
    int g,c,n;
    if (sscanf(line,"%d%d%d",&g,&c,&n)!=3 || g!=GENES || c!=COLS || n!=NNZ) return 5;
    uint64_t seen=0, kept=0, umis=0;
    while (fgets(line,sizeof line,stdin)) {
        char *p=line;
        unsigned gene=number(&p), col=number(&p);
        if (gene<1 || gene>GENES || col<1 || col>COLS) return 6;
        ++seen;
        unsigned k=map[col-1];
        if (!k) continue;
        if (k>KEPT) return 7;
        unsigned u=number(&p);
        if (!u) return 8;
        uint32_t rec[]={k-1,gene-1,u};
        if (fwrite(rec,4,3,stdout)!=3) return 9;
        totals[k-1]+=u;
        umis+=u;
        ++kept;
    }
    if (seen!=NNZ || ferror(stdin) || fflush(stdout)!=0) return 10;
    for (int j=0;j<COLS;++j)
        if (map[j] && totals[map[j]-1]!=expected[j]) return 11;
    fprintf(stderr,"Entries %" PRIu64 ", kept %" PRIu64 ", selected UMIs %" PRIu64 "\n",
            seen,kept,umis);
    return umis==300318295 ? 0 : 12;
}
