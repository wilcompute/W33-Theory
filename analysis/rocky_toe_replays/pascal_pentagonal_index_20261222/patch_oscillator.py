"""Uniform microscopic switches on genuinely disjoint handle patches."""
import numpy as np, itertools, json
from math import comb, pi
# A tetrahedral triangular face is replaced by punctured Csaszar.
tet=[(0,1,2),(0,1,3),(0,2,3),(1,2,3)]
cs={tuple(sorted((i,(i+1)%7,(i+3)%7))) for i in range(7)}|{tuple(sorted((i,(i+2)%7,(i+3)%7))) for i in range(7)}
cap=min(cs); puncture=cs-{cap}
# Build sphere with n disjoint marked triangular faces by inserting a new inner triangle in
# each chosen face, annulus triangulated by six triangles. All old faces subdivided as needed.
def refine(F,face,nextid):
    a,b,c=face; x,y,z=range(nextid,nextid+3)
    F.remove(face)
    F.update(tuple(sorted(s)) for s in [(a,b,y),(a,y,x),(b,c,z),(b,z,y),(c,a,x),(c,x,z),(x,y,z)])
    return (x,y,z),nextid+3
def base(n):
    F=set(tet); idx=4
    while len(F)<n:
        f=min(F); F.remove(f);a,b,c=f
        F.update(tuple(sorted(s)) for s in [(a,b,idx),(b,c,idx),(c,a,idx)]);idx+=1
    marks=[]
    for f in sorted(F)[:n]:
        mark,idx=refine(F,f,idx);marks.append(mark)
    return F,marks,idx
def counts(F):
    V=set().union(*map(set,F)); E={}
    for f in F:
        for e in itertools.combinations(f,2):E[e]=E.get(e,0)+1
    assert set(E.values())=={2}
    # Orient each triangle consistently through edge adjacency.
    edgefaces={}
    for f in F:
        for k in range(3):
            a,b=f[k],f[(k+1)%3];e=tuple(sorted((a,b)))
            edgefaces.setdefault(e,[]).append((f,1 if a<b else -1))
    adj={f:[] for f in F}
    for pair in edgefaces.values():
        (f,a),(g,b)=pair;adj[f].append((g,-a*b));adj[g].append((f,-a*b))
    signs={next(iter(F)):1};stack=list(signs)
    while stack:
        f=stack.pop()
        for g,r in adj[f]:
            if g in signs:assert signs[g]==r*signs[f]
            else: signs[g]=r*signs[f];stack.append(g)
    assert len(signs)==len(F)
    for v in V:
        link={}
        for f in F:
            if v in f:
                a,b=[x for x in f if x!=v];link.setdefault(a,set()).add(b);link.setdefault(b,set()).add(a)
        assert all(len(s)==2 for s in link.values())
        seen=set(); stack=[next(iter(link))]
        while stack:
            a=stack.pop()
            if a in seen:continue
            seen.add(a);stack.extend(link[a]-seen)
        assert len(seen)==len(link)
    return [len(V),len(E),len(F),(2-len(V)+len(E)-len(F))//2]
tests=0; tables=[]
for n in [1,2,3,4,6,8]:
    F,marks,off=base(n); b=counts(F);assert b[-1]==0
    hist=[0]*(n+1)
    for mask in range(1<<n):
        G=set(F)
        for i,face in enumerate(marks):
            if mask>>i&1:
                G.remove(face)
                mapping=dict(zip(cap,face));mapping.update(zip(sorted(set(range(7))-set(cap)),range(off+4*i,off+4*i+4)))
                G.update(tuple(sorted(mapping[x] for x in f)) for f in puncture)
        g=mask.bit_count()
        assert counts(G)==[b[0]+4*g,b[1]+18*g,b[2]+12*g,g]
        hist[g]+=1;tests+=1
    assert hist==[comb(n,k) for k in range(n+1)]
    # Exact radial Hamiltonian projected from microscopic unit individual switches
    D=1<<n; H=np.zeros((D,D)); R=np.zeros((D,n+1))
    for mask in range(D):
        k=mask.bit_count();R[mask,k]=1/np.sqrt(comb(n,k))
        for j in range(n):H[mask,mask^(1<<j)]=1
    A=R.T@H@R
    target=np.zeros_like(A)
    for k in range(n):target[k,k+1]=target[k+1,k]=np.sqrt((k+1)*(n-k))
    assert np.max(abs(H@R-R@target))<1e-12
    tables.append({"patches":n,"base":b,"histogram":hist,"projection_residual":float(np.max(abs(A-target)))})
# uniform chain of dependent receipts, hard upper bound on finite-time scan only
L=14; H=np.diag(np.ones(L),1)+np.diag(np.ones(L),-1)
w,Q=np.linalg.eigh(H); times=np.linspace(0,100,50001)
prob=abs((Q[0]*Q[-1])@np.exp(-1j*w[:,None]*times))**2;i=prob.argmax()
print(json.dumps({"validated_manifolds":tests,"patches":tables,"dependent_path_uniform_hopping":{"best_probability_0_to_100":float(prob[i]),"time":float(times[i]),"perfect_transfer_impossible":"P15 adjacent nonzero eigenvalue ratio sin(pi/16)/sin(pi/8)=1/(2cos(pi/16)) irrational"}},indent=2))
