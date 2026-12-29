#define NOMAIN
#include "t.c"
#include <math.h>
// 入力: sfen|手 手 ... 出力: 最善手 評価 | 手ごとの評価(手番側から)
int main(){FILE*f=fopen("keep/nn.bin","rb");if(fread(nnbuf,1,900000,f)<1000)return 1;init();static char l[2000];while(fgets(l,2000,stdin)){char*p=strchr(l,'|');*p++=0;sfen(l);clear();go(40,150000,1);printf("%d %d",out[3],out[4]);int bm=out[3],bs=out[4];for(char*t=strtok(p," \n");t;t=strtok(0," \n")){int m=atoi(t);if(m==bm){printf("|%d %d",m,bs);continue;}if(!push(m)){printf("|%d x",m);continue;}go(40,60000,1);printf("|%d %d",m,-out[4]);pop();}puts("");fflush(stdout);}}
