#!/usr/bin/env python3
"""Actual orbital-bond covariant Hessian under deformation; charge cluster and real holonomy."""
import itertools as it, json
from pathlib import Path
import numpy as np
from scipy.linalg import expm,eigh,svd,null_space
p=.25;t=Delta=1.
N0=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/np.sqrt(3)
def nn(S):
    N=N0@expm(S).T
    return N/np.linalg.norm(N,axis=1)[:,None]
def frame(N):
    mats=[]
    for n in N:
        mats.append(null_space(n[None,:]))
    T=np.zeros((12,8))
    for i,M in enumerate(mats):T[3*i:3*i+3,2*i:2*i+2]=M
    R=np.column_stack([np.cross(a,N).ravel() for a in np.eye(3)])
    Q=null_space(R.T@T)
    assert Q.shape==(8,5)
    return T,Q
def energy(N):
    V=np.column_stack([np.full(4,np.sqrt(p)),np.sqrt(1-p)*N])
    e=eigh(V.T@V,eigvals_only=True)
    return -float(sum((np.sqrt(Delta**2+4*t*t*e)-Delta)/2))
def stiffness(N):
    T,Q=frame(N)
    V=np.column_stack([np.full(4,np.sqrt(p)),np.sqrt(1-p)*N])
    x,U=eigh(V.T@V);a=np.sqrt(Delta**2+4*t*t*x)
    F=(U*(t*t/a))@U.T
    div=-4*t**4/(a[:,None]*a[None,:]*(a[:,None]+a[None,:]))
    W=[];Gs=[];Gd=[]
    for i in range(8):
        w=np.zeros((4,4));w[i//2,1:]=np.sqrt(1-p)*T[3*(i//2):3*(i//2)+3,i]
        W.append(w);G=V.T@w+w.T@V;Gs.append(U.T@G@U)
        z=np.zeros((4,4));z[i//2,1:]=-np.sqrt(1-p)*N[i//2];Gd.append(V.T@z+z.T@V)
    H=np.zeros((8,8))
    for i,j in it.product(range(8),repeat=2):
        G2=W[i].T@W[j]+W[j].T@W[i]
        if i==j:G2+=Gd[i]
        H[i,j]=-np.trace(F@G2)-np.sum(div*Gs[i].T*Gs[j])
    K=Q.T@H@Q;w,U=eigh(K)
    return w,T@Q@U,T,H
w0,U0,T0,H0=stiffness(N0);assert np.allclose(w0,np.array([4,4,4,6,6])/5**1.5,atol=1e-12)
# test analytic Hessian via geodesic directional finite differences at generic strain
S1=np.diag([1.,-.6,-.4]);S1/=np.linalg.norm(S1)
S2=np.array([[0,1,0],[1,0,.3],[0,.3,0]],float);S2/=np.linalg.norm(S2)
def step(N,T,x):
    dy=(T@x).reshape(4,3);r=np.linalg.norm(dy,axis=1)
    return np.cos(r)[:,None]*N+np.sinc(r/np.pi)[:,None]*dy
rng=np.random.default_rng(109);fd=[]
for eps in [0,.05,.15]:
    N=nn(eps*(S1+.4*S2));w,U,T,H=stiffness(N)
    for _ in range(12):
        v=rng.normal(size=8);v/=np.linalg.norm(v);h=.0002
        f=(energy(step(N,T,h*v))+energy(step(N,T,-h*v))-2*energy(N))/h**2
        fd.append(abs(f-v@H@v))
assert max(fd)<1e-6
target=np.array([-2,-2,-2,3,3])
rows=[]
for eps in (0,.005,.01,.02,.05,.10,.2,.3):
    N=nn(eps*(S1+.4*S2));w,U,T,H=stiffness(N)
    alpha,beta=np.linalg.lstsq(np.column_stack([w,np.ones(5)]),target,rcond=None)[0]
    res=np.linalg.norm(alpha*w+beta-target)
    # comparing to frozen charge, after overlap alignment to original horizontal frame
    X,s,Y=svd(U0.T@U);O=X@Y
    charge=np.diag(target);K=O@np.diag(w)@O.T
    rows.append(dict(strain=eps,stiffness=w.tolist(),splitting_triplet=float(w[2]-w[0]),splitting_doublet=float(w[4]-w[3]),cluster_gap=float(w[3]-w[2]),best_affine_charge_fit_residual=float(res),frozen_charge_commutator=float(np.linalg.norm(K@charge-charge@K)),spectral_projector_distance=float(np.linalg.norm(U[:,:3]@U[:,:3].T-U0[:,:3]@U0[:,:3].T))))
assert rows[0]["best_affine_charge_fit_residual"]<1e-12
assert rows[4]["best_affine_charge_fit_residual"]>.01
# Discrete polar transport of real eigenspace frames with closed strain loop.
loops=[]
for eps in [.03,.08,.15]:
    Fs=[]
    for u in np.linspace(0,2*np.pi,241):
        w,U,_,_=stiffness(nn(eps*(np.cos(u)*S1+np.sin(u)*S2)))
        assert w[3]>w[2]
        Fs.append(U)
    data=[]
    for col in [slice(0,3),slice(3,5)]:
        H=np.eye(len(range(*col.indices(5))))
        for a,b in zip(Fs[:-1],Fs[1:]):
            x,_,y=svd(b[:,col].T@a[:,col]);H=(x@y)@H
        x,_,y=svd(Fs[0][:,col].T@Fs[-1][:,col]);H=x@y@H
        assert np.linalg.norm(H.T@H-np.eye(len(H)))<1e-10
        data.append(dict(matrix=H.tolist(),determinant=float(np.linalg.det(H)),deviation=float(np.linalg.norm(H-np.eye(len(H))))))
    loops.append(dict(strain=eps,blocks=data))
out=dict(tetrahedron=w0.tolist(),max_hessian_fd_error=float(max(fd)),strains=rows,real_kato_loops=loops)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
