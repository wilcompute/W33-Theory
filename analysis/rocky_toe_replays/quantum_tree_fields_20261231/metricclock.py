"""Toric forest state fixed-Hamiltonian rigidity and isotropic dynamical clock."""
import itertools as it,json,pathlib
import numpy as np
from scipy.linalg import expm
E=list(it.combinations(range(4),2))
v=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],int)
D=np.column_stack([v[i]-v[j] for i,j in E])
S=[]; W={}
for k in range(4):
    for I in it.combinations(range(6),k):
        gram=D[:,I].T@D[:,I]
        weight=sum((-1)**sum(p[i]>p[j] for i in range(k) for j in range(i+1,k))*int(np.prod([gram[i,p[i]] for i in range(k)],dtype=np.int64)) for p in it.permutations(range(k)))
        if weight>0:
            s=tuple(int(j in I) for j in range(6))
            S.append(s);W[s]=weight
assert len(S)==38
Z=np.array(S,int)
F=np.column_stack([np.ones(len(S),int),Z])
def rankmod(a,p):
    a=np.asarray(a,dtype=np.int64).copy()%p
    r=0
    for j in range(a.shape[1]):
        ids=np.flatnonzero(a[r:,j])
        if len(ids)==0:continue
        i=r+ids[0];a[[i,r]]=a[[r,i]]
        a[r]=a[r]*pow(int(a[r,j]),-1,p)%p
        c=a[:,j].copy();c[r]=0
        a=(a-c[:,None]*a[r])%p;r+=1
        if r==a.shape[0]:break
    return r
deltas={tuple(a-b) for a,b in it.product(Z,Z)}
deltas.remove((0,)*6)
# one representative of each pair +/-delta
reps=sorted(d for d in deltas if next(x for x in d if x)!=-1)
ranks={}
for delta in reps:
    rows=[]
    for s,f in zip(S,F):
        pred=tuple(x-y for x,y in zip(s,delta))
        succ=tuple(x+y for x,y in zip(s,delta))
        if pred not in W: rows.append(np.r_[f,np.zeros(7,int)])
        if succ not in W: rows.append(np.r_[np.zeros(7,int),f])
        if pred in W:
            fprev=np.r_[1,pred]
            rows.append(np.r_[W[s]*f,-W[pred]*fprev])
    a=np.array(rows)
    r=rankmod(a,257);r2=rankmod(a,509)
    assert r==r2==14,(delta,r,r2)
    ranks[r]=ranks.get(r,0)+1
# invariant isotropic orbit under native quadratic Rabi h: blocks 3 reference and 6 edge
h=np.block([[np.zeros((3,3)),D],[D.T,np.zeros((6,6))]])
assert np.array_equal(D@D.T,16*np.eye(3))
def graph(W):
    return np.vstack([np.eye(3),W])
def frame(W):
    X=graph(W);G=X.conj().T@X
    e,U=np.linalg.eigh(G)
    return X@(U@np.diag(e**-.5)@U.conj().T)
def extract(X):
    W=X[3:,:]@np.linalg.inv(X[:3,:])
    w=np.einsum('ei,ei->e',W,D.T)/8
    residual=np.linalg.norm(W-w[:,None]*D.T)
    return w,residual
iso=[];aniso=[]
rng=np.random.default_rng(13177)
for t in np.linspace(.01,.35,15):
    X=expm(-1j*t*h)@graph(np.zeros((6,3)))
    w,res=extract(X)
    assert np.max(abs(w+1j*np.tan(4*t)/4))<1e-13 and res<1e-12
    P=frame(w[:,None]*D.T);n=np.sum(abs(P[3:,:])**2)
    assert abs(n-3*np.sin(4*t)**2)<1e-12
    # Log-volume via relative particle occupation N/(3-N)=16z.
    z=abs(w[0])**2;assert abs(z-n/(16*(3-n)))<1e-12
    iso.append(dict(time=float(t),edge_occupation=float(n),z=float(z),residual=float(res)))
for k in range(16):
    w=(.1+rng.random(6))*.4*np.exp(1j*rng.uniform(0,6,6))
    X=graph(w[:,None]*D.T)
    # initial instantaneous normal component (orthogonal to the parameter tangents in graph coords)
    W=X[3:];dot=-1j*(D.T-W@D@W)
    coeff=np.einsum('ei,ei->e',dot,D.T)/8
    error=np.linalg.norm(dot-coeff[:,None]*D.T)
    assert error>1e-4
    _,res=extract(expm(-1j*.01*h)@X)
    assert abs(res/.01-error)<.12*error
    aniso.append(dict(instantaneous_normal=float(error),finite_normal=float(res)))
# Restrict to the exact isotropic CP1 family; check Hamiltonian and clock turning bounds.
energyrows=[]
for k in range(12):
    w=(.04+.3*rng.random())*np.exp(1j*rng.uniform(0,6))
    X=frame(w*D.T)
    Hmean=float(np.trace(X.conj().T@h@X).real)
    n=float(np.sum(abs(X[3:,:])**2))
    assert abs(Hmean-8*np.sqrt(n*(3-n))*np.cos(np.angle(w)))<1e-12
    radius=np.sqrt(2.25-(Hmean/8)**2)
    vals=[];maxres=0
    for t in np.linspace(0,np.pi/4,129):
        Y=expm(-1j*t*h)@X
        nt=float(np.sum(abs(Y[3:,:])**2))
        wt,res=extract(Y)
        maxres=max(maxres,res)
        assert abs(np.trace(Y.conj().T@h@Y).real-Hmean)<1e-12
        assert abs(nt-1.5)<=radius+1e-12
        vals.append(nt)
    assert maxres<1e-11
    assert abs(max(vals)-(1.5+radius))<.001
    assert abs(min(vals)-(1.5-radius))<.001
    energyrows.append(dict(energy=Hmean,lower=1.5-radius,upper=1.5+radius,sampled_min=min(vals),sampled_max=max(vals),normal_residual=maxres))
out=dict(status='PASS',forest_span=len(S),difference_weights=len(deltas),paired_weights=len(reps),modular_full_rank_blocks=ranks,global_continuous_generators_in_span=7,nontrivial_projective_generators=6,isotropic=iso,anisotropic=aniso,isotropic_energy_shells=energyrows)
print(json.dumps(out,indent=2));pathlib.Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
