// Two-stage search for digraphs with equal R and equal deck {R_{G-v}} but opposite Hamiltonicity.
// gen:    ./enum3 gen n P r out.bin [nodigon]   enumerate isomorphism classes whose minimal cover type has index = r mod P
// stage2: ./enum3 st2 n depth file1 [file2 ...]  group by a cheap part of R, then compute full R and deck where needed
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXN WORDSIZE
#include "nauty.h"
#include "nautinv.h"
#define MX 16
static int n, NODIGON=0, DEPTH=2;
static int sig[MX], sinv[MX], tau[MX], used[MX];
static long long pathm[40][40], cycm[40][40], binom[64][64];
static int curType; static int typeParts[64][MX], typeLen[64], nTypes=0; static unsigned long long typeKey[64];
static long long nCand=0, nAcc=0, nClasses=0, nSelfConv=0, nHam=0;
typedef struct { unsigned char type, ham, tau[14]; uint64_t k1,k2; } Rec;
static FILE *fout;
static inline uint64_t mix(uint64_t x){ x^=x>>30; x*=0xbf58476d1ce4e5b9ULL; x^=x>>27; x*=0x94d049bb133111ebULL; x^=x>>31; return x; }
static unsigned long long keyOfParts(int *p,int len){ unsigned long long k=len; for(int i=0;i<MX-1;i++){ int v=(i<len)?(15-p[i]):15; k=k*16+(unsigned)v; } return k; }
static void genTypes(int rem,int maxp,int *cur,int len){ if(rem==0){ memcpy(typeParts[nTypes],cur,sizeof(int)*len); typeLen[nTypes]=len; typeKey[nTypes]=keyOfParts(cur,len); nTypes++; return; }
  for(int p=(rem<maxp?rem:maxp); p>=2; p--){ if(rem-p==1) continue; cur[len]=p; genTypes(rem-p,p,cur,len+1); } }
static void setSigma(int t){ int p=0; for(int c=0;c<typeLen[t];c++){ int l=typeParts[t][c]; for(int q=0;q<l;q++) sig[p+q]=p+(q+1)%l; p+=l; } for(int i=0;i<n;i++) sinv[sig[i]]=i; }

static long long M[MX+1][MX+1], D[MX][MX+1][MX+1];
static int seq[MX][2*MX], Lc[MX], ncyc;
static void buildSeq(void){ char seen[MX]={0}; ncyc=0; for(int i=0;i<n;i++) if(!seen[i]){ int j=i,l=0; do{ seen[j]=1; seq[ncyc][l++]=j; seq[ncyc][l++]=tau[j]; j=sinv[tau[j]]; }while(j!=i); Lc[ncyc++]=l; } }
static inline int rookPoly(unsigned S,long long *poly){ int deg=0; poly[0]=1;
  for(int c=0;c<ncyc;c++){ int l=Lc[c]; int first=-1; for(int p=0;p<l;p++) if((S>>seq[c][p])&1){first=p;break;}
    const long long *f; int fd; long long np[MX+2];
    if(first<0){ f=cycm[l]; fd=l/2; for(int a=0;a<=deg+fd;a++) np[a]=0; for(int a=0;a<=deg;a++) if(poly[a]) for(int b=0;b<=fd;b++) np[a+b]+=poly[a]*f[b]; deg+=fd; memcpy(poly,np,sizeof(long long)*(deg+1)); }
    else { int run=0; for(int q=1;q<=l;q++){ int p=(first+q)%l; if((S>>seq[c][p])&1){ if(run>=2){ int e=run-1; f=pathm[e]; fd=(e+1)/2; for(int a=0;a<=deg+fd;a++) np[a]=0; for(int a=0;a<=deg;a++) if(poly[a]) for(int b=0;b<=fd;b++) np[a+b]+=poly[a]*f[b]; deg+=fd; memcpy(poly,np,sizeof(long long)*(deg+1)); } run=0; } else run++; } } }
  return deg; }
static void lowKey(uint64_t *k1,uint64_t *k2){ // hash of m[j][.] for j<=DEPTH
  buildSeq(); long long L[4][MX+2]; memset(L,0,sizeof(L)); long long poly[MX+2]; int deg;
  deg=rookPoly(0,poly); for(int a=0;a<=deg;a++) L[0][a]+=poly[a];
  for(int u=0;u<n;u++){ deg=rookPoly(1u<<u,poly); for(int a=0;a<=deg;a++) L[1][a]+=poly[a];
    if(DEPTH>=2) for(int v=u+1;v<n;v++){ deg=rookPoly((1u<<u)|(1u<<v),poly); for(int a=0;a<=deg;a++) L[2][a]+=poly[a];
      if(DEPTH>=3) for(int w=v+1;w<n;w++){ deg=rookPoly((1u<<u)|(1u<<v)|(1u<<w),poly); for(int a=0;a<=deg;a++) L[3][a]+=poly[a]; } } }
  uint64_t h1=0x1234567,h2=0x9abcdef; for(int j=0;j<=DEPTH;j++) for(int i=0;i<=n;i++){ uint64_t v=(uint64_t)L[j][i]; h1=mix(h1^(v+0x9e3779b97f4a7c15ULL+(h1<<6))); h2=mix(h2*0x100000001b3ULL ^ mix(v+j*131+i)); }
  *k1=h1; *k2=h2; }
static void fullInv(uint64_t *r1,uint64_t *r2,uint64_t *g1o,uint64_t *g2o){
  buildSeq(); memset(M,0,sizeof(M)); memset(D,0,sizeof(D)); long long poly[MX+2];
  for(unsigned S=0;S<(1u<<n);S++){ int deg=rookPoly(S,poly); int j=__builtin_popcount(S); for(int a=0;a<=deg;a++) M[j][a]+=poly[a];
    for(unsigned T=S;T;T&=T-1){ int v=__builtin_ctz(T); for(int a=0;a<=deg;a++) D[v][j-1][a]+=poly[a]; } }
  uint64_t h1=0x1234567,h2=0x9abcdef; for(int j=0;j<=n;j++) for(int i=0;i+j<=n;i++){ uint64_t v=(uint64_t)M[j][i]; h1=mix(h1^(v+0x9e3779b97f4a7c15ULL+(h1<<6))); h2=mix(h2*0x100000001b3ULL ^ mix(v+j*131+i)); }
  uint64_t d1[MX],d2[MX];
  for(int v=0;v<n;v++){ uint64_t a=0x51ed27,b=0x7f4a7c15; for(int j=0;j<n;j++) for(int i=0;i+j<n;i++){ uint64_t x=(uint64_t)D[v][j][i]; a=mix(a^(x+0x9e3779b97f4a7c15ULL+(a<<6))); b=mix(b*0x100000001b3ULL ^ mix(x+j*131+i)); } d1[v]=a; d2[v]=b; }
  for(int a=1;a<n;a++){ uint64_t x=d1[a],y=d2[a]; int b=a-1; while(b>=0 && (d1[b]>x || (d1[b]==x&&d2[b]>y))){ d1[b+1]=d1[b]; d2[b+1]=d2[b]; b--; } d1[b+1]=x; d2[b+1]=y; }
  uint64_t g1=h1,g2=h2; for(int v=0;v<n;v++){ g1=mix(g1^(d1[v]+0x9e3779b97f4a7c15ULL+(g1<<6))); g2=mix(g2*0x100000001b3ULL ^ mix(d2[v]+v)); }
  *r1=h1;*r2=h2;*g1o=g1;*g2o=g2; }

static uint64_t *seen, *seenG; static uint64_t SEENSZ; static uint64_t lastCanon[MX];
static void canonHash(int transpose,uint64_t *a,uint64_t *b){ static DEFAULTOPTIONS_DIGRAPH(options); statsblk stats; graph g[MAXN], cg[MAXN]; int lab[MAXN],ptn[MAXN],orbits[MAXN];
  options.getcanon=TRUE; EMPTYGRAPH(g,1,n); for(int i=0;i<n;i++){ if(!transpose){ ADDONEARC(g,i,sig[i],1); ADDONEARC(g,i,tau[i],1);} else { ADDONEARC(g,sig[i],i,1); ADDONEARC(g,tau[i],i,1);} }
  densenauty(g,lab,ptn,orbits,&options,&stats,1,n,cg);
  if(!transpose) for(int i=0;i<n;i++) lastCanon[i]=(uint64_t)cg[i];
  uint64_t x=0xabcdef12345ULL,y=0x13579bdf2468ULL; for(int i=0;i<n;i++){ x=mix(x^((uint64_t)cg[i]+0x9e3779b97f4a7c15ULL+(x<<6))); y=mix(y*0x100000001b3ULL^mix((uint64_t)cg[i]+i)); } if(x==0) x=1; *a=x; *b=y; }
static void candidate(void){
  nCand++;
  if(NODIGON){ for(int i=0;i<n;i++) if(sig[sig[i]]==i||tau[tau[i]]==i||sig[tau[i]]==i||tau[sig[i]]==i) return; }
  int ham=(typeLen[curType]==1);
  if(ham){ for(int r=1;r<n;r++){ int cmp=0; for(int i=0;i<n&&!cmp;i++){ int v=tau[(i+r)%n]-r; if(v<0) v+=n; if(v<tau[i]) cmp=-1; else if(v>tau[i]) cmp=1; } if(cmp<0) return; } }
  else { int cid[MX]; for(int i=0;i<n;i++) cid[i]=-1; int c=0; for(int i=0;i<n;i++) if(cid[i]<0){ int j=i; while(cid[j]<0){cid[j]=c; j=sinv[tau[j]];} c++; }
    int tl=typeLen[curType];
    for(unsigned m=1;m<(1u<<c);m++){ int rho[MX]; for(int i=0;i<n;i++) rho[i]=((m>>cid[i])&1)?tau[i]:sig[i];
      unsigned seenb=0; int parts[MX],len=0; for(int i=0;i<n;i++) if(!((seenb>>i)&1)){ int l=0,j=i; while(!((seenb>>j)&1)){seenb|=1u<<j;j=rho[j];l++;} parts[len++]=l; if(len>tl) break; }
      if(len>tl) continue; if(len<tl) return;
      for(int a=1;a<len;a++){ int x=parts[a],b=a-1; while(b>=0&&parts[b]<x){parts[b+1]=parts[b];b--;} parts[b+1]=x; }
      if(keyOfParts(parts,len)<typeKey[curType]) return; } }
  int par[MX]; for(int i=0;i<n;i++) par[i]=i;
  #define FIND(x) ({int _x=(x); while(par[_x]!=_x) _x=par[_x]; _x;})
  int comps=n; for(int i=0;i<n;i++){ int a=FIND(i),b=FIND(sig[i]); if(a!=b){par[a]=b;comps--;} a=FIND(i); b=FIND(tau[i]); if(a!=b){par[a]=b;comps--;} }
  if(comps!=1) return;
  nAcc++;
  uint64_t a,b; canonHash(0,&a,&b); uint64_t pos=a&(SEENSZ-1); while(seenG[pos*MX] && memcmp(&seenG[pos*MX],lastCanon,sizeof(uint64_t)*n)) pos=(pos+1)&(SEENSZ-1);
  if(seenG[pos*MX]) return; memcpy(&seenG[pos*MX],lastCanon,sizeof(uint64_t)*n); nClasses++; if(nClasses*2>(long long)SEENSZ){fprintf(stderr,"seen full\n");exit(1);}
  { uint64_t keep[MX]; memcpy(keep,lastCanon,sizeof(keep)); static DEFAULTOPTIONS_DIGRAPH(o2); statsblk st; graph g[MAXN], cg[MAXN]; int lab[MAXN],ptn[MAXN],orbits[MAXN]; o2.getcanon=TRUE; EMPTYGRAPH(g,1,n); for(int i=0;i<n;i++){ ADDONEARC(g,sig[i],i,1); ADDONEARC(g,tau[i],i,1); } densenauty(g,lab,ptn,orbits,&o2,&st,1,n,cg); int same=1; for(int i=0;i<n;i++) if((uint64_t)cg[i]!=keep[i]) same=0; nSelfConv+=same; }
  nHam+=ham; Rec r; memset(&r,0,sizeof(r)); r.type=curType; r.ham=ham; for(int i=0;i<n;i++) r.tau[i]=tau[i]; lowKey(&r.k1,&r.k2); fwrite(&r,sizeof(r),1,fout);
}
static void rec(int i){ if(i==n){ candidate(); return; }
  for(int v=0;v<n;v++){ if(used[v]||v==i||v==sig[i]) continue; used[v]=1; tau[i]=v; rec(i+1); used[v]=0; } }
typedef struct { uint64_t k1,k2; unsigned char flags; unsigned char tH,tN; unsigned char repH[14],repN[14]; int cntH,cntN; } Ent;
static void put(Ent *t,uint64_t SZ,long long *cnt,uint64_t h1,uint64_t h2,int ham,Rec *r){ if(h1==0&&h2==0) h1=1; uint64_t pos=h1&(SZ-1);
  while(t[pos].flags && !(t[pos].k1==h1&&t[pos].k2==h2)) pos=(pos+1)&(SZ-1);
  Ent *e=&t[pos]; if(!e->flags){ e->k1=h1;e->k2=h2; (*cnt)++; if((*cnt)*2>(long long)SZ){fprintf(stderr,"table full\n");exit(1);} }
  if(ham){ if(!(e->flags&1)){ e->flags|=1; if(r){e->tH=r->type; memcpy(e->repH,r->tau,14);} } e->cntH++; } else { if(!(e->flags&2)){ e->flags|=2; if(r){e->tN=r->type; memcpy(e->repN,r->tau,14);} } e->cntN++; } }
int main(int argc,char**argv){
  for(int a=0;a<64;a++){ binom[a][0]=1; for(int b=1;b<=a;b++) binom[a][b]=binom[a-1][b-1]+(b<=a-1?binom[a-1][b]:0); }
  for(int e=0;e<40;e++) for(int k=0;k<40;k++) pathm[e][k]=(e-k+1>=k)?binom[e-k+1][k]:0;
  for(int l=2;l<40;l+=2) for(int k=0;k<=l/2;k++) cycm[l][k]=(k==0)?1:(binom[l-k][k]*l)/(l-k);
  n=atoi(argv[2]); int cur[MX]; genTypes(n,n,cur,0);
  if(!strcmp(argv[1],"gen")){ int P=atoi(argv[3]), r=atoi(argv[4]); fout=fopen(argv[5],"wb"); if(argc>6) NODIGON=atoi(argv[6]); if(argc>7) DEPTH=atoi(argv[7]);
    SEENSZ=1ULL<<(n<=10?20:(n<=11?22:24)); seenG=calloc(SEENSZ*MX,sizeof(uint64_t)); seen=seenG; if(!seen){fprintf(stderr,"alloc\n");return 1;}
    for(curType=0;curType<nTypes;curType++){ if(curType%P!=r) continue; setSigma(curType); memset(used,0,sizeof(used)); rec(0); fprintf(stderr,"type %d done: classes so far %lld\n",curType,nClasses); }
    fclose(fout); printf("gen n=%d part %d/%d nodigon=%d: candidates=%lld accepted=%lld classes=%lld (Hamiltonian %lld) selfconverse=%lld\n",n,r,P,NODIGON,nCand,nAcc,nClasses,nHam,nSelfConv); return 0; }
  // stage 2
  DEPTH=atoi(argv[3]); long long total=0; Rec *all=NULL; long long cap=0;
  for(int f=4;f<argc;f++){ FILE *fp=fopen(argv[f],"rb"); if(!fp){fprintf(stderr,"cannot open %s\n",argv[f]);return 1;} Rec r; while(fread(&r,sizeof(r),1,fp)==1){ if(total==cap){ cap=cap?cap*2:1<<20; all=realloc(all,cap*sizeof(Rec)); } all[total++]=r; } fclose(fp); }
  uint64_t SZ=1; while(SZ<(uint64_t)total*2) SZ<<=1; Ent *lowT=calloc(SZ,sizeof(Ent)); long long lowKeys=0;
  for(long long i=0;i<total;i++) put(lowT,SZ,&lowKeys,all[i].k1,all[i].k2,all[i].ham,NULL);
  long long need=0,lowMixed=0; for(uint64_t p=0;p<SZ;p++) if(lowT[p].flags==3){ lowMixed++; need+=lowT[p].cntH+lowT[p].cntN; }
  printf("stage2 n=%d: classes=%lld, cheap-key values=%lld, mixed cheap keys=%lld covering %lld classes\n",n,total,lowKeys,lowMixed,need); fflush(stdout);
  uint64_t SZ2=1; while(SZ2<(uint64_t)need*3+16) SZ2<<=1; Ent *tR=calloc(SZ2,sizeof(Ent)), *tRD=calloc(SZ2,sizeof(Ent)); long long kR=0,kRD=0;
  for(long long i=0;i<total;i++){ uint64_t h1=all[i].k1,h2=all[i].k2; if(h1==0&&h2==0) h1=1; uint64_t pos=h1&(SZ-1); while(!(lowT[pos].k1==h1&&lowT[pos].k2==h2)) pos=(pos+1)&(SZ-1);
    if(lowT[pos].flags!=3) continue; curType=all[i].type; setSigma(curType); for(int v=0;v<n;v++) tau[v]=all[i].tau[v];
    uint64_t r1,r2,g1,g2; fullInv(&r1,&r2,&g1,&g2); put(tR,SZ2,&kR,r1,r2,all[i].ham,&all[i]); put(tRD,SZ2,&kRD,g1,g2,all[i].ham,&all[i]); }
  for(int pass=0;pass<2;pass++){ Ent *t=pass?tRD:tR; long long mixed=0; for(uint64_t p=0;p<SZ2;p++) if(t[p].flags==3) mixed++;
    printf("%s: classes with both Hamiltonian and non-Hamiltonian members = %lld\n",pass?"R plus deck":"R alone",mixed);
    int shown=0; for(uint64_t p=0;p<SZ2 && shown<(pass?30:2);p++) if(t[p].flags==3){ shown++; Ent*e=&t[p];
      printf("  MIXED (%d Ham, %d non-Ham)\n    Ham: sigmaType=",e->cntH,e->cntN); for(int c=0;c<typeLen[e->tH];c++) printf("%d ",typeParts[e->tH][c]); printf(" tau="); for(int i=0;i<n;i++) printf("%d ",e->repH[i]);
      printf("\n    Non: sigmaType="); for(int c=0;c<typeLen[e->tN];c++) printf("%d ",typeParts[e->tN][c]); printf(" tau="); for(int i=0;i<n;i++) printf("%d ",e->repN[i]); printf("\n"); } }
  return 0; }
