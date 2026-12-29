"""Temporal rotation-axis orientation and latent write-back. NumPy verifier."""
from math import sqrt, cosh, acosh, log, ceil
from itertools import product, combinations, permutations
import json
import numpy as np

phi=(1+sqrt(5))/2
verts=np.array([np.roll([0,a,b*phi],j) for a in [-1,1] for b in [-1,1] for j in range(3)])
verts=verts/np.linalg.norm(verts,axis=1)[:,None]
dot=verts@verts.T
adj=np.isclose(dot,1/sqrt(5),atol=1e-12)
assert np.all(adj.sum(axis=1)==5)
def orth(v,w):
    z=w-(v@w)*v;z/=np.linalg.norm(z)
    return np.column_stack([v,z,np.cross(v,z)])
source=orth(verts[0],verts[np.flatnonzero(adj[0])[0]])
group=np.array([orth(v,w)@source.T for i,v in enumerate(verts) for j,w in enumerate(verts) if adj[i,j]])
assert len(group)==60
perm=[]
for g in group:
    assert np.max(np.abs(g.T@g-np.eye(3)))<1e-14 and abs(np.linalg.det(g)-1)<1e-14
    x=verts@g.T
    near=np.argmax(x@verts.T,axis=1)
    assert np.max(np.linalg.norm(x-verts[near],axis=1))<1e-14
    assert len(set(near))==12
    perm.append(tuple(near))
assert len(set(perm))==60
for p,q in product(perm,repeat=2):
    assert tuple(p[j] for j in q) in perm
for e in np.eye(3):
    g=2*np.outer(e,e)-np.eye(3)
    assert np.min(np.max(abs(group-g),axis=(1,2)))<1e-14
Dsign=[np.diag(s) for s in product([-1,1],repeat=3) if np.prod(s)==1]
frame_pairs=0
for d in Dsign:
    for g in group:
        assert np.min(np.max(abs(group-g@d),axis=(1,2)))<1e-14
        frame_pairs+=1
orbit_sizes=[]
def df(x): return np.prod(list(range(x,0,-2)),dtype=float) if x>0 else 1
for i in range(3):
    n=group[:,:,i]
    orbit_sizes.append(len(np.unique(n.round(12),axis=0)))
    for a in range(6):
        for b in range(6-a):
            for c in range(6-a-b):
                target=0 if a%2 or b%2 or c%2 else df(a-1)*df(b-1)*df(c-1)/df(a+b+c+1)
                assert abs(np.mean(n[:,0]**a*n[:,1]**b*n[:,2]**c)-target)<1e-14

def cross(n):
    x,y,z=np.asarray(n).T
    C=np.zeros((len(x),3,3))
    C[:,0,1]=-z; C[:,0,2]=y; C[:,1,0]=z; C[:,1,2]=-x; C[:,2,0]=-y; C[:,2,1]=x
    return C
scalar=np.eye(3).ravel()/sqrt(3)
skews=cross(np.eye(3)).reshape(3,9)/sqrt(2)
basis=np.vstack([scalar,skews])
assert np.max(abs(basis@basis.T-np.eye(4)))<1e-14
X=np.array([np.outer(scalar,v)+np.outer(v,scalar) for v in skews])
X4=np.array([basis@x@basis.T for x in X])
B=sum(np.kron(x,x) for x in X4)
eps=np.zeros((3,3,3))
for p in permutations(range(3)):
    eps[p]=np.linalg.det(np.eye(3)[list(p)])
C=sum(eps[a,b,c]*np.kron(np.kron(X4[a],X4[b]),X4[c]) for a,b,c in product(range(3),repeat=3))
be=np.linalg.eigvalsh(B); ce=np.linalg.eigvalsh(C)
def counts(vals,labels):
    out=[int(np.isclose(vals,x,atol=1e-12).sum()) for x in labels];assert sum(out)==len(vals)
    return out
assert counts(be,[-sqrt(3),-1,0,1,sqrt(3)])==[1,3,8,3,1]
assert counts(ce,[-sqrt(6),-sqrt(2),0,sqrt(2),sqrt(6)])==[1,9,44,9,1]
rng=np.random.default_rng(29837)
cov_checks=0
for _ in range(40):
    u,_=np.linalg.qr(rng.normal(size=(3,3)));u[:,0]*=np.linalg.det(u)
    W=np.kron(u,u)
    assert max(np.max(abs(W@X[i]@W.T-np.einsum("a,aij->ij",u[:,i],X))) for i in range(3))<1e-14
    cov_checks+=3

def data(n,t):
    R=t*np.eye(3)+(1-t)*n[:,:,None]*n[:,None,:]+sqrt(1-t*t)*cross(n)
    assert np.max(abs(R@R.transpose(0,2,1)-np.eye(3)))<2e-14
    v=R.reshape(-1,9)/sqrt(3)
    p=3/(4-t*t)
    rho=(1-p)*np.outer(scalar,scalar)+p*v[:,:,None]*v[:,None,:]
    return v,rho
def boost_choi(n,t):
    c=1/t;s=sqrt(max(0,c*c-1))
    B=c*np.eye(3)-(c-1)*n[:,:,None]*n[:,None,:]+1j*s*cross(n)
    v=B.reshape(-1,9)/sqrt(4*c*c-1)
    return np.einsum("gi,gj->ij",v,v.conj())/len(n)
def same_choi(rho):
    return rho.mean(0)
def pair_ch(r,s):
    return np.einsum("gij,gkl->ikjl",r,s).reshape(81,81)/len(r)
def orient(r,s,t):
    ra=np.einsum("gij,aij->ga",r,X);sa=np.einsum("gij,aij->ga",s,X);ta=np.einsum("gij,aij->ga",t,X)
    return np.einsum("abc,ga,gb,gc->",eps,ra,sa,ta)/(len(r)*sqrt(6))
def distance(vplus,vminus,pr):
    # Every identity-coin mask except all three rotations cancels by pair equality.
    # Nonzero signed eigenvalues via the 120-by-120 Gram square root.
    gram=np.ones((120,120))
    for vp,vm in zip(vplus,vminus):
        v=np.vstack([vp,vm])
        gram*=v@v.T
    gram*=pr**3/60
    e,q=np.linalg.eigh(gram)
    assert e.min()>-1e-14
    root=(q*np.sqrt(np.maximum(e,0)))@q.T
    mat=(root*np.r_[np.ones(60),-np.ones(60)])@root
    eig=np.linalg.eigvalsh(mat)
    assert abs(eig.sum())<1e-12
    return float(abs(eig).sum()/2),int(np.count_nonzero(abs(eig)>1e-10))

def opt_t():
    a,b=0.,1.
    for _ in range(60):
        m=(a+b)/2
        if m*m*m+14*m*m+2*m-8>0:b=m
        else:a=m
    return (a+b)/2
results=[];pair_entries=0;orientation_terms=0;ch_checks=0;write_cases=0;metric_checks=0
for eta in [.05,.2,.5,acosh(1/opt_t()),1,1.5,2,3,5,100]:
    t=1/cosh(eta);pr=3/(4-t*t)
    gamma=2*pr*(1+2*t)/3*sqrt(2/3)*sqrt(1-t*t)
    A=gamma**3/sqrt(6)
    rho={};vec={}
    for i in range(3):
        for j in [-1,1]:
            v,r=data(j*group[:,:,i],t);vec[i,j]=v;rho[i,j]=r
            assert np.max(abs(r.mean(0)-boost_choi(j*group[:,:,i],t)))<3e-14
            assert np.max(abs(r.mean(0)-rho[0,-1].mean(0)))<3e-14
            ch_checks+=81*2
    for i,j in combinations(range(3),2):
        p=pair_ch(rho[i,1],rho[j,1])
        for a,b in product([-1,1],repeat=2):
            assert np.max(abs(pair_ch(rho[i,a],rho[j,b])-p))<1e-14
            pair_entries+=81**2
    plus=orient(rho[0,1],rho[1,1],rho[2,1])
    minus=orient(rho[0,1],rho[1,1],rho[2,-1])
    assert max(abs(plus-A),abs(minus+A))<1e-14
    orientation_terms+=2*60*6
    # Gram readout and calibration, fixed directions per frame.
    z=np.array([np.einsum("gij,aij->ga",rho[i,1],X) for i in range(3)])
    gj=np.einsum("iga,jga->gij",z,z)/(gamma**2)
    assert np.max(abs(gj-np.eye(3)))<2e-13
    metric_checks+=60*9
    td,rank=distance([vec[i,1] for i in range(3)],[vec[0,1],vec[1,1],vec[2,-1]],pr)
    assert td+2e-14>=A and td<=pr**3+2e-14
    vals=[]
    for sigma in [-1,1]:
        for f in [0,.2,.5,.83,1]:
            ew=eqw=0.
            for q in [-1,1]:
                static=orient(rho[0,1],rho[1,q],rho[2,sigma])
                directed=orient(rho[0,1],rho[1,q],rho[2,q*sigma])
                assert max(abs(static-q*sigma*A),abs(directed-sigma*A))<1e-14
                w=(1-f)*static+f*directed
                ew+=w/2;eqw+=q*w/2
                write_cases+=2
            assert max(abs(ew-f*sigma*A),abs(eqw-(1-f)*sigma*A),abs(ew/(ew+eqw)-f))<2e-13
            vals.append(dict(sigma=sigma,responds=f,ordinary=ew,sign_weighted=eqw,recovered_fraction=ew/(ew+eqw)))
    results.append(dict(eta=eta,t=t,gamma=gamma,Cmean=plus,contrast=2*A,helstrom_distance=td,helstrom_success=(1+td)/2,signed_rank=rank,hoeffding_95=ceil(8*log(20)/(2*A)**2),write=vals))

# Hidden parity across arbitrary number of pre-assigned slots, verified exactly
# for every proper subset, and measured via factorized actual Choi observables.
parity_results=[]
gamma_eta=acosh(1/opt_t())
tt=1/cosh(gamma_eta);p=3/(4-tt*tt);gam=2*p*(1+2*tt)/3*sqrt(2/3)*sqrt(1-tt*tt)
par_z={}
for i in range(3):
 for q in [-1,1]:
    _,r=data(q*np.eye(3)[i:i+1],tt)
    par_z[i,q]=np.einsum("gij,aij->a",r,X)
for m in range(2,11):
    axes=([0,1,2]+[0]*(m-3)) if m%2 else [0]*m
    runs={s:[seq for seq in product([-1,1],repeat=m) if np.prod(seq)==s] for s in [-1,1]}
    subset_checks=0
    for mask in range((1<<m)-1):
        inds=[i for i in range(m) if mask&(1<<i)]
        hist=[]
        for s in [-1,1]:
            h={}
            for seq in runs[s]:
                key=tuple(seq[i] for i in inds)
                h[key]=h.get(key,0)+1
            hist.append(h)
        assert hist[0]==hist[1] and len(hist[0])==2**len(inds)
        subset_checks+=1
    amp=gam**m/(sqrt(6)*3**((m-3)/4)) if m%2 else gam**m/3**(m/4)
    for s in [-1,1]:
        average=0.
        for seq in runs[s]:
            z=[par_z[i,q] for i,q in zip(axes,seq)]
            if m%2:
                x=np.linalg.det(np.array(z[:3]))/sqrt(6)
                start=3
            else:x=1.;start=0
            for k in range(start,m,2):
                x*=z[k]@z[k+1]/sqrt(3)
            average+=x/len(runs[s])
        assert abs(average-s*amp)<1e-13
    parity_results.append(dict(slots=m,proper_subset_histogram_checks=subset_checks,sign_histories=2**m,mean_abs=amp,contrast=2*amp))

print(json.dumps(dict(parity_results=parity_results,group_order=len(group),orbit_sizes=orbit_sizes,frame_right_sign_checks=frame_pairs,B_counts=[1,3,8,3,1],C_counts=[1,9,44,9,1],results=results,checks=dict(group_closure=3600,pair_entries=pair_entries,one_use_choi_entries=ch_checks,orientation_terms=orientation_terms,write_cases=write_cases,metric_checks=metric_checks,covariance_checks=cov_checks)),indent=2))
