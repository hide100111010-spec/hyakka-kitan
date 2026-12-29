#define NOMAIN
#include "t.c"
#include <math.h>
static double wp(int v){return 1/(1+exp(-v/540.));}
static void psf(char*o){ // sfen, flipped so the side to move is black
 int fl=stm;for(int r=0;r<9;r++){int e=0;if(r)*o++='/';for(int f=8;f>=0;f--){int s=f*9+r;if(fl)s=80-s;int p=bd[s];if(!p){e++;continue;}if(e){*o++='0'+e;e=0;}int t=T(p),pr=0;if(t>K){pr=1;t=t==H?B:t==D?R:t-8;}if(pr)*o++='+';char ch=PC[t];*o++=(C(p)^fl)?ch+32:ch;}if(e)*o++='0'+e;}
 o+=sprintf(o," b ");int any=0;static const int ord[]={R,B,G,S,N,L,P};for(int c=0;c<2;c++)for(int i=0;i<7;i++){int n=hand[c^fl][ord[i]];if(!n)continue;any=1;if(n>1)o+=sprintf(o,"%d",n);*o++=c?PC[ord[i]]+32:PC[ord[i]];}if(!any)*o++='-';*o=0;}
static int flipm(int m){if(!stm)return m;int t=80-TO(m),f=FR(m);if(f<81)f=80-f;return MK(f,t,PR(m));}

// 実際の対局から「人が間違え、はっきり良い手が1つある」局面を探す。 入力: R先 R後 手... 出力: sfen|正解|実戦の手|直前の手|手数|R|勝率3つ|浅い読みで見つかる段階
static const int NB[]={100,300,1000,3000,10000,30000,100000};
static int solve(int bm){int k=7;for(int i=6;i>=0;i--){clear();go(40,NB[i],1);if(out[3]!=bm)break;k=i;}return k;}
int main(int c,char**v){FILE*f=fopen("nn.bin","rb");if(fread(nnbuf,1,900000,f)<1000)return 1;init();int part=atoi(v[1]),sec=atoi(v[2]);time_t t0=time(0);static char l[6000];int ln=0,ng=0;
 while(time(0)-t0<sec&&fgets(l,6000,stdin)){if(ln++%2!=part)continue;ng++;static int m[400];int n=0,R[2];char*t=strtok(l," \n");R[0]=atoi(t);R[1]=atoi(strtok(0," \n"));while((t=strtok(0," \n"))&&n<400)m[n++]=atoi(t);
  static int q[400],b[400];int e=n<104?n:104;sfen("lnsgkgsnl/1r5b1/ppppppppp/9/9/9/PPPPPPPPP/1B5R1/LNSGKGSNL b - 1");clear();int i,ok=1;
  for(i=0;i<=e;i++){if(i>=12){if(!legal()){q[i]=-30000;b[i]=0;e=i;break;}go(40,1500,1);b[i]=out[3];q[i]=out[4];}if(i==n)break;if(i<n&&!push(m[i])){ok=0;break;}}
  if(!ok)e=i;
  int last=-9;
  for(i=12;i+1<=e&&i<n;i++){if(i-last<6||b[i]==m[i])continue;double a=wp(q[i]),z=1-wp(q[i+1]);if(a-z<.13||a<.35||a>.93||abs(q[i])>20000)continue;
   sfen("lnsgkgsnl/1r5b1/ppppppppp/9/9/9/PPPPPPPPP/1B5R1/LNSGKGSNL b - 1");for(int j=0;j<i;j++)push(m[j]);if(INCHK())continue;int pto=i?TO(m[i-1]):-1,pc=st[gply].cap;if(legal()<8)continue;
   clear();go(40,30000,2);if(out[0]<2)continue;int m1=out[3],s1=out[4],s2=out[3+3+out[5]+1];if(m1==m[i]||wp(s1)-wp(s2)<.10||wp(s1)<.38||(pc&&TO(m1)==pto)||s1>20000)continue;
   if(!push(m[i]))continue;go(40,30000,1);int sa=-out[4];pop();if(wp(s1)-wp(sa)<.13)continue;
   go(40,300000,2);if(out[3]!=m1)continue;s1=out[4];s2=out[3+3+out[5]+1];if(wp(s1)-wp(s2)<.11||s1>20000)continue;push(m[i]);go(40,120000,1);sa=-out[4];int rp=out[3];pop();if(wp(s1)-wp(sa)<.14)continue;
   int sv=solve(m1),cap=DROP(m1)?0:bd[TO(m1)]&15,sac=see(m1)<-100;char o[300],x[9],y[9],w[9],r[9]="-";psf(o);ms(flipm(m1),x);ms(flipm(m[i]),y);ms(flipm(rp),r);if(i)ms(flipm(m[i-1]),w);else strcpy(w,"-");
   printf("%s|%s|%s|%s|%s|%d|%d|%.3f|%.3f|%.3f|%d|%d|%d\n",o,x,y,w,r,i,R[i&1],wp(s1),wp(s2),wp(sa),sv,cap,sac);fflush(stdout);last=i;}}
 fprintf(stderr,"games %d\n",ng);}
