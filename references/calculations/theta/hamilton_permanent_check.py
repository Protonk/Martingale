# Independent check for n=8: enumerate 2-in 2-out loopless simple digraphs up to isomorphism (pynauty),
# compute R_A(s,t)=per(A+sI+tJ) exactly by summing over all 8! permutations, test Hamiltonicity by search.
import itertools, numpy as np, pynauty, math, sys
from collections import defaultdict
import sys
n=int(sys.argv[1]) if len(sys.argv)>1 else 8
def partitions(rem,maxp):
    if rem==0: yield []; return
    for p in range(min(rem,maxp),1,-1):
        if rem-p==1: continue
        for rest in partitions(rem-p,p): yield [p]+rest
def sigma_of(parts):
    s=[0]*n; p=0
    for l in parts:
        for q in range(l): s[p+q]=p+(q+1)%l
        p+=l
    return s
def taus(sig):
    tau=[0]*n; used=[False]*n
    def rec(i):
        if i==n: yield tuple(tau); return
        for v in range(n):
            if used[v] or v==i or v==sig[i]: continue
            used[v]=True; tau[i]=v
            yield from rec(i+1)
            used[v]=False
    yield from rec(0)
def connected(arcs):
    adj=defaultdict(set)
    for a,b in arcs: adj[a].add(b); adj[b].add(a)
    seen={0}; st=[0]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    return len(seen)==n
def strongly_connected(out):
    def reach(o):
        seen={0}; st=[0]
        while st:
            x=st.pop()
            for y in o[x]:
                if y not in seen: seen.add(y); st.append(y)
        return len(seen)==n
    inn=[[] for _ in range(n)]
    for x in range(n):
        for y in out[x]: inn[y].append(x)
    return reach(out) and reach(inn)
def ham_count(out):
    cnt=0
    def dfs(v,visited,k):
        nonlocal cnt
        if k==n:
            if 0 in out[v]: cnt+=1
            return
        for w in out[v]:
            if not (visited>>w)&1: dfs(w,visited|(1<<w),k+1)
    dfs(0,1,1); return cnt
classes={}
for parts in partitions(n,n):
    sig=sigma_of(parts)
    for tau in taus(sig):
        out=[sorted((sig[i],tau[i])) for i in range(n)]
        arcs=[(i,j) for i in range(n) for j in out[i]]
        if not connected(arcs): continue
        g=pynauty.Graph(n,directed=True,adjacency_dict={i:out[i] for i in range(n)})
        cert=pynauty.certificate(g)
        if cert not in classes: classes[cert]=out
print("connected 2-in 2-out digraphs on 8 vertices up to isomorphism:",len(classes))
perms=np.array(list(itertools.permutations(range(n))),dtype=np.int8)
fixed=(perms==np.arange(n)).sum(axis=1)
def Rpoly(out):
    A=np.zeros((n,n),dtype=np.int64)
    for i in range(n):
        for j in out[i]: A[i,j]=1
    assert (A.sum(0)==2).all() and (A.sum(1)==2).all() and (np.diag(A)==0).all() and A.max()==1
    e=A[np.arange(n)[None,:],perms].sum(axis=1)
    hist=defaultdict(int)
    for f,ee in zip(fixed.tolist(),e.tolist()): hist[(f,ee)]+=1
    coef=defaultdict(int)   # coefficient of s^a t^b
    for (f,ee),c in hist.items():
        z=n-f-ee
        for a in range(f+1):                 # (s+t)^f
            for b in range(ee+1):            # (1+t)^e
                coef[(a,(f-a)+b+z)]+=c*math.comb(f,a)*math.comb(ee,b)
    return tuple(sorted((k,v) for k,v in coef.items() if v))
groups=defaultdict(list)
for cert,out in classes.items():
    assert strongly_connected(out)
    groups[Rpoly(out)].append((ham_count(out),out))
print("distinct polynomials:",len(groups))
mixed=[(R,g) for R,g in groups.items() if any(h>0 for h,_ in g) and any(h==0 for h,_ in g)]
print("polynomials shared by a Hamiltonian and a non-Hamiltonian digraph:",len(mixed))
for R,g in mixed:
    print("--- class with",len(g),"digraphs")
    for h,out in g:
        print("  Hamilton cycles:",h," arcs:"," ".join(f"{i}->{out[i][0]},{out[i][1]}" for i in range(n)))
    d=dict(R)
    print("  R(s,0)=per(A+sI):"," + ".join(f"{d[(a,0)]}s^{a}" for a in range(n+1) if (a,0) in d))
    print("  R(0,t)=per(A+tJ):"," + ".join(f"{d[(0,b)]}t^{b}" for b in range(n+1) if (0,b) in d))
    print("  number of nonzero coefficients:",len(d)," R(1,1)=",sum(d.values()))
sizes=defaultdict(int)
for g in groups.values(): sizes[len(g)]+=1
print("class sizes (size: how many polynomials):",dict(sorted(sizes.items())))
