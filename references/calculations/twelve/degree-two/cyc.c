// For every 2-in 2-out digraph D (one representative per isomorphism class, from "enum3 gen" record files) and every
// directed cycle C of D all of whose arcs are singly oriented, let D' be D with C reversed.  Test whether
// R_{D-S} = R_{D'-S} for every named vertex set S with |S| <= 2, and compare Hamiltonicity.
// usage: ./cyc n file1 [file2 ...]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXN WORDSIZE
#include "nauty.h"
#include "nautinv.h"
#define MX 16
static int n;
static long long pathm[40][40], cycm[40][40], binom[64][64];
static int typeParts[64][MX], typeLen[64], nTypes=0;
typedef struct { unsigned char type, ham, tau[14]; uint64_t k1,k2; } Rec;
static void genTypes(int rem,int maxp,int *cur,int len){ if(rem==0){ memcpy(typeParts[nTypes],cur,sizeof(int)*len); typeLen[nTypes]=len; nTypes++; return; }
  for(int p=(rem<maxp?rem:maxp); p>=2; p--){ if(rem-p==1) continue; cur[len]=p; genTypes(rem-p,p,cur,len+1); } }
typedef struct { int o[MX][2], in[MX][2]; unsigned om[MX], im[MX]; } Dg;
static void finish(Dg *d){ int cnt[MX]={0}; for(int v=0;v<n;v++){ d->om[v]=(1u<<d->o[v][0])|(1u<<d->o[v][1]); d->im[v]=0; }
  for(int v=0;v<n;v++) for(int t=0;t<2;t++){ int w=d->o[v][t]; d->in[w][cnt[w]++]=v; d->im[w]|=1u<<v; } }
static int seq[MX][2*MX], Lc[MX], ncyc;
static void buildSeq(const Dg *d){ char seen[MX]={0}; ncyc=0;
  for(int u=0;u<n;u++) if(!seen[u]){ int cur=u, prev=-1, l=0;
    do{ seen[cur]=1; seq[ncyc][l++]=cur; int col=(prev<0)?d->o[cur][0]:(d->o[cur][0]==prev?d->o[cur][1]:d->o[cur][0]); seq[ncyc][l++]=col; int nx=(d->in[col][0]==cur)?d->in[col][1]:d->in[col][0]; prev=col; cur=nx; }while(cur!=u);
    Lc[ncyc++]=l; } }
#define MULT(f,fd) { long long np[MX+2]; for(int x=0;x<=deg+(fd);x++) np[x]=0; for(int x=0;x<=deg;x++) if(poly[x]) for(int y=0;y<=(fd);y++) np[x+y]+=poly[x]*(f)[y]; deg+=(fd); memcpy(poly,np,sizeof(long long)*(deg+1)); }
static inline int rook(unsigned S,long long *poly){ int deg=0; poly[0]=1;
  for(int c=0;c<ncyc;c++){ int l=Lc[c]; int start=-1; for(int p=0;p<l;p++) if((S>>seq[c][p])&1){ start=(p+1)%l; break; }
    if(start<0){ MULT(cycm[l],l/2); continue; }
    int run=0; for(int q=0;q<l;q++){ int p=(start+q)%l; if((S>>seq[c][p])&1){ if(run>=2){ int e=run-1; MULT(pathm[e],(e+1)/2); } run=0; } else run++; } }
  return deg; }
typedef struct { long long T0[MX+1][MX+1], T1[MX][MX+1][MX+1], T2[MX][MX][MX+1][MX+1]; } Tab;
static void tables(const Dg *d,Tab *t){ buildSeq(d); memset(t,0,sizeof(Tab)); long long poly[MX+2];
  for(unsigned L=0;L<(1u<<n);L++){ int deg=rook(L,poly); int j=__builtin_popcount(L);
    for(int x=0;x<=deg;x++) t->T0[j][x]+=poly[x];
    for(unsigned a=L;a;a&=a-1){ int u=__builtin_ctz(a); for(int x=0;x<=deg;x++) t->T1[u][j-1][x]+=poly[x];
      for(unsigned b=a&(a-1);b;b&=b-1){ int w=__builtin_ctz(b); for(int x=0;x<=deg;x++) t->T2[u][w][j-2][x]+=poly[x]; } } } }
static int hamiltonian(const Dg *d){ int stack[MX]; int choice[MX]; unsigned vis=1; int depth=0; stack[0]=0; choice[0]=0;
  while(depth>=0){ int v=stack[depth]; if(choice[depth]==2){ vis&=~(1u<<v); depth--; continue; } int w=d->o[v][choice[depth]++];
    if(depth==n-1){ if(w==0) return 1; continue; }
    if((vis>>w)&1) continue; vis|=1u<<w; depth++; stack[depth]=w; choice[depth]=0; }
  return 0; }
static void canon(const Dg *d,int transpose,graph *cg){ static DEFAULTOPTIONS_DIGRAPH(options); statsblk stats; graph g[MAXN]; int lab[MAXN],ptn[MAXN],orbits[MAXN];
  options.getcanon=TRUE; EMPTYGRAPH(g,1,n); for(int v=0;v<n;v++) for(int t=0;t<2;t++){ if(transpose) ADDONEARC(g,d->o[v][t],v,1); else ADDONEARC(g,v,d->o[v][t],1); }
  densenauty(g,lab,ptn,orbits,&options,&stats,1,n,cg); }
static long long nIso=0, nIsoConv=0, nNeither=0, flipR0=0, flipR1=0;
static Dg D, Dp; static Tab TD, TP; static int haveTD;
static long long nCycles=0, nPre=0, nFull=0, nConv=0, nFlip=0, nR0=0, nR1=0, byLen[MX+1], preLen[MX+1], nonConvLen[MX+1], shown=0, nTwin=0, nOther=0;
static long long clsIndex;
static int cyc[MX], clen; static unsigned cmask;
static void testCycle(void){ nCycles++;
  Dp=D; for(int t=0;t<clen;t++){ int a=cyc[t], b=cyc[(t+1)%clen], p=cyc[(t+clen-1)%clen]; // a->b becomes a->p
    if(Dp.o[a][0]==b) Dp.o[a][0]=p; else Dp.o[a][1]=p; }
  finish(&Dp);
  for(int u=0;u<n;u++) for(int w=u+1;w<n;w++){ int f=__builtin_popcount(D.om[u]&D.om[w])+__builtin_popcount(D.im[u]&D.im[w]); int g=__builtin_popcount(Dp.om[u]&Dp.om[w])+__builtin_popcount(Dp.im[u]&Dp.im[w]); if(f!=g && !getenv("NOPRE")) return; }
  nPre++; preLen[clen]++;
  if(!haveTD){ tables(&D,&TD); haveTD=1; }
  tables(&Dp,&TP);
  int e0=!memcmp(TD.T0,TP.T0,sizeof(TD.T0)); int e1=!memcmp(TD.T1,TP.T1,sizeof(TD.T1)); int e2=!memcmp(TD.T2,TP.T2,sizeof(TD.T2));
  nR0+=e0; nR1+=(e0&&e1);
  if(getenv("NOPRE") && e0){ int hh=hamiltonian(&D)!=hamiltonian(&Dp); flipR0+=hh; if(e1) flipR1+=hh; }
  if(!(e0&&e1&&e2)) return;
  nFull++; byLen[clen]++;
  int conv=1; for(int v=0;v<n;v++) if(Dp.om[v]!=D.im[v]) conv=0; nConv+=conv;
  int h=hamiltonian(&D), hp=hamiltonian(&Dp); if(h!=hp) nFlip++;
  { graph c0[MAXN],c1[MAXN],c2[MAXN]; canon(&Dp,0,c0); canon(&D,0,c1); canon(&D,1,c2); int i1=!memcmp(c0,c1,sizeof(graph)*n), i2=!memcmp(c0,c2,sizeof(graph)*n); if(i1) nIso++; if(i2) nIsoConv++; if(!i1&&!i2){ nNeither++; printf("NEITHER n=%d class=%lld cycle:",n,clsIndex); for(int t=0;t<clen;t++) printf(" %d",cyc[t]); printf("\n"); } }
  int twin=0;
  if(!conv){ nonConvLen[clen]++;
    if(clen==4) for(int t=0;t<2&&!twin;t++){ int a=cyc[t], b=cyc[t+2]; int ok=1; // is D' equal to D with the two opposite cycle vertices a,b exchanged?
      for(int v=0;v<n&&ok;v++){ int pv=(v==a)?b:((v==b)?a:v); unsigned m=D.om[v]; unsigned pm=m&~((1u<<a)|(1u<<b)); if((m>>a)&1) pm|=1u<<b; if((m>>b)&1) pm|=1u<<a; if(Dp.om[pv]!=pm) ok=0; }
      twin=ok; }
    if(twin) nTwin++; else nOther++; }
  if(h!=hp){ printf("CASE n=%d class=%lld ham=%d ham'=%d labelledConverse=%d twinSwap=%d cycle:",n,clsIndex,h,hp,conv,twin); for(int t=0;t<clen;t++) printf(" %d",cyc[t]); printf(" | D:"); for(int v=0;v<n;v++) printf(" %d>%d,%d",v,D.o[v][0],D.o[v][1]); printf("\n"); }
}
static void dfs(int start,int v){ for(int t=0;t<2;t++){ int w=D.o[v][t]; if((D.om[w]>>v)&1) continue; // arc v->w must be singly oriented
    if(w==start){ if(clen>=3) testCycle(); continue; }
    if(w<start || ((cmask>>w)&1)) continue; cmask|=1u<<w; cyc[clen++]=w; dfs(start,w); clen--; cmask&=~(1u<<w); } }
int main(int argc,char**argv){
  for(int a=0;a<64;a++){ binom[a][0]=1; for(int b=1;b<=a;b++) binom[a][b]=binom[a-1][b-1]+(b<=a-1?binom[a-1][b]:0); }
  for(int e=0;e<40;e++) for(int k=0;k<40;k++) pathm[e][k]=(e-k+1>=k)?binom[e-k+1][k]:0;
  for(int l=2;l<40;l+=2) for(int k=0;k<=l/2;k++) cycm[l][k]=(k==0)?1:(binom[l-k][k]*l)/(l-k);
  n=atoi(argv[1]); int cur[MX]; genTypes(n,n,cur,0); long long total=0;
  for(int f=2;f<argc;f++){ FILE *fp=fopen(argv[f],"rb"); if(!fp){fprintf(stderr,"cannot open %s\n",argv[f]);return 1;} Rec r;
    while(fread(&r,sizeof(r),1,fp)==1){ int sig[MX]; int p=0; for(int c=0;c<typeLen[r.type];c++){ int l=typeParts[r.type][c]; for(int q=0;q<l;q++) sig[p+q]=p+(q+1)%l; p+=l; }
      for(int v=0;v<n;v++){ D.o[v][0]=sig[v]; D.o[v][1]=r.tau[v]; } finish(&D); haveTD=0; clsIndex=total++;
      for(int s=0;s<n;s++){ cmask=1u<<s; cyc[0]=s; clen=1; dfs(s,s); } }
    fclose(fp); }
  printf("n=%d: digraphs=%lld, (digraph, cycle) pairs=%lld, pass pair-count prefilter=%lld, of those R equal=%lld, R and all single deletions equal=%lld, all |S|<=2 equal=%lld\n",n,total,nCycles,nPre,nR0,nR1,nFull);
  if(getenv("NOPRE")) printf("   Hamiltonicity changed among reversals preserving R alone: %lld; preserving R and every named single deletion: %lld\n",flipR0,flipR1);
  printf("   of the full matches: D' equals the converse of D as a labelled digraph=%lld, Hamiltonicity changed=%lld\n",nConv,nFlip);
  printf("   not a labelled converse: %lld, of which D' is D with two opposite vertices of the 4-cycle exchanged: %lld, neither: %lld\n",nTwin+nOther,nTwin,nOther);
  printf("   isomorphism type of D' among full matches: isomorphic to D: %lld, isomorphic to the converse of D: %lld, neither: %lld\n",nIso,nIsoConv,nNeither);
  printf("   full matches that are not labelled converses, by cycle length:"); for(int l=3;l<=n;l++) if(nonConvLen[l]) printf(" %d:%lld",l,nonConvLen[l]); printf("\n");
  printf("   cycle lengths (prefilter | full):"); for(int l=3;l<=n;l++) if(preLen[l]||byLen[l]) printf(" %d:%lld|%lld",l,preLen[l],byLen[l]); printf("\n");
  return 0; }
