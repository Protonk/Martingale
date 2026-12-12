// Family: connected simple loopless 2-in 2-out digraphs in which exactly two vertices (z1,z2) lie in no 2-cycle.
// Every other vertex lies on a bidirected path; path ends ("slots") carry one single in-arc and one single out-arc.
// The single arcs form: a structure through z1,z2 (four strands) plus vertex-disjoint directed cycles on slots.
// A pair (D,D') with equal R_{D-S} for all named |S|<=2 has the same 2-cycles and single edges, so D' = D with a
// balanced set X of single arcs reversed.  This program enumerates every such (D,X) on n vertices with
//   X and Y (the retained single arcs) each containing at least two arc-disjoint directed cycles,
// and tests: opposite Hamiltonicity, then R_{D-S}=R_{D'-S} for all named |S|<=2 (exact table comparison).
// usage: ./fam n [mode]
//   mode 0: only pairs of opposite Hamiltonicity go on to the comparisons (default)
//   mode 1: count isomorphism classes of the family, to compare with a census
//   mode 2: every pair goes on to the comparisons, whatever its Hamiltonicity
// environment: PART="r P" structures with index = r mod P only (to split a run); PRINT=1 list same-Hamiltonicity matches;
//   DUMP=1 list every tested pair and the stage it reached; NOPRE=1 no filters, full tables for every pair (small n only)
// build: gcc -O3 -march=native -DMAXN=WORDSIZE -I<nauty> -o fam fam.c <nauty>/nauty1.a
// A FOUND line would be a pair of opposite Hamiltonicity with R_{D-S} equal for all named |S|<=2.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXN WORDSIZE
#include "nauty.h"
#include "nautinv.h"
#define MX 20
static int n, MODE=0;
static long long pathm[40][40], cycm[40][40], binom[64][64];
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
  for(int x=deg+1;x<=MX+1;x++) poly[x]=0; return deg; }   // callers pass arrays of MX+2 entries; every entry is defined on return
typedef struct { long long T0[MX+1][MX+1], T1[MX][MX+1][MX+1], T2[MX][MX][MX+1][MX+1]; } Tab;
// Coefficient tables of R_D (T0), of R_{D-u} for each named u (T1) and of R_{D-{u,w}} for each named pair (T2).
// depth<n restricts the sum to vertex sets of size <= depth: these are the coefficients of s^j with j <= depth-|S|, a necessary condition used as a filter.
static void tables(const Dg *d,Tab *t,int withPairs,int depth){ buildSeq(d); memset(t->T0,0,sizeof(t->T0)); memset(t->T1,0,sizeof(t->T1)); if(withPairs) memset(t->T2,0,sizeof(t->T2)); long long poly[MX+2];
  for(unsigned L=0;L<(1u<<n);L++){ int j=__builtin_popcount(L); if(j>depth) continue; int deg=rook(L,poly);
    for(int x=0;x<=deg;x++) t->T0[j][x]+=poly[x];
    for(unsigned a=L;a;a&=a-1){ int u=__builtin_ctz(a); for(int x=0;x<=deg;x++) t->T1[u][j-1][x]+=poly[x];
      if(withPairs) for(unsigned b=a&(a-1);b;b&=b-1){ int w=__builtin_ctz(b); for(int x=0;x<=deg;x++) t->T2[u][w][j-2][x]+=poly[x]; } } } }
static int hamiltonian(const Dg *d){ int stack[MX]; int choice[MX]; unsigned vis=1; int depth=0; stack[0]=0; choice[0]=0;
  while(depth>=0){ int v=stack[depth]; if(choice[depth]==2){ vis&=~(1u<<v); depth--; continue; } int w=d->o[v][choice[depth]++];
    if(depth==n-1){ if(w==0) return 1; continue; }
    if((vis>>w)&1) continue; vis|=1u<<w; depth++; stack[depth]=w; choice[depth]=0; }
  return 0; }
// ---------- structure of single arcs ----------
static int R2;                    // number of slots (2r)
static int nStr; static int sKind[12], sLen[12], sFirst[12];   // strands: kind 0: z1->z2, 1: z2->z1, 2: loop at z1, 3: loop at z2, 4: free cycle
static int sOut[MX], sIn[MX], sStrand[MX];                      // for slots (vertices 2..R2+1): single out/in neighbour, strand index
static int inX[12];
static long long nStruct=0, nStructX=0, nStarOK=0, nGraphs=0, nOpp=0, nRook=0, nRook1=0, nR=0, nR1=0, nFull=0, nFullAny=0, nClassesOut=0, aRook=0, aRook1=0, aR=0, aR1=0;
static int mate[MX], extraLen[MX]; static int EXTRA; static int NOPRE=0, PRINT=0; static long long hist1[MX], histS[MX], histF[MX], histD2[MX], nD2=0, aD2=0, nD4=0, aD4=0;
static Dg D, Dp; static Tab TA, TB;
static uint64_t *seenG; static uint64_t SEENSZ; static long long nSeen=0;
static inline uint64_t mix(uint64_t x){ x^=x>>30; x*=0xbf58476d1ce4e5b9ULL; x^=x>>27; x*=0x94d049bb133111ebULL; x^=x>>31; return x; }
static void countClass(void){ static DEFAULTOPTIONS_DIGRAPH(options); statsblk stats; graph g[MAXN],cg[MAXN]; int lab[MAXN],ptn[MAXN],orbits[MAXN];
  options.getcanon=TRUE; EMPTYGRAPH(g,1,n); for(int v=0;v<n;v++) for(int t=0;t<2;t++) ADDONEARC(g,v,D.o[v][t],1); densenauty(g,lab,ptn,orbits,&options,&stats,1,n,cg);
  uint64_t key[MX]; for(int i=0;i<n;i++) key[i]=(uint64_t)cg[i]; uint64_t h=0x1234567; for(int i=0;i<n;i++) h=mix(h^(key[i]+0x9e3779b97f4a7c15ULL+(h<<6)));
  uint64_t pos=h&(SEENSZ-1); while(seenG[pos*MX] && memcmp(&seenG[pos*MX],key,sizeof(uint64_t)*n)) pos=(pos+1)&(SEENSZ-1);
  if(!seenG[pos*MX]){ memcpy(&seenG[pos*MX],key,sizeof(uint64_t)*n); nSeen++; if(nSeen*2>(long long)SEENSZ){fprintf(stderr,"seen full\n");exit(1);} } }
static long long nIsoSame=0, nIsoConv=0, nIsoNeither=0; static int DUMP=0;
static int PART=0, PARTS=1;
static int minBad=1<<30, bestH, bestHp; static long long nMinBad=0; static Dg bestD, bestDp;
static void canonRows(const Dg *d,int transpose,uint64_t *key){ static DEFAULTOPTIONS_DIGRAPH(options); statsblk stats; graph g[MAXN],cg[MAXN]; int lab[MAXN],ptn[MAXN],orbits[MAXN];
  options.getcanon=TRUE; EMPTYGRAPH(g,1,n); for(int v=0;v<n;v++) for(int t=0;t<2;t++){ if(!transpose) ADDONEARC(g,v,d->o[v][t],1); else ADDONEARC(g,d->o[v][t],v,1); }
  densenauty(g,lab,ptn,orbits,&options,&stats,1,n,cg); for(int i=0;i<n;i++) key[i]=(uint64_t)cg[i]; }
static void dumpPair(const char *tag);
static int buildD(void){ // returns 0 if not simple/connected
  int nv=2+R2; int zo[2]={0,0};
  for(int s=0;s<nStr;s++){ int k=sKind[s]; if(k==4) continue; int from=(k==0||k==2)?0:1, to=(k==1||k==2)?0:1; int first=(sLen[s]>0)?sFirst[s]:to; D.o[from][zo[from]++]=first; }
  // bidirected paths
  for(int a=2;a<2+R2;a++){ int b=mate[a]; if(b<a) continue; int e=extraLen[a];
    if(e==0){ if(sOut[a]==b||sOut[b]==a) return 0; D.o[a][0]=b; D.o[b][0]=a; }
    else { int prev=a; for(int t=0;t<e;t++){ int w=nv++; if(t==0) D.o[a][0]=w; else D.o[prev][1]=w; D.o[w][0]=prev; prev=w; } D.o[prev][1]=b; D.o[b][0]=prev; } }
  for(int a=2;a<2+R2;a++) D.o[a][1]=sOut[a];
  if(nv!=n) return 0;
  if(D.o[0][0]==D.o[0][1]||D.o[1][0]==D.o[1][1]) return 0;
  finish(&D);
  // connectivity
  unsigned seenm=1, front=1; while(front){ int v=__builtin_ctz(front); front&=front-1; unsigned nb=(D.om[v]|D.im[v])&~seenm; seenm|=nb; front|=nb; }
  if(seenm!=(1u<<n)-1) return 0;
  return 1; }
static void buildDp(void){ Dp=D;
  // recompute single out-neighbours after reversing X strands
  int zcount[2]={0,0}; int zoutNew[2][2];
  for(int s=0;s<nStr;s++){ int k=sKind[s]; int from=(k==0||k==2)?0:1, to=(k==1||k==2)?0:1;
    if(k==4){ if(inX[s]) for(int t=0;t<sLen[s];t++){ int v=sFirst[s]+t; Dp.o[v][1]=sIn[v]; } continue; }
    if(!inX[s]){ zoutNew[from][zcount[from]++]=(sLen[s]>0)?sFirst[s]:to; }
    else { int last=(sLen[s]>0)?sFirst[s]+sLen[s]-1:from; zoutNew[to][zcount[to]++]=last; for(int t=0;t<sLen[s];t++){ int v=sFirst[s]+t; Dp.o[v][1]=sIn[v]; } } }
  Dp.o[0][0]=zoutNew[0][0]; Dp.o[0][1]=zoutNew[0][1]; Dp.o[1][0]=zoutNew[1][0]; Dp.o[1][1]=zoutNew[1][1];
  finish(&Dp); }
static void dumpPair(const char *tag){ printf("%s",tag); for(int v=0;v<n;v++) printf(" %d>%d,%d",v,D.o[v][0],D.o[v][1]); printf(" |"); for(int v=0;v<n;v++) printf(" %d>%d,%d",v,Dp.o[v][0],Dp.o[v][1]); printf("\n"); }
static void rookSig(const Dg *d,long long sig[MX+1][MX+2]){ buildSeq(d); rook(0,sig[0]); for(int v=0;v<n;v++) rook(1u<<v,sig[v+1]); }
static void testPair(void){
  nGraphs++;
  if(MODE==1){ countClass(); return; }
  buildDp();
  int h=hamiltonian(&D), hp=hamiltonian(&Dp); int opp=(h!=hp);
  if(DUMP){ char tag[32]; sprintf(tag,"P0 %d %d",h,hp); dumpPair(tag); }   // every (D,X) that reaches the tests, for outside checks
  if(!opp && MODE!=2) return;
  nOpp+=opp;
  int kap=0; for(int a=2;a<2+R2;a++) if(mate[a]>a && inX[sStrand[a]]!=inX[sStrand[mate[a]]]) kap++;   // bidirected paths joining an X vertex to a Y vertex
  if(!NOPRE){   // cheap necessary conditions (the s=0 part of R); NOPRE=1 skips them so that every pair gets the full comparison
    long long sa[MX+1][MX+2], sb[MX+1][MX+2]; memset(sa,0,sizeof(sa)); memset(sb,0,sizeof(sb)); rookSig(&D,sa); rookSig(&Dp,sb);
    if(memcmp(sa[0],sb[0],sizeof(sa[0]))) return; if(opp) nRook++; aRook++;
    for(int v=1;v<=n;v++) if(memcmp(sa[v],sb[v],sizeof(sa[0]))) return; if(opp) nRook1++; aRook1++; hist1[kap]++; if(DUMP) dumpPair("P1"); }
  if(!NOPRE && opp){   // near misses: on how many named pairs {u,w} do the rook polynomials of D-{u,w} and D'-{u,w} differ?
    static long long pa[MX*MX][MX+2], pb[MX*MX][MX+2]; int np=0, bad=0;
    buildSeq(&D); for(int u=0;u<n;u++) for(int w=u+1;w<n;w++) rook((1u<<u)|(1u<<w),pa[np++]);
    np=0; buildSeq(&Dp); for(int u=0;u<n;u++) for(int w=u+1;w<n;w++) rook((1u<<u)|(1u<<w),pb[np++]);
    for(int i=0;i<np;i++) if(memcmp(pa[i],pb[i],sizeof(pa[0]))) bad++;
    if(bad<minBad){ minBad=bad; nMinBad=0; bestD=D; bestDp=Dp; bestH=h; bestHp=hp; } if(bad==minBad) nMinBad++; }
  if(!NOPRE){   // low-order coefficients for all named |S|<=2 (vertex sets of size <=2, then <=4) before the full tables
    tables(&D,&TA,1,2); tables(&Dp,&TB,1,2); if(memcmp(&TA,&TB,sizeof(Tab))) return; if(opp) nD2++; aD2++; histD2[kap]++; if(DUMP) dumpPair("P2");
    tables(&D,&TA,1,4); tables(&Dp,&TB,1,4); if(memcmp(&TA,&TB,sizeof(Tab))) return; if(opp) nD4++; aD4++; }
  tables(&D,&TA,1,n); tables(&Dp,&TB,1,n);
  if(memcmp(TA.T0,TB.T0,sizeof(TA.T0))) return; if(opp) nR++; aR++;
  if(memcmp(TA.T1,TB.T1,sizeof(TA.T1))) return; if(opp) nR1++; aR1++; histS[kap]++;
  if(memcmp(TA.T2,TB.T2,sizeof(TA.T2))) return;
  nFullAny++; histF[kap]++;
  { uint64_t c0[MX], c1[MX], c2[MX]; canonRows(&D,0,c0); canonRows(&Dp,0,c1); canonRows(&D,1,c2);     // is D' isomorphic to D, or to the converse of D?
    int same=!memcmp(c0,c1,sizeof(uint64_t)*n), conv=!memcmp(c2,c1,sizeof(uint64_t)*n); if(same) nIsoSame++; if(conv) nIsoConv++; if(!same&&!conv) nIsoNeither++; }
  if(!opp){ if(PRINT){ printf("MATCH n=%d ham=%d crossing=%d | D:",n,h,kap); for(int v=0;v<n;v++) printf(" %d>%d,%d",v,D.o[v][0],D.o[v][1]); printf(" | D':"); for(int v=0;v<n;v++) printf(" %d>%d,%d",v,Dp.o[v][0],Dp.o[v][1]); printf("\n"); } return; }
  nFull++;
  printf("FOUND n=%d ham=%d ham'=%d | D:",n,h,hp); for(int v=0;v<n;v++) printf(" %d>%d,%d",v,D.o[v][0],D.o[v][1]); printf(" | D':"); for(int v=0;v<n;v++) printf(" %d>%d,%d",v,Dp.o[v][0],Dp.o[v][1]); printf("\n"); fflush(stdout); }
static void lengths(int a,int left){ while(a<2+R2 && mate[a]<a) a++;
  if(a>=2+R2){ if(left==0 && buildD()) testPair(); return; }
  for(int e=0;e<=left;e++){ extraLen[a]=e; lengths(a+1,left-e); } }
static void matchRec(void){ int a=2; while(a<2+R2 && mate[a]>=0) a++;
  if(a>=2+R2){ lengths(2,EXTRA); return; }
  for(int b=a+1;b<2+R2;b++) if(mate[b]<0){ mate[a]=b; mate[b]=a; matchRec(); mate[a]=-1; mate[b]=-1; } }
static int starOK(void){ // pair-count condition: depends only on the single arcs and X
  int nv=2+R2; int Xs[MX][MX], Ys[MX][MX]; memset(Xs,0,sizeof(Xs)); memset(Ys,0,sizeof(Ys));
  for(int s=0;s<nStr;s++){ int k=sKind[s]; int from=(k==0||k==2)?0:1, to=(k==1||k==2)?0:1; int (*M)[MX]=inX[s]?Xs:Ys;
    int prev=(k==4)?sFirst[s]+sLen[s]-1:from; for(int t=0;t<sLen[s];t++){ int v=sFirst[s]+t; M[prev][v]+=1; M[v][prev]-=1; prev=v; }
    if(k!=4){ M[prev][to]+=1; M[to][prev]-=1; } }
  for(int u=0;u<nv;u++) for(int w=u+1;w<nv;w++){ int t=0; for(int x=0;x<nv;x++) t+=Xs[u][x]*Ys[w][x]+Xs[w][x]*Ys[u][x]; if(t) return 0; }
  return 1; }
static void withStructure(void){ nStruct++; if(PARTS>1 && (nStruct%PARTS)!=PART) return;   // PART="r P": only structures with index = r mod P (to split a run)
  // slot arcs
  int pos=2; for(int s=0;s<nStr;s++){ sFirst[s]=pos; int k=sKind[s]; int from=(k==0||k==2)?0:1, to=(k==1||k==2)?0:1;
    for(int t=0;t<sLen[s];t++){ int v=pos+t; sStrand[v]=s; sIn[v]=(t>0)?v-1:((k==4)?pos+sLen[s]-1:from); sOut[v]=(t<sLen[s]-1)?v+1:((k==4)?pos:to); } pos+=sLen[s]; }
  int nz=0; for(int s=0;s<nStr;s++) if(sKind[s]!=4) nz++;   // = 4
  int nfree=nStr-nz;
  if(MODE==1){ for(int s=0;s<nStr;s++) inX[s]=0; for(int a=0;a<MX;a++) mate[a]=-1; matchRec(); return; }
  for(int zm=0;zm<16;zm++){ // subset of the four z-strands
    int bal[2]={0,0}; for(int s=0;s<4;s++) if((zm>>s)&1){ int k=sKind[s]; if(k==0){bal[0]++;bal[1]--;} else if(k==1){bal[1]++;bal[0]--;} }
    if(bal[0]||bal[1]) continue;
    for(int fm=0;fm<(1<<nfree);fm++){
      for(int s=0;s<4;s++) inX[s]=(zm>>s)&1; for(int s=0;s<nfree;s++) inX[4+s]=(fm>>s)&1;
      if(!inX[0]) continue;                                   // X <-> Y symmetry (global converse): keep strand 0 in X
      // count arc-disjoint cycles available in X and in Y
      int cx=__builtin_popcount(fm), cy=nfree-cx; int xin=0,yin=0,xl=0,yl=0; for(int s=0;s<4;s++){ if(inX[s]){ xin++; if(sKind[s]>=2) xl++; } else { yin++; if(sKind[s]>=2) yl++; } }
      cx+=xl+(xin-xl)/2; cy+=yl+(yin-yl)/2;
      if(cx<2||cy<2) continue;
      nStructX++; if(!starOK()) continue; nStarOK++;
      for(int a=0;a<MX;a++) mate[a]=-1; matchRec(); } } }
static void freeCycles(int left,int maxp){ if(left==0){ withStructure(); return; }
  for(int p=(left<maxp?left:maxp);p>=3;p--){ sKind[nStr]=4; sLen[nStr]=p; nStr++; freeCycles(left-p,p); nStr--; } }
static void zStruct(void){ // enumerate the three z-structure types with all strand lengths
  for(int type=0;type<3;type++) for(int a=0;a<=R2;a++) for(int b=0;a+b<=R2;b++) for(int c=0;a+b+c<=R2;c++) for(int d=0;a+b+c+d<=R2;d++){
    if(type==0){ if(a>b||c>d) continue; if(a==0&&b==0) continue; if(c==0&&d==0) continue; if(a==0&&c==0) continue; sKind[0]=0;sKind[1]=0;sKind[2]=1;sKind[3]=1; }
    else if(type==1){ if(a<2||b<2) continue; if(c==0&&d==0) continue; sKind[0]=0;sKind[1]=1;sKind[2]=2;sKind[3]=3; int t; t=a; a=c; c=t; t=b; b=d; d=t; // strands: 0: z1->z2 (c), 1: z2->z1 (d), loops a,b
      sLen[0]=a; sLen[1]=b; sLen[2]=c; sLen[3]=d; nStr=4; freeCycles(R2-a-b-c-d,R2); t=a; a=c; c=t; t=b; b=d; d=t; continue; }
    else { if(a<2||b<2||c<2||d<2) continue; if(a>b||c>d) continue; sKind[0]=2;sKind[1]=2;sKind[2]=3;sKind[3]=3; }
    sLen[0]=a; sLen[1]=b; sLen[2]=c; sLen[3]=d; nStr=4; freeCycles(R2-a-b-c-d,R2); } }
int main(int argc,char**argv){
  for(int a=0;a<64;a++){ binom[a][0]=1; for(int b=1;b<=a;b++) binom[a][b]=binom[a-1][b-1]+(b<=a-1?binom[a-1][b]:0); }
  for(int e=0;e<40;e++) for(int k=0;k<40;k++) pathm[e][k]=(e-k+1>=k)?binom[e-k+1][k]:0;
  for(int l=2;l<40;l+=2) for(int k=0;k<=l/2;k++) cycm[l][k]=(k==0)?1:(binom[l-k][k]*l)/(l-k);
  n=atoi(argv[1]); if(argc>2) MODE=atoi(argv[2]); if(getenv("NOPRE")) NOPRE=1; if(getenv("PRINT")) PRINT=1; if(getenv("DUMP")) DUMP=1; if(getenv("PART")) sscanf(getenv("PART"),"%d %d",&PART,&PARTS);
  if(MODE==1){ SEENSZ=1ULL<<22; seenG=calloc(SEENSZ*MX,sizeof(uint64_t)); }
  for(R2=2;R2<=n-2;R2+=2){ EXTRA=n-2-R2; long long g0=nGraphs; zStruct(); fprintf(stderr,"n=%d slots=%d interior=%d: tested %lld\n",n,R2,EXTRA,nGraphs-g0); }
  if(MODE==1){ printf("n=%d: digraphs generated (with repeats)=%lld, isomorphism classes in the family=%lld\n",n,nGraphs,nSeen); return 0; }
  printf("n=%d: single-arc structures=%lld, with admissible X=%lld, passing the pair-count condition=%lld; (D,X) built=%lld\n",n,nStruct,nStructX,nStarOK,nGraphs);
  if(NOPRE){ printf("   (filters off) opposite Hamiltonicity=%lld; of those: R equal=%lld, R and named singles=%lld, all |S|<=2 equal=%lld\n",nOpp,nR,nR1,nFull);
    if(MODE==2) printf("   (filters off) regardless of Hamiltonicity: R equal=%lld, R and named singles=%lld, all |S|<=2 equal=%lld\n",aR,aR1,nFullAny);
    return 0; }
  printf("   opposite Hamiltonicity=%lld; of those, successively: same rook polynomial=%lld, also for every named single deletion=%lld, all |S|<=2 through sets of size 2=%lld, through size 4=%lld, all |S|<=2 in full=%lld\n",nOpp,nRook,nRook1,nD2,nD4,nFull);
  if(minBad<(1<<30)){ printf("   nearest misses with opposite Hamiltonicity (rook polynomials of D and every D-v equal): %d of the %d named pairs differ, in %lld tested pairs; one of them, ham=%d ham'=%d: D:",minBad,n*(n-1)/2,nMinBad,bestH,bestHp);
    for(int v=0;v<n;v++) printf(" %d>%d,%d",v,bestD.o[v][0],bestD.o[v][1]); printf(" | D':"); for(int v=0;v<n;v++) printf(" %d>%d,%d",v,bestDp.o[v][0],bestDp.o[v][1]); printf("\n"); }
  if(MODE==2){ printf("   regardless of Hamiltonicity, successively: same rook polynomial=%lld, also for every named single deletion=%lld, all |S|<=2 through sets of size 2=%lld, through size 4=%lld, all |S|<=2 in full=%lld\n",aRook,aRook1,aD2,aD4,nFullAny);
    printf("   by number of bidirected paths joining X to Y (rook polynomials of D and all D-v equal / through sets of size 2 / all |S|<=2 in full):"); for(int k=0;k<MX;k++) if(hist1[k]||histD2[k]||histF[k]) printf("  %d: %lld/%lld/%lld",k,hist1[k],histD2[k],histF[k]); printf("\n");
    printf("   of the pairs equal for all |S|<=2: D' isomorphic to D=%lld, to the converse of D=%lld, to neither=%lld\n",nIsoSame,nIsoConv,nIsoNeither); }
  return 0; }
