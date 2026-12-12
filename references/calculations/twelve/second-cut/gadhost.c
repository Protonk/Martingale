// Triangle-closure check for one-entrance one-exit pieces.
// A piece is F = H - (b->a): H a 2-in 2-out digraph on w vertices, a = entrance (lost an in-arc), b = exit (lost an out-arc).
// The host is F together with K = bidirected triangle minus the arc x->y, joined by x->a and b->y (w+3 vertices).
// For flags (alpha,beta): alpha=1 means the arc x->a is used, beta=1 means b->y is used.
//   piece table  T_F[alpha+2*beta][j][i] = number of (S,P): S a j-set of loop vertices, P a set of i arcs of F with
//                distinct tails and distinct heads avoiding S; alpha=1 forbids arcs into a and a in S; beta=1 forbids arcs out of b and b in S.
//   host table   m_G[j][i] = sum over alpha,beta of T_F[alpha+2*beta] * T_K[beta+2*alpha], with i shifted by alpha+beta.
//   Deleting v in F uses the tables of F-v; deleting a vertex of K uses the tables of K-u.  (m[j][i] is the coefficient
//   of s^j t^(N-j-i) in per(A+sI+tJ) divided by (N-j-i)!.)
// Stage 1 groups pieces by rows s^0..s^2 of R_host and rows s^0..s^1 of every deck member (a function of (R, deck));
// stage 2 computes all of R_host and the full deck for pieces in groups containing both kinds of piece.
// Input: class record files written by "enum3 gen" (or enum3x gen).   usage: ./gadhost w 2 file1 [file2 ...]
// Debug: DBG=<class index> ARC=<2*tail+which> ./gadhost w 2 file   prints the host tables (see check_host.py).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MX 16
static int n, DEPTH=2;
static int sig[MX], sinv[MX], tau[MX];
static long long pathm[40][40], cycm[40][40], binom[64][64];
static int typeParts[64][MX], typeLen[64], nTypes=0;
typedef struct { unsigned char type, ham, tau[14]; uint64_t k1,k2; } Rec;
static inline uint64_t mix(uint64_t x){ x^=x>>30; x*=0xbf58476d1ce4e5b9ULL; x^=x>>27; x*=0x94d049bb133111ebULL; x^=x>>31; return x; }
static void genTypes(int rem,int maxp,int *cur,int len){ if(rem==0){ memcpy(typeParts[nTypes],cur,sizeof(int)*len); typeLen[nTypes]=len; nTypes++; return; }
  for(int p=(rem<maxp?rem:maxp); p>=2; p--){ if(rem-p==1) continue; cur[len]=p; genTypes(rem-p,p,cur,len+1); } }
static void setSigma(int t){ int p=0; for(int c=0;c<typeLen[t];c++){ int l=typeParts[t][c]; for(int q=0;q<l;q++) sig[p+q]=p+(q+1)%l; p+=l; } for(int i=0;i<n;i++) sinv[sig[i]]=i; }
static int seq[MX][2*MX], Lc[MX], ncyc, cutC, cutP;   // the removed arc is the edge between positions cutP and cutP+1 of cycle cutC
static void buildSeq(void){ char seen[MX]={0}; ncyc=0; for(int i=0;i<n;i++) if(!seen[i]){ int j=i,l=0; do{ seen[j]=1; seq[ncyc][l++]=j; seq[ncyc][l++]=tau[j]; j=sinv[tau[j]]; }while(j!=i); Lc[ncyc++]=l; } }
static void setCut(int i,int which){ // which=1: arc i->tau[i]; which=0: arc i->sig[i]
  for(int c=0;c<ncyc;c++) for(int p=0;p<Lc[c];p+=2) if(seq[c][p]==i){ cutC=c; cutP=which?p:((p-1+Lc[c])%Lc[c]); return; } }
#define MULT(f,fd) { long long np[MX+2]; for(int x=0;x<=deg+(fd);x++) np[x]=0; for(int x=0;x<=deg;x++) if(poly[x]) for(int y=0;y<=(fd);y++) np[x+y]+=poly[x]*(f)[y]; deg+=(fd); memcpy(poly,np,sizeof(long long)*(deg+1)); }
static inline int rookG(unsigned rm,unsigned cm,long long *poly){ int deg=0; poly[0]=1;
  for(int c=0;c<ncyc;c++){ int l=Lc[c]; int start=-1;
    if(c==cutC) start=(cutP+1)%l;
    else { for(int p=0;p<l;p++) if((((p&1)?cm:rm)>>seq[c][p])&1){ start=(p+1)%l; break; } if(start<0){ MULT(cycm[l],l/2); continue; } }
    int run=0; for(int q=0;q<l;q++){ int p=(start+q)%l; if((((p&1)?cm:rm)>>seq[c][p])&1){ if(run>=2){ int e=run-1; MULT(pathm[e],(e+1)/2); } run=0; } else run++; }
    if(run>=2){ int e=run-1; MULT(pathm[e],(e+1)/2); } }
  return deg; }
static int A_,B_; // ports: in-port a (column a lost an arc), out-port b
#define HX 20
static long long MK[4][4][5], DK[3][4][4][5];           // tables of the triangle piece K (exit x=0, entrance y=1, third vertex 2)
static long long Mg[4][MX+1][MX+1], Dg[MX][4][MX+1][MX+1]; // tables of the piece F (flag = alpha + 2*beta)
static long long HG[HX][HX], HD[HX][HX][HX];            // host tables: HG[j][i], HD[v][j][i]
static void pieceTables(int maxS){ memset(Mg,0,sizeof(Mg)); memset(Dg,0,sizeof(Dg)); long long poly[MX+2];
  for(int fl=0;fl<4;fl++){ int al=fl&1, be=fl>>1; unsigned ca=al?(1u<<A_):0, rb=be?(1u<<B_):0; unsigned forb=ca|rb;
    if(maxS>=n){ for(unsigned S=0;S<(1u<<n);S++){ if(S&forb) continue; int deg=rookG(S|rb,S|ca,poly); int j=__builtin_popcount(S); for(int x=0;x<=deg;x++) Mg[fl][j][x]+=poly[x];
        for(unsigned T=S;T;T&=T-1){ int v=__builtin_ctz(T); for(int x=0;x<=deg;x++) Dg[v][fl][j-1][x]+=poly[x]; } } }
    else { int deg=rookG(rb,ca,poly); for(int x=0;x<=deg;x++) Mg[fl][0][x]+=poly[x];
      for(int u=0;u<n;u++){ if((forb>>u)&1) continue; unsigned S=1u<<u; deg=rookG(S|rb,S|ca,poly); for(int x=0;x<=deg;x++){ Mg[fl][1][x]+=poly[x]; Dg[u][fl][0][x]+=poly[x]; }
        for(int v=u+1;v<n;v++){ if((forb>>v)&1) continue; unsigned S2=S|(1u<<v); deg=rookG(S2|rb,S2|ca,poly); for(int x=0;x<=deg;x++){ Mg[fl][2][x]+=poly[x]; Dg[u][fl][1][x]+=poly[x]; Dg[v][fl][1][x]+=poly[x]; } } } } } }
// host tables up to row JG for R and row JD for each deck member; piece rows available up to JF (R) and JF-1 (deck)
static void hostTables(int JF,int JG,int JD){ int N=n+3; memset(HG,0,sizeof(HG)); memset(HD,0,sizeof(HD));
  for(int al=0;al<2;al++) for(int be=0;be<2;be++){ int fF=al+2*be, fK=be+2*al, sh=al+be;
    for(int j1=0;j1<=JF&&j1<=n;j1++) for(int j2=0;j2<=3;j2++){
      if(j1+j2<=JG) for(int i1=0;i1<=n;i1++){ long long a=Mg[fF][j1][i1]; if(!a) continue; for(int i2=0;i2<=3;i2++) if(MK[fK][j2][i2]) HG[j1+j2][i1+i2+sh]+=a*MK[fK][j2][i2]; }
      if(j1+j2<=JD){ if(j1<=JF-1) for(int v=0;v<n;v++) for(int i1=0;i1<=n;i1++){ long long a=Dg[v][fF][j1][i1]; if(!a) continue; for(int i2=0;i2<=3;i2++) if(MK[fK][j2][i2]) HD[v][j1+j2][i1+i2+sh]+=a*MK[fK][j2][i2]; }
        if(j2<=2) for(int u=0;u<3;u++) for(int i1=0;i1<=n;i1++){ long long a=Mg[fF][j1][i1]; if(!a) continue; for(int i2=0;i2<=3;i2++) if(DK[u][fK][j2][i2]) HD[n+u][j1+j2][i1+i2+sh]+=a*DK[u][fK][j2][i2]; } } } }
  (void)N; }
static void hostKey(int JG,int JD,uint64_t *k1,uint64_t *k2){ int N=n+3;
  uint64_t h1=0x1234567,h2=0x9abcdef; for(int j=0;j<=JG;j++) for(int i=0;i<=N;i++){ uint64_t v=(uint64_t)HG[j][i]; h1=mix(h1^(v+0x9e3779b97f4a7c15ULL+(h1<<6))); h2=mix(h2*0x100000001b3ULL ^ mix(v+j*131+i)); }
  uint64_t d1[HX],d2[HX];
  for(int v=0;v<N;v++){ uint64_t a=0x51ed27,b=0x7f4a7c15; for(int j=0;j<=JD;j++) for(int i=0;i<=N;i++){ uint64_t x=(uint64_t)HD[v][j][i]; a=mix(a^(x+0x9e3779b97f4a7c15ULL+(a<<6))); b=mix(b*0x100000001b3ULL ^ mix(x+j*131+i)); } d1[v]=a; d2[v]=b; }
  for(int a=1;a<N;a++){ uint64_t x=d1[a],y=d2[a]; int b=a-1; while(b>=0 && (d1[b]>x || (d1[b]==x&&d2[b]>y))){ d1[b+1]=d1[b]; d2[b+1]=d2[b]; b--; } d1[b+1]=x; d2[b+1]=y; }
  for(int v=0;v<N;v++){ h1=mix(h1^(d1[v]+0x9e3779b97f4a7c15ULL+(h1<<6))); h2=mix(h2*0x100000001b3ULL ^ mix(d2[v]+v)); }
  *k1=h1; *k2=h2; }
static void cheapKey(uint64_t *k1,uint64_t *k2){ pieceTables(2); hostTables(2,2,1); hostKey(2,1,k1,k2); }      // rows s^0..s^2 of R_host, rows s^0..s^1 of every deck member
static void fullKey(uint64_t *k1,uint64_t *k2){ pieceTables(n); hostTables(n,n+3,n+2); hostKey(n+3,n+2,k1,k2); } // all of R_host and of every R_{host-v}
static void initK(void){ int save=n; n=3; sig[0]=1;sig[1]=2;sig[2]=0; tau[0]=2;tau[1]=0;tau[2]=1; for(int i=0;i<3;i++) sinv[sig[i]]=i; buildSeq(); setCut(0,0); B_=0; A_=1; pieceTables(3);
  for(int fl=0;fl<4;fl++) for(int j=0;j<4;j++) for(int i=0;i<5;i++){ MK[fl][j][i]=Mg[fl][j][i]; for(int u=0;u<3;u++) DK[u][fl][j][i]=Dg[u][fl][j][i]; } n=save; }
typedef struct { uint64_t k1,k2; unsigned char flags; int cH,cN; int repH,repN; } Ent;   // rep = gadget index
typedef struct { int cls; unsigned char arc, ham; uint64_t k1,k2; } Gad;
static void put(Ent *t,uint64_t SZ,long long *cnt,uint64_t h1,uint64_t h2,int ham,int idx){ if(h1==0&&h2==0) h1=1; uint64_t pos=h1&(SZ-1);
  while(t[pos].flags && !(t[pos].k1==h1&&t[pos].k2==h2)) pos=(pos+1)&(SZ-1);
  Ent *e=&t[pos]; if(!e->flags){ e->k1=h1;e->k2=h2; (*cnt)++; }
  if(ham){ if(!(e->flags&1)){ e->flags|=1; e->repH=idx; } e->cH++; } else { if(!(e->flags&2)){ e->flags|=2; e->repN=idx; } e->cN++; } }
static Rec *all; static long long total=0;
static void loadClass(int ci){ setSigma(all[ci].type); for(int v=0;v<n;v++) tau[v]=all[ci].tau[v]; buildSeq(); }
static void arcHam(unsigned char hamArc[MX][2]){ int cid[MX]; for(int i=0;i<n;i++) cid[i]=-1; int c=0; for(int i=0;i<n;i++) if(cid[i]<0){ int j=i; while(cid[j]<0){cid[j]=c; j=sinv[tau[j]];} c++; }
  memset(hamArc,0,2*MX); for(unsigned m=0;m<(1u<<c);m++){ int rho[MX]; for(int i=0;i<n;i++) rho[i]=((m>>cid[i])&1)?tau[i]:sig[i]; int j=0,l=0; do{ j=rho[j]; l++; }while(j!=0); if(l==n) for(int i=0;i<n;i++) hamArc[i][(m>>cid[i])&1]=1; } }
static void printGad(Gad *g){ loadClass(g->cls); int i=g->arc>>1, wh=g->arc&1; printf("      H: "); for(int v=0;v<n;v++) printf("%d->%d,%d ",v,sig[v],tau[v]); printf(" | removed arc %d->%d  (on a Hamilton cycle of H: %d)\n",i,wh?tau[i]:sig[i],g->ham); }
int main(int argc,char**argv){
  for(int a=0;a<64;a++){ binom[a][0]=1; for(int b=1;b<=a;b++) binom[a][b]=binom[a-1][b-1]+(b<=a-1?binom[a-1][b]:0); }
  for(int e=0;e<40;e++) for(int k=0;k<40;k++) pathm[e][k]=(e-k+1>=k)?binom[e-k+1][k]:0;
  for(int l=2;l<40;l+=2) for(int k=0;k<=l/2;k++) cycm[l][k]=(k==0)?1:(binom[l-k][k]*l)/(l-k);
  n=atoi(argv[1]); DEPTH=atoi(argv[2]); int cur[MX]; genTypes(n,n,cur,0); initK();
  if(getenv("DBG")){ long long cap0=0; FILE *fp=fopen(argv[3],"rb"); Rec r; while(fread(&r,sizeof(r),1,fp)==1){ if(total==cap0){ cap0=cap0?cap0*2:1<<20; all=realloc(all,cap0*sizeof(Rec)); } all[total++]=r; } fclose(fp);
    int ci=atoi(getenv("DBG")), arc=atoi(getenv("ARC")); loadClass(ci); int i=arc>>1, wh=arc&1; setCut(i,wh); B_=i; A_=wh?tau[i]:sig[i]; pieceTables(n); hostTables(n,n+3,n+2);
    printf("H"); for(int v=0;v<n;v++) printf(" %d %d",sig[v],tau[v]); printf("\nARC %d %d\n",B_,A_);
    printf("G"); for(int j=0;j<=n+3;j++) for(int x=0;x<=n+3;x++) printf(" %lld",HG[j][x]); printf("\n"); for(int v=0;v<n+3;v++){ printf("D"); for(int j=0;j<=n+2;j++) for(int x=0;x<=n+2;x++) printf(" %lld",HD[v][j][x]); printf("\n"); } return 0; }
  long long cap=0; for(int f=3;f<argc;f++){ FILE *fp=fopen(argv[f],"rb"); if(!fp){fprintf(stderr,"cannot open %s\n",argv[f]);return 1;} Rec r; while(fread(&r,sizeof(r),1,fp)==1){ if(total==cap){ cap=cap?cap*2:1<<20; all=realloc(all,cap*sizeof(Rec)); } all[total++]=r; } fclose(fp); }
  long long ng=total*2*n; Gad *gs=malloc(ng*sizeof(Gad)); uint64_t SZ=1; while(SZ<(uint64_t)ng*2) SZ<<=1; Ent *t1=calloc(SZ,sizeof(Ent)); long long k1c=0; long long gi=0;
  for(long long ci=0;ci<total;ci++){ loadClass(ci); unsigned char hamArc[MX][2]; arcHam(hamArc);
    for(int i=0;i<n;i++) for(int wh=0;wh<2;wh++){ setCut(i,wh); B_=i; A_=wh?tau[i]:sig[i]; Gad *g=&gs[gi]; g->cls=ci; g->arc=i*2+wh; g->ham=hamArc[i][wh]; cheapKey(&g->k1,&g->k2); put(t1,SZ,&k1c,g->k1,g->k2,g->ham,gi); gi++; } }
  long long need=0,mixed1=0; for(uint64_t p=0;p<SZ;p++) if(t1[p].flags==3){ mixed1++; need+=t1[p].cH+t1[p].cN; }
  printf("w=%d: digraphs=%lld pieces=%lld; low-order host keys=%lld, of which mixed=%lld covering %lld pieces\n",n,total,ng,k1c,mixed1,need); fflush(stdout);
  uint64_t SZ2=1; while(SZ2<(uint64_t)need*3+16) SZ2<<=1; Ent *t2=calloc(SZ2,sizeof(Ent)); long long k2c=0;
  for(long long x=0;x<ng;x++){ Gad *g=&gs[x]; uint64_t h1=g->k1,h2=g->k2; if(h1==0&&h2==0) h1=1; uint64_t pos=h1&(SZ-1); while(!(t1[pos].k1==h1&&t1[pos].k2==h2)) pos=(pos+1)&(SZ-1); if(t1[pos].flags!=3) continue;
    loadClass(g->cls); int i=g->arc>>1, wh=g->arc&1; setCut(i,wh); B_=i; A_=wh?tau[i]:sig[i]; uint64_t f1,f2; fullKey(&f1,&f2); put(t2,SZ2,&k2c,f1,f2,g->ham,x); }
  long long mixed2=0; for(uint64_t p=0;p<SZ2;p++) if(t2[p].flags==3) mixed2++;
  printf("full (R, deck) of the triangle closure: values among those pieces=%lld, values shared by a piece with a Hamiltonian port path and one without=%lld\n",k2c,mixed2);
  int shown=0; for(uint64_t p=0;p<SZ2&&shown<6;p++) if(t2[p].flags==3){ shown++; printf("  MIXED group (%d with path, %d without)\n",t2[p].cH,t2[p].cN); printGad(&gs[t2[p].repH]); printGad(&gs[t2[p].repN]); }
  return 0; }
