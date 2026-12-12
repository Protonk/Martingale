// theta_clique_recovery.c
// Usage:
//   ./sim 0 H L     run the full algorithm for h=H on labellings 0..L-1
//                   (0-4 adversarial orders, 5+ random permutations)
//   ./sim 1 H W     edge-case check for large H (e.g. 17): a minimal YES set in which
//                   part 0 holds a single clique vertex (W=0) or a single pentagon vertex (W=1)
// Build: gcc -O3 -march=native -o sim theta_clique_recovery.c -lm
//
// Simulation of the theta-threshold oracle on the "join of h parts" family and
// a deterministic adaptive recovery algorithm. The oracle uses the closed form
// for theta on this family (sum over parts of max(clique count, pentagon sum)).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int h, k, n, TW;                 // TW = 14h twins per class
static int *hpart, *hpen, *hcls;        // hidden index -> (part, pentagon, class); part=-1 isolate, pen=-1 clique
static int *lab2hid;                    // label -> hidden index
static const double R5 = 2.2360679774997896964;
static long long nq = 0;

// ---------- oracle (incremental session; same function as from-scratch) ----------
static int *oa, *ocnt, *onfull, *ow;
static long long I1, I5;
static int tw[32], tf[32];
static void init_tab(void){
  for(int m=0;m<32;m++){
    int rot=((m<<1)|(m>>4))&31;
    if(m==31){tw[m]=0;tf[m]=1;}
    else if(m&rot){tw[m]=2;tf[m]=0;}
    else if(m){tw[m]=1;tf[m]=0;}
    else {tw[m]=0;tf[m]=0;}
  }
}
static inline void part_contrib(int i,int sgn){
  double t=ow[i]+R5*onfull[i];
  if((double)oa[i]>=t){ I1+=sgn*(long long)oa[i]; }
  else { I1+=sgn*(long long)ow[i]; I5+=sgn*(long long)onfull[i]; }
}
static inline int pmask(int base){
  int m=0; for(int c=0;c<5;c++) if(ocnt[base+c]>0) m|=1<<c; return m;
}
static inline void upd(int hid,int d){
  int i=hpart[hid]; if(i<0) return;
  part_contrib(i,-1);
  if(hpen[hid]<0){ oa[i]+=d; }
  else{
    int base=(i*20+hpen[hid])*5;
    int m0=pmask(base); ocnt[base+hcls[hid]]+=d; int m1=pmask(base);
    if(m0!=m1){ ow[i]+=tw[m1]-tw[m0]; onfull[i]+=tf[m1]-tf[m0]; }
  }
  part_contrib(i,+1);
}
static inline int ev(void){ nq++; return (double)I1+R5*(double)I5 > 42.0*h-0.875; }
static void load(const char *in){
  memset(oa,0,sizeof(int)*h); memset(ocnt,0,sizeof(int)*h*100);
  memset(onfull,0,sizeof(int)*h); memset(ow,0,sizeof(int)*h); I1=I5=0;
  for(int v=0;v<n;v++) if(in[v]) upd(lab2hid[v],+1);
}
// from-scratch evaluation for cross-checks
static int scratch(const char *in){
  int *a=calloc(h,sizeof(int)); unsigned char *mk=calloc(h*20,1);
  for(int v=0;v<n;v++) if(in[v]){ int t=lab2hid[v]; int i=hpart[t]; if(i<0) continue;
    if(hpen[t]<0) a[i]++; else mk[i*20+hpen[t]]|=1<<hcls[t]; }
  double S=0; for(int i=0;i<h;i++){ double t=0; for(int j=0;j<20;j++){int m=mk[i*20+j]; t+=tw[m]+R5*tf[m];}
    S+= (a[i]>t)?a[i]:t; }
  free(a); free(mk); return S>42.0*h-0.875;
}

// ---------- hidden structure ----------
static void build(int hh){
  h=hh; k=42*h; n=k*k; TW=14*h;
  hpart=malloc(sizeof(int)*n); hpen=malloc(sizeof(int)*n); hcls=malloc(sizeof(int)*n);
  int t=0;
  for(int i=0;i<h;i++) for(int x=0;x<42;x++){hpart[t]=i;hpen[t]=-1;hcls[t]=-1;t++;}
  for(int i=0;i<h;i++) for(int j=0;j<20;j++) for(int c=0;c<5;c++) for(int w=0;w<TW;w++){hpart[t]=i;hpen[t]=j;hcls[t]=c;t++;}
  for(;t<n;t++){hpart[t]=-1;hpen[t]=-1;hcls[t]=-1;}
  lab2hid=malloc(sizeof(int)*n);
  oa=malloc(sizeof(int)*h); ocnt=malloc(sizeof(int)*h*100); onfull=malloc(sizeof(int)*h); ow=malloc(sizeof(int)*h);
}
static uint64_t rs=88172645463325252ULL;
static uint64_t rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static int cmp_classmajor(const void *x,const void *y){
  int a=*(const int*)x,b=*(const int*)y;
  int ka=(hpart[a]<0)?1000:(hpen[a]<0?999:hcls[a]), kb=(hpart[b]<0)?1000:(hpen[b]<0?999:hcls[b]);
  if(ka!=kb) return ka-kb; return a-b;
}
static int cmp_partclass(const void *x,const void *y){
  int a=*(const int*)x,b=*(const int*)y;
  // isolates first, then clique vertices, then pentagon vertices by (part, class, pentagon, twin)
  long ka=(hpart[a]<0)?-2:(hpen[a]<0?-1:((long)hpart[a]*5+hcls[a])*20+hpen[a]);
  long kb=(hpart[b]<0)?-2:(hpen[b]<0?-1:((long)hpart[b]*5+hcls[b])*20+hpen[b]);
  if(ka!=kb) return ka<kb?-1:1; return a-b;
}
static void labelling(int mode,uint64_t seed){
  int nc=42*h, np=h*100*TW; int t=0;
  if(mode==0){ // isolates, clique, pentagons
    for(int x=nc+np;x<n;x++) lab2hid[t++]=x; for(int x=0;x<nc;x++) lab2hid[t++]=x; for(int x=nc;x<nc+np;x++) lab2hid[t++]=x;
  } else if(mode==1){ // pentagons, clique, isolates
    for(int x=nc;x<nc+np;x++) lab2hid[t++]=x; for(int x=0;x<nc;x++) lab2hid[t++]=x; for(int x=nc+np;x<n;x++) lab2hid[t++]=x;
  } else if(mode==2){ // class-major pentagons first, then clique, then isolates
    for(int x=0;x<n;x++) lab2hid[x]=x; qsort(lab2hid,n,sizeof(int),cmp_classmajor);
  } else if(mode==3){ // reverse of mode 1
    for(int x=n-1;x>=0;x--) lab2hid[t++]=x;
  } else if(mode==4){ // adversarial: concentrates damage so several rounds are needed
    for(int x=0;x<n;x++) lab2hid[x]=x; qsort(lab2hid,n,sizeof(int),cmp_partclass);
  } else { // random
    rs=seed*0x9E3779B97F4A7C15ULL+12345; for(int x=0;x<n;x++) lab2hid[x]=x;
    for(int x=n-1;x>0;x--){ int y=rnd()%(x+1); int tmp=lab2hid[x]; lab2hid[x]=lab2hid[y]; lab2hid[y]=tmp; }
  }
}

// ---------- the algorithm (uses only upd/ev as "query the set currently loaded") ----------
static char *inA,*inM; static int *Ml,*solecnt,*soleof;
// classification round on a given minimal YES set inM within inA; returns number of vertices removed from A
static int classify(int *bad){
  int m=0; for(int v=0;v<n;v++) if(inM[v]) Ml[m++]=v;
  load(inM);
  for(int v=0;v<n;v++){solecnt[v]=0;soleof[v]=-1;}
  for(int v=0;v<n;v++) if(inA[v]&&!inM[v]){
    int c=0,who=-1; int hv=lab2hid[v];
    for(int x=0;x<m;x++){ int hu=lab2hid[Ml[x]];
      upd(hu,-1); upd(hv,+1); int b=ev(); upd(hv,-1); upd(hu,+1);
      if(b){ c++; who=Ml[x]; if(c>=2) break; } }
    if(c==1){ soleof[v]=who; solecnt[who]++; }
  }
  int removed=0;
  for(int x=0;x<m;x++){ int u=Ml[x]; if(solecnt[u]==TW-1){
      // harness-side check (uses hidden info only to verify, not to decide)
      int hu=lab2hid[u]; if(hpen[hu]<0||hpart[hu]<0) (*bad)++;
      for(int v=0;v<n;v++) if(soleof[v]==u){ int hv=lab2hid[v];
        if(!(hpart[hv]==hpart[hu]&&hpen[hv]==hpen[hu]&&hcls[hv]==hcls[hu])) (*bad)++;
        inA[v]=0; removed++; }
      inA[u]=0; removed++; } }
  return removed;
}
static int run(int *rounds){
  memset(inA,1,n); *rounds=0; int bad=0;
  for(;;){
    load(inA); memcpy(inM,inA,n); int sz=0;
    for(int v=0;v<n;v++) if(inM[v]){ int t=lab2hid[v]; upd(t,-1); if(ev()) inM[v]=0; else upd(t,+1); }
    for(int v=0;v<n;v++) sz+=inM[v];
    if(sz==k) break;
    int r=classify(&bad); (*rounds)++;
    if(r==0){ printf("  STUCK\n"); return 0; }
  }
  int ok=(bad==0); for(int v=0;v<n;v++){ int t=lab2hid[v]; int isK=(hpart[t]>=0&&hpen[t]<0); if(isK!=inM[v]) ok=0; }
  return ok;
}

int main(int argc,char**argv){
  init_tab();
  int mode=atoi(argv[1]);
  if(mode==0){ // full runs
    int hh=atoi(argv[2]); build(hh);
    inA=malloc(n); inM=malloc(n); Ml=malloc(sizeof(int)*n); solecnt=malloc(sizeof(int)*n); soleof=malloc(sizeof(int)*n);
    // cross-check incremental oracle against from-scratch on random sets of several densities
    labelling(9,7); int mism=0;
    for(int rep=0;rep<200;rep++){ double p=(rep%10+0.5)/10.0; for(int v=0;v<n;v++) inA[v]=((rnd()%1000000)/1e6<p);
      if(rep%3==0) for(int v=0;v<n;v++){int t=lab2hid[v]; if(hpart[t]>=0&&hpen[t]<0) inA[v]=1;}
      load(inA); int a=ev(); int b=scratch(inA); if(a!=b) mism++; }
    printf("h=%d n=%d oracle cross-check mismatches: %d\n",h,n,mism);
    int nl=atoi(argv[3]);
    for(int L=0;L<nl;L++){ labelling(L, L); nq=0; int rounds; int ok=run(&rounds);
      printf("  labelling %d: %s, rounds=%d, queries=%lld (n^2=%lld)\n",L,ok?"recovered K":"FAILED",rounds,nq,(long long)n*n); fflush(stdout); }
  } else { // edge-case minterms at large h: lone clique vertex / lone pentagon vertex in part 0
    int hh=atoi(argv[2]); int which=atoi(argv[3]); build(hh);
    inA=malloc(n); inM=malloc(n); Ml=malloc(sizeof(int)*n); solecnt=malloc(sizeof(int)*n); soleof=malloc(sizeof(int)*n);
    labelling(9,3); int *hid2lab=malloc(sizeof(int)*n); for(int v=0;v<n;v++) hid2lab[lab2hid[v]]=v;
    memset(inA,1,n); memset(inM,0,n);
    int nc=42*h;
    #define PV(i,j,c,w) (nc+(((i)*20+(j))*5+(c))*TW+(w))
    int lone;
    if(which==0) lone=0; else lone=PV(0,3,2,5);
    inM[hid2lab[lone]]=1;
    // choose number of full pentagons C among parts 1..h-1 so that the set is a minimal YES set
    int P=(h-1)*20; int C=-1;
    for(int c=0;c<=P;c++){ double S=1+40.0*(h-1)+(R5-2)*c; if(S>42.0*h-0.875){C=c;break;} }
    int cnt=0;
    for(int i=1;i<h;i++) for(int j=0;j<20;j++){ if(cnt<C){ for(int c=0;c<5;c++) inM[hid2lab[PV(i,j,c,(i+j+c)%TW)]]=1; cnt++; }
      else { inM[hid2lab[PV(i,j,1,0)]]=1; inM[hid2lab[PV(i,j,2,1)]]=1; } }
    load(inM); int yes=ev(); int minimal=1;
    for(int v=0;v<n;v++) if(inM[v]){ upd(lab2hid[v],-1); if(ev()) minimal=0; upd(lab2hid[v],+1); }
    printf("h=%d case=%s: C=%d full pentagons, set is YES=%d minimal=%d\n",h,which?"lone pentagon vertex":"lone clique vertex",C,yes,minimal);
    int bad=0; nq=0; int r=classify(&bad);
    int ll=hid2lab[lone];
    printf("  removed=%d (expected %d = 5*C*14h), wrongly classified=%d, sole-substitutes of lone vertex=%d (flag value %d), lone vertex kept=%d, queries=%lld\n",
      r,5*C*TW,bad,solecnt[ll],TW-1,inA[ll],nq);
    int kc=0; for(int x=0;x<nc;x++) kc+=inA[hid2lab[x]]; printf("  clique vertices still in A: %d of %d\n",kc,nc);
  }
  return 0;
}
