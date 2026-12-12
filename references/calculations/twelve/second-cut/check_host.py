# Validate the convolution formulas: compare host tables printed by gadhost (DBG mode) with a direct
# computation of per(A+sI+tJ) for the host and for every vertex-deleted host, by summing over permutations.
import sys, subprocess, itertools, math, numpy as np, os
from collections import defaultdict
w=int(sys.argv[1]); fn=sys.argv[2]; ci=sys.argv[3]; arc=sys.argv[4]
out=subprocess.run(["./gadhost",str(w),"2",fn],env=dict(os.environ,DBG=ci,ARC=arc),capture_output=True,text=True).stdout.splitlines()
H=list(map(int,out[0].split()[1:])); b,a=map(int,out[1].split()[1:])
N=w+3; x,y,z=w,w+1,w+2
A=np.zeros((N,N),dtype=np.int64)
for v in range(w):
    for u in (H[2*v],H[2*v+1]): A[v,u]=1
A[b,a]=0
for p in (x,y,z):
    for q in (x,y,z):
        if p!=q: A[p,q]=1
A[x,y]=0; A[x,a]=1; A[b,y]=1
assert (A.sum(0)==2).all() and (A.sum(1)==2).all()
def direct(M):
    m=M.shape[0]; P=np.array(list(itertools.permutations(range(m))),dtype=np.int8)
    f=(P==np.arange(m)).sum(axis=1); e=M[np.arange(m)[None,:],P].sum(axis=1)
    hist=np.zeros((m+1,m+1),dtype=np.int64); np.add.at(hist,(f,e),1)
    coef=defaultdict(int)
    for ff in range(m+1):
        for ee in range(m+1-ff):
            c=int(hist[ff,ee])
            if not c: continue
            zz=m-ff-ee
            for p in range(ff+1):
                for q in range(ee+1): coef[(p,(ff-p)+q+zz)]+=c*math.comb(ff,p)*math.comb(ee,q)
    return {k:v for k,v in coef.items() if v}
def from_table(vals,m,dim):
    coef=defaultdict(int)
    for j in range(dim):
        for i in range(dim):
            c=vals[j*dim+i]
            if c and m-j-i>=0: coef[(j,m-j-i)]+=c*math.factorial(m-j-i)
            elif c: raise SystemExit("nonzero entry outside range")
    return {k:v for k,v in coef.items() if v}
G=list(map(int,out[2].split()[1:])); ok=from_table(G,N,N+1)==direct(A)
for v in range(N):
    D=list(map(int,out[3+v].split()[1:])); B=np.delete(np.delete(A,v,0),v,1)
    ok=ok and from_table(D,N-1,N)==direct(B)
print(f"w={w} class {ci} arc {arc}: host on {N} vertices, tables match direct computation for R and all {N} deletions:",ok)
