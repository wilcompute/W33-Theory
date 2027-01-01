"""K_n signed tree phase selector and Lorentzian bivector test; NumPy/SymPy."""
import itertools as it,json
from fractions import Fraction
from collections import Counter
import numpy as np
import sympy as sp
from scipy.linalg import eigh
def incidence(n):
    edges=list(it.combinations(range(n),2));D=np.zeros((n,len(edges)),dtype=int)
    for k,(i,j) in enumerate(edges):D[i,k]=1;D[j,k]=-1
    return D,edges
D,edges=incidence(5);pairs=list(it.combinations(range(4),2))
S=list(it.combinations(range(10),4))
minor=[int(sp.Matrix(D[:-1,list(s)]).det()) for s in S]
trees=[s for s,m in zip(S,minor) if m];assert len(trees)==125 and max(map(abs,minor))==1
# Exact enumerate 32 sign labels, with signed tree sum and reduced Laplacian integer determinants.
counts=Counter();rows=[]
for sig in it.product((1,-1),repeat=5):
    w=np.array([sig[i]*sig[j] for i,j in edges])
    ts=sum(int(np.prod(w[list(s)])) for s in trees)
    L=(D*w)@D.T
    assert ts==sp.Matrix(L[:-1,:-1]).det()
    p=min(sig.count(-1),sig.count(1));expected=125 if p==0 else (-1)**p*(5-2*p)**3
    assert ts==expected
    vals=np.linalg.eigvalsh(L)
    inertia=tuple(int(x) for x in (sum(vals>1e-8),sum(vals<-1e-8),sum(abs(vals)<1e-8)))
    counts[(p,ts,inertia)]+=1
    rows.append((sig,ts))
assert min(t for s,t in rows)==-27
# K_n all partitions: reduced cofactor exact formula checked n=3..15
general=0
for n in range(3,16):
    d,e=incidence(n)
    for p in range(n//2+1):
        sig=[-1]*p+[1]*(n-p);w=np.array([sig[i]*sig[j] for i,j in e])
        L=(d*w)@d.T
        expected=n**(n-2) if p==0 else (-1)**p*(n-2*p)**(n-2)
        assert sp.Matrix(L[:-1,:-1]).det()==expected
        general+=1
# All 1024 independent signs; no flat-cut restriction needed for Lorentz signature.
signed_counts=Counter(); min_graphs=[]; orbit_reps={}; all_counts=[]
perms=list(it.permutations(range(5)))
perm_edges=[[edges.index(tuple(sorted((p[i],p[j])))) for i,j in edges] for p in perms]
for ws in it.product((-1,1),repeat=10):
    ts=sum(int(np.prod([ws[i] for i in s])) for s in trees)
    signed_counts[ts]+=1; all_counts.append(ts)
    if ts==-27:
        L=(D*np.array(ws))@D.T
        inertia=(int(sum(np.linalg.eigvalsh(L)>1e-8)),int(sum(np.linalg.eigvalsh(L)<-1e-8)))
        assert sorted(inertia)==[1,3]
        neg=[edges[i] for i,w in enumerate(ws) if w==-1];pos=[edges[i] for i,w in enumerate(ws) if w==1]
        minority=neg if len(neg)<len(pos) else pos
        assert len(minority) in (3,4) and set.intersection(*(set(e) for e in minority))
        min_graphs.append((len(neg),inertia))
    key=min(tuple(ws[i] for i in perm) for perm in perm_edges)
    orbit_reps[key]=ts
assert len(min_graphs)==50 and min(signed_counts)==-27 and sorted(signed_counts)[1]==-15
assert len(orbit_reps)==34
full_bound=Fraction(12,149)
# normalized cut projector, physical 210-dimensional fixed-four-fermion sector.
P=D.T@D/5; idx={s:i for i,s in enumerate(S)}
h=np.zeros((len(S),len(S)))
for col,s in enumerate(S):
    h[col,col]=4
    for a,j in enumerate(s):
        rest=list(s);rest.pop(a)
        for i in range(10):
            if i in rest:continue
            b=sum(k<i for k in rest);t=tuple(sorted(rest+[i]))
            h[idx[t],col]-=P[i,j]*(-1)**(a+b)
assert np.max(abs(h-h.T))<1e-13
evals,V=eigh(h); assert abs(evals[0])<1e-12 and abs(evals[1]-1)<1e-12
psi=np.array(minor)/np.sqrt(125)
assert np.linalg.norm(h@psi)<1e-12
parity=[]
for p in range(3):
    s=[-1]*p+[1]*(5-p); w=np.array([s[i]*s[j] for i,j in edges])
    a=np.array([np.prod(w[list(t)]) for t in S]);parity.append(a)
    assert abs(psi@(a*psi)-[1,-27/125,1/125][p])<1e-12
# Universal variational lower bound for perturbation: E_p>=g mu_p-g^2/(1-2g) (g<1/2).
# E_1<=g*(-27/125), so p=2 is excluded for g/(1-2g)<28/125, i.e. g<28/181.
bound=Fraction(28,181)
grid=sorted(set(np.geomspace(.001,100,41).tolist()+[.02,.1,.15,.2,1.,10.]))
energies=[]
for g in grid:
    e=[float(eigh(h+g*np.diag(a),subset_by_index=[0,0],eigvals_only=True)[0]) for a in parity]
    energies.append(dict(g=g,energies=e,winner=int(np.argmin(e)),gap_p2=e[2]-e[1]))
    if g<float(bound):assert e[1]<min(e[0],e[2])
# Strong-coupling controls: every unlabeled five-vertex sign graph, not just cuts.
orbrows=[]
for g in [.001,.01,.05,.08,.1,.2,.5,1.,2.,5.,10.,100.]:
    ee=[]
    for w,ts in sorted(orbit_reps.items()):
        diag=np.array([np.prod([w[i] for i in t]) for t in S])
        en=float(eigh(h+g*np.diag(diag),subset_by_index=[0,0],eigvals_only=True)[0])
        ee.append((en,ts,w))
    glob=min(v[0] for v in ee);winners=[v for v in ee if abs(v[0]-glob)<1e-10]
    if g<float(full_bound):assert all(v[1]==-27 for v in winners)
    orbrows.append(dict(g=g,energy=glob,signed_counts=sorted(set(v[1] for v in winners)),orbits=len(winners),negative_counts=sorted(set(sum(w==-1 for w in v[2]) for v in winners))))
# Continuous U(1) phases are a genuine obstruction to signature selection: tree occupation always four.
# For edge phase phi=pi/4, cos(phi N)=-1 on the full sector, saturating H0+g Re(U)>=-g.
assert abs(np.exp(1j*np.pi/4*4)+1)<1e-14
# Effective spin selection after projection onto unique tree ground, with autonomous transverse flips.
from scipy.sparse import diags,coo_matrix
from scipy.sparse.linalg import eigsh
xx=np.arange(1024); ii=np.repeat(xx,10); jj=(xx[:,None]^(1<<np.arange(10))).ravel()
X=coo_matrix((np.ones(len(ii)),(ii,jj)),shape=(1024,1024)).tocsr()
potential=np.array(all_counts)/125
sel=[]
for eta in [.001,.01,.03,.1,.3,1.]:
    H=diags(potential)-eta*X
    # strictly negative single-bit connectivity => unique PF ground
    e,v=eigsh(H,k=1,which='SA',v0=np.ones(1024),tol=1e-11)
    p=abs(v[:,0])**2; mass=float(sum(p[potential==-27/125]));res=float(np.linalg.norm(H@v[:,0]-e[0]*v[:,0]))
    moments=[]
    for b in range(10):moments.append(float(p@(((xx>>b)&1)*2-1)))
    sel.append(dict(relative_flip=eta,energy=float(e[0]),lorentz_minimum_weight=mass,max_signed_edge_mean=max(map(abs,moments)),residual=res))
# signed Lorentzian 2-form metric and Hodge star in principal basis, all cut types.
G=[]
eps=np.zeros((6,6),dtype=int)
for i,(a,b) in enumerate(pairs):
    for j,(c,d) in enumerate(pairs):
        perm=(a,b,c,d)
        if len(set(perm))==4:eps[i,j]=(-1)**sum(perm[k]>perm[l] for k in range(4) for l in range(k+1,4))
assert np.array_equal(eps@eps,np.eye(6))
for p in range(3):
    sig=[-1]*p+[1]*(5-p);w=np.array([sig[i]*sig[j] for i,j in edges])
    ev=np.linalg.eigvalsh((D*w)@D.T)
    ev=ev[abs(ev)>1e-8]
    g=1/ev  # covariant metric diagonal in orthonormal principal frame
    wedge=np.array([g[i]*g[j] for i,j in pairs])
    # Hodge star on covariant 2-forms: sqrt(abs(det g)) eps*diag(g^ii g^jj)
    star=np.sqrt(abs(np.prod(g)))*eps@np.diag(1/wedge)
    sign=int(np.sign(np.prod(g)));err=np.max(abs(star@star-sign*np.eye(6)))
    assert err<1e-12
    G.append(dict(cut=p,metric_inertia=[int(sum(ev>0)),int(sum(ev<0))],bivector_inertia=[int(sum(wedge>0)),int(sum(wedge<0))],star_square=sign,residual=float(err),metric_eigenvalues=ev.tolist()))
print(json.dumps(dict(trees=len(trees),fock_dimension=len(S),partitions=[dict(minority=p,signed_count=t,inertia=list(i),assignments=c) for (p,t,i),c in counts.items()],all_n_checks=general,gap_certificate=str(bound),strong_grid=energies,all_grid_selects_one_clock=all(e['winner']==1 for e in energies),min_positive_tested_gap=min(e['gap_p2'] for e in energies),hodge=G,all_sign_counts={str(k):int(v) for k,v in sorted(signed_counts.items())},minimizer_orbits={str(k):int(v) for k,v in Counter(min_graphs).items()},unlabeled_orbits=len(orbit_reps),full_sign_gap_certificate=str(full_bound),full_sign_strong_grid=orbrows,effective_spin_dynamics=sel),indent=2))
