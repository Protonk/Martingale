# Direct check of one cycle reversal: compare per(A+sI+tJ) for D-S and D'-S, every S with |S|<=2, by sums over permutations.
import itertools, math, sys, numpy as np
from collections import defaultdict
spec=sys.argv[1]; cyc=list(map(int,sys.argv[2].split(',')))
out=[tuple(map(int,p.split('>')[1].split(','))) for p in spec.split()]
n=len(out); A=np.zeros((n,n),dtype=np.int64)
for v in range(n):
    for w in out[v]: A[v,w]=1
B=A.copy()
for i in range(len(cyc)):
    a,b=cyc[i],cyc[(i+1)%len(cyc)]
    assert A[a,b]==1 and A[b,a]==0
    B[a,b]=0; B[b,a]=1
P={}
def R(M):
    m=M.shape[0]
    if m not in P:
        perms=np.array(list(itertools.permutations(range(m))),dtype=np.int8); P[m]=(perms,(perms==np.arange(m)).sum(axis=1))
    perms,f=P[m]; e=M[np.arange(m)[None,:],perms].sum(axis=1)
    hist=np.zeros((m+1,m+1),dtype=np.int64); np.add.at(hist,(f,e),1)
    return hist.tobytes()      # the (fixed points, arcs used) histogram determines the polynomial
def ham(M):
    def dfs(v,vis,k):
        if k==n: return M[v,0]==1
        return any(M[v,w] and not (vis>>w)&1 and dfs(w,vis|(1<<w),k+1) for w in range(n))
    return dfs(0,1,1)
sets=[()]+[(v,) for v in range(n)]+list(itertools.combinations(range(n),2))
ok=all(R(np.delete(np.delete(A,S,0),S,1))==R(np.delete(np.delete(B,S,0),S,1)) for S in sets)
print(f"n={n}, cycle {cyc}: all {len(sets)} polynomials equal: {ok}; Hamiltonian before/after: {ham(A)}/{ham(B)}; D' is the labelled converse: {bool((B==A.T).all())}")
