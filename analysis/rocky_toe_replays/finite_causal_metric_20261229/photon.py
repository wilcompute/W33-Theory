#!/usr/bin/env python3
"""Continuous-time compact gauge excursion bound and wrapped Gaussian quantum control."""
import numpy as np
from itertools import permutations, product
from scipy.sparse import coo_matrix, csr_matrix, diags
from scipy.sparse.linalg import eigsh
import json
pi=np.pi
def build(L):
    V=L**3
    ts=list(product(range(L),repeat=3)); ix={x:i for i,x in enumerate(ts)}
    bits=lambda a: np.array([(a>>i)&1 for i in range(3)])
    ab=[(a,b) for a in range(1,8) for b in range(1,8) if a&b==0]
    assert len(ab)==12
    triix={(x,a,b):12*ix[x]+j for x in ts for j,(a,b) in enumerate(ab)}
    nxt=lambda x,a:tuple((np.array(x)+bits(a))%L)
    e=lambda x,a:7*ix[x]+a-1
    rr=[]; cc=[]; vv=[]
    for (x,a,b),p in triix.items():
        for c,v in [(e(x,a),1),(e(nxt(x,a),b),1),(e(x,a|b),-1)]:
            rr.append(p);cc.append(c);vv.append(v)
    C=csr_matrix((vv,(rr,cc)),shape=(12*V,7*V))
    rr=[]; cc=[]; vv=[]
    for i,x in enumerate(ts):
        for j,(a,b,c) in enumerate(permutations([1,2,4])):
            for k,v in [(triix[nxt(x,a),b,c],1),(triix[x,a|b,c],-1),
                        (triix[x,a,b|c],1),(triix[x,a,b],-1)]:
                rr.append(6*i+j);cc.append(k);vv.append(v)
    D=csr_matrix((vv,(rr,cc)),shape=(6*V,12*V))
    assert (D@C).nnz==0
    assert np.all(np.sum(abs(D),axis=0)==2)
    m=np.asarray(np.sum(abs(C),axis=0)).ravel()
    assert list(m[:7])==[6,6,4,6,4,4,6]
    return C,D
def symbol(L):
    ab=[(a,b) for a in range(1,8) for b in range(1,8) if a&b==0]
    ds=np.array([[(a>>j)&1 for j in range(3)] for a in range(1,8)])
    q=np.array(list(product(range(L),repeat=3)))*2*pi/L
    C=np.zeros((len(q),12,7),complex)
    for j,(a,b) in enumerate(ab):
        C[:,j,a-1]=1
        C[:,j,b-1]=np.exp(1j*(q@ds[a-1]))
        C[:,j,(a|b)-1]=-1
    v=np.linalg.eigvalsh(C.conj().transpose(0,2,1)@C)
    return dict(L=L,lambda_max=float(v.max()),positive_rank=int((v>1e-8).sum()),
                harmonic_upper_per_cell=float(np.sqrt(np.maximum(v,0)).sum()/2/L**3))
def principal(B):return (B+pi)%(2*pi)-pi
def F(B):
    n=np.floor(B/(2*pi));r=B-2*pi*n
    return 4*n+2*(1-np.cos(r/2))
def monint(B0,B1,D):
    # Integrate the integer branch-charge |q| exactly; each principal face
    # is affine except at the angular branch crossings.
    diff=B1-B0
    times=[0.,1.]
    for b,d in zip(B0,diff):
        if abs(d)<1e-14:continue
        low,high=sorted([b,b+d])
        for k in range(int(np.floor((low-pi)/(2*pi)))+1,int(np.ceil((high-pi)/(2*pi)))):
            t=(pi+2*pi*k-b)/d
            if 0<t<1:times.append(t)
    times=np.unique(times)
    mid=.5*(times[:-1]+times[1:])
    q=np.round((D@principal(B0[:,None]+diff[:,None]*mid))/(2*pi))
    return float(np.dot(abs(q).sum(axis=0),np.diff(times)))
def action(paths,C,D,U,K,a,f=.5,Lambda=18):
    B=paths@C.T
    delta=np.diff(paths,axis=0);dB=np.diff(B,axis=0)
    kin=float(np.sum(delta**2)/(2*U*a))
    Vd=float(K*a*np.sum(1-np.cos(B[:-1])))
    Vc=float(K*a*np.sum(1-np.cos(B[:-1]+dB/2)*np.sinc(dB/(2*pi))))
    tv=float(abs(np.diff(F(B),axis=0)).sum())
    mon=a*sum(monint(b,c,D) for b,c in zip(B,B[1:]))
    lower=(7/4)*f*K*mon+2*np.sqrt((1-f)*K/(U*Lambda))*tv
    c=U*K*Lambda*a*a/3; eta=(c+np.sqrt(c*c+4*c))/2
    assert lower<=kin+Vc+1e-8
    assert kin+Vc<=(1+eta)*(kin+Vd)+1e-8
    return dict(discrete=kin+Vd,continuous=kin+Vc,bound=lower,
        ratio_bound=lower/(kin+Vc),ratio_interpolation=(kin+Vc)/(kin+Vd),eta=eta,
        absolute_monopole_duration=mon,weighted_face_variation=tv)
def tetra(U,K,N=10,M=48):
    # In the single tetrahedral sphere choose triangle cycles 012,013,023.
    # Link order 01,02,03,12,13,23.  Fourth triangle 123 = c0-c1+c2.
    C=np.array([[1,-1,0,1,0,0],[1,0,-1,0,1,0],[0,1,-1,0,0,1]])
    c4=np.array([1,-1,1])
    g=C@C.T
    v=np.array(list(product(range(-N,N+1),repeat=3)))
    n=len(v); idx=np.arange(n).reshape([2*N+1]*3)
    H=diags(U*.5*np.einsum('bi,ij,bj->b',v,g,v)+4*K).tocsr()
    shifts=np.vstack([np.eye(3,dtype=int),c4])
    for sh in shifts:
        base=tuple(slice(max(-s,0),min(2*N+1-s,2*N+1)) for s in sh)
        target=tuple(slice(max(s,0),min(2*N+1+s,2*N+1)) for s in sh)
        a,b=idx[base].ravel(),idx[target].ravel()
        h=coo_matrix((np.full(len(a),-K/2),(a,b)),shape=(n,n)).tocsr()
        H=H+h+h.T
    E,psi=eigsh(H,k=1,which='SA',tol=1e-10,v0=np.ones(n));E=float(E[0]);psi=psi[:,0]
    # Haar-normalized coordinate density on a phase grid by FFT (no wrap alias).
    coeff=np.zeros([M]*3,complex)
    coeff[tuple(v.T%M)]=psi
    prob=abs(np.fft.fftn(coeff))**2/M**3
    assert abs(prob.sum()-1)<1e-9
    p=np.array(list(product(range(M),repeat=3))).reshape(M,M,M,3)*2*pi/M
    faces=np.concatenate([p,(p@c4)[...,None]],axis=-1)
    # D3 relation is triangle0 - triangle1 + triangle2 - triangle3 = 0 on lifts.
    charge=np.round((principal(faces)@np.array([1,-1,1,-1]))/(2*pi))
    qmean=float((prob*abs(charge)).sum())
    V=float((prob*(1-np.cos(faces)).sum(axis=-1)).sum())
    evals=np.linalg.eigvalsh((np.vstack([np.eye(3),c4])@C).T@(np.vstack([np.eye(3),c4])@C))
    upper=float(np.sqrt(U*K)*.5*np.sqrt(np.maximum(evals,0)).sum())
    assert E<=upper+1e-7
    assert E>=K*V-1e-7
    assert V>=(7/2)*qmean-1e-7
    return dict(U=U,K=K,N=N,M=M,E=E,upper_harmonic=upper,mean_absolute_charge=qmean,
                mean_charge_bound=E/(3.5*K),magnetic_expectation=V)
rng=np.random.default_rng(20261229)
C,D=build(3)
th=rng.uniform(-pi,pi,(2000,C.shape[1]))
B=th@C.T
q=np.round((D@principal(B).T)/(2*pi))
V=(1-np.cos(B)).sum(axis=1)
charge=abs(q).sum(axis=0)
assert np.min(V-1.75*charge)>=-1e-10
# controls deliberately include both genuine winding and nondifferentiable
# polygon motion; the action result is deterministic, not a probability estimate.
controls=[]
for a in [.5,.1,.02,.005]:
    for j in range(4):
        paths=np.vstack([np.zeros(C.shape[1]),np.cumsum(rng.normal(0,1.4,(5,C.shape[1])),axis=0)])
        controls.append(action(paths,C,D,1,3,a))
# Exact one-edge kink profile for the actual native lattice, degree 4 or 6.
kinks=[]
for e in [0,2]:
    m=int(abs(C[:,e]).sum()); K=2;U=1;omega=np.sqrt(U*K*m)
    tau=np.linspace(-12/omega,12/omega,241)
    theta=np.zeros((len(tau),C.shape[1]))
    theta[:,e]=4*np.arctan(np.exp(tau*omega))
    c=action(theta,C,D,U,K,float(tau[1]-tau[0]))
    c.update(degree=m,optimal_single_link_action=8*np.sqrt(m*K/U))
    kinks.append(c)
r=dict(native={"shape":list(C.shape),"tetrahedra":D.shape[0],"links_degree_first_cell":[6,6,4,6,4,4,6],
    "minimum_random_static_margin":float(np.min(V-1.75*charge)),
    "max_charge":float(abs(q).max()),"random_static_configurations":len(th),
    "symbols":[symbol(L) for L in [4,8,16,32]],"action_controls":controls,"kinks":kinks},
    tetra_spectrum=[tetra(1,K,N=9,M=48) for K in [.3,1,3,10,30]],
    scope="Deterministic lifted path and volume-uniform ground-state defect bounds. No Brownian contour or Wilson perimeter theorem.")
print(json.dumps(r,indent=2))

