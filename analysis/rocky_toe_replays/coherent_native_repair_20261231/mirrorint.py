"""Actual finite 8-flavor Majorana wall with quartic interaction and spatial mixing."""
import json
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh, splu
from itertools import combinations, product
N=12
n=2**N
x=np.arange(n)
parity=np.array([int(i).bit_count()%2 for i in x])
inds=[np.where(parity==p)[0] for p in [0,1]]
I=sp.eye(n,format='csr',dtype=complex)
def g(j):
    q=j//2;s=np.array([(-1)**(int(k)&((1<<q)-1)).bit_count() for k in x],complex)
    if j%2: s*=1j*(1-2*((x>>q)&1))
    return sp.csr_matrix((s,(x^(1<<q),x)),shape=(n,n))
G=[g(j) for j in range(24)]
a=G[:8]; b=G[9::2]; c=G[8::2]
allg=a+b+c
def prod(gs):
    v=I
    for h in gs:v=v@h
    return v
def maxabs(m):return float(max(abs(m.data),default=0)) if sp.issparse(m) else float(np.max(abs(m)))
for i,j in combinations(range(24),2):assert maxabs(G[i]@G[j]+G[j]@G[i])==0
for h in G:assert maxabs(h@h-I)==0
U=prod([a[j] for j in (1,3,5,7)])
assert maxabs(U@U.conjugate()-I)==0
signs=np.array([1]*8+[-1]*8+[1]*8)
for h,s in zip(allg,signs):assert maxabs(U@h.conjugate()@U.getH()-s*h)==0
stab_ids=[(0,1,2,3),(0,1,4,5),(0,2,4,6),(4,5,6,7)]
stab=[prod([a[j] for j in ids]) for ids in stab_ids]
for s in stab:assert maxabs(s@s-I)==0 and maxabs(s-s.getH())==0
for s,t in combinations(stab,2):assert maxabs(s@t-t@s)==0
for subset in product([0,1],repeat=4):
    if any(subset): assert abs(prod([s for k,s in zip(subset,stab) if k]).diagonal().sum())==0
H0=-sum(stab)-1j*sum(bj@cj for bj,cj in zip(b,c))
Ht=1j*sum(aj@bj for aj,bj in zip(a,b))
Hv=prod([a[0],a[1],c[0],c[1]])+prod([a[2],a[3],c[2],c[3]])+prod([a[4],a[5],c[4],c[5]])+prod([a[6],a[7],c[6],c[7]])
for h in (H0,Ht,Hv):
    assert maxabs(h-h.getH())==0
    assert maxabs(U@h.conjugate()@U.getH()-h)==0
# Both parities, two smallest energies each; sparse full opposite-parity resolvent.
rng=np.random.default_rng(103)
rows=[]
for t,v in [(0,0),(.05,0),(.1,.02),(.25,0),(.25,.1),(.5,.1),(.5,.25),(1,.1),(1.5,.3),(2,.5)]:
    H=H0+t*Ht+v*Hv
    Hb=[H[ii,:][:,ii].tocsc() for ii in inds]
    pairs=[eigsh(M,k=3,which='SA',tol=2e-11,v0=rng.normal(size=M.shape[0])) for M in Hb]
    levels=sorted([(float(e),p,j) for p,(ev,_) in enumerate(pairs) for j,e in enumerate(ev)])
    E,p,j=levels[0]
    gap=levels[1][0]-E
    assert gap>1e-8
    psi=np.zeros(n,complex);psi[inds[p]]=pairs[p][1][:,j]
    res=np.linalg.norm(H@psi-E*psi);assert res<1e-8
    X=np.column_stack([(h@psi)[inds[1-p]] for h in allg])
    D=Hb[1-p]-E*sp.eye(len(inds[1-p]),format='csc')
    lu=splu(D)
    Y=lu.solve(X)
    rr=maxabs(D@Y-X);assert rr<1e-8
    C=X.conj().T@Y
    K=C.T-C
    same=(signs[:,None]==signs[None,:]);assert maxabs(K[same])<1e-8
    ev,V=np.linalg.eigh(K)
    null=V[:,abs(ev)<1e-8]
    assert null.shape[1]==8
    slope=Y.conj().T@Y
    slope=slope+slope.T
    Zv=np.linalg.eigvalsh(null.conj().T@slope@null)
    assert min(Zv)>1e-8
    # Direct two-frequency Lehmann test of linear Green zeros.
    om=1e-4
    gp=X.conj().T@splu((1j*om)*sp.eye(D.shape[0],format='csc')-D).solve(X)
    gm=X.conj().T@splu((1j*om)*sp.eye(D.shape[0],format='csc')+D).solve(X)
    GW=gp+gm.T
    linearerr=maxabs(null.conj().T@(GW/(1j*om)+slope)@null)
    assert linearerr<1e-4
    zweights=[float(np.sum(abs(null[k:k+8])**2)/8) for k in (0,8,16)]
    rows.append(dict(t=t,v=v,ground_energy=E,gap=gap,odd_or_opposite_parity_gap=min(pairs[1-p][0])-E,ground_parity=p,zero_count=null.shape[1],zero_weights=zweights,zero_slope_min=float(min(Zv)),zero_slope_max=float(max(Zv)),nonzero_green_min=float(min(abs(ev[abs(ev)>1e-8]))),same_sign_residual=maxabs(K[same]),linear_error=linearerr,solve_residual=rr,ground_residual=float(res),conservative_gap_bound=2-16*t-8*abs(v)))
print(json.dumps(dict(model='actual interacting 24-Majorana active slab, 4096 Fock states, plus 8 decoupled physical-end Majoranas',rows=rows,anticommutation_checks=276),indent=2))
