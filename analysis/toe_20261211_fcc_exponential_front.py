#!/usr/bin/env python3
"""Positive FCC incidence quantum walk: directional exponential cone and FFT control.
Analytic proof: ||Im H(k+i lambda n)|| = sqrt(sum_(r>0) c_r sinh^2(lambda n.r)).
Conjugation by position exponential therefore bounds the infinite-lattice
propagator by exp[-lambda(n.x-v_lambda*t)], v_lambda -> 1 by the second moment.
This is a free Hamiltonian, not a many-body interacting universal speed theorem.
FFT control on periodic torus; its radial tails are numerical, not the
directional infinite-lattice inequality itself. Internal channel positions
are assigned to their indexed cells.
"""
import numpy as np,itertools as it
I=np.eye(3,dtype=int)
r=np.array([s*I[i]+t*I[j] for i,j in it.combinations(range(3),2) for s,t in it.product([-1,1],repeat=2)]+[2*s*v for v in I for s in [-1,1]]+[np.array(v)*2 for v in it.product([-1,1],repeat=3)])
w=np.array([256]*12+[40]*6+[1]*8)/1200
ids=[i for i,v in enumerate(r) if tuple(v)>tuple(-v)];r=r[ids];w=w[ids]
assert np.allclose(np.einsum('i,ij,ik->jk',w,r,r),I)
for n in [np.array([1,0,0]),np.array([1,1,0])/np.sqrt(2),np.ones(3)/np.sqrt(3)]:
 vals=[(l,np.sqrt(np.dot(w,np.sinh(l*r@n)**2))/l) for l in [.01,.1,.25,.5]]
 assert 1<=vals[0][1]<1.00003
 print('direction',n,vals)
N=64;B=np.array([[1,0,0],[-1,1,1],[0,-1,1]]);a=np.rint(np.linalg.solve(B,r.T)).astype(int).T;assert np.array_equal((B@a.T).T,r)
q=2*np.pi*np.fft.fftfreq(N);th=np.array(np.meshgrid(q,q,q,indexing='ij'));phase=np.einsum('ia,axyz->ixyz',a,th)
d=np.sqrt(w)[:,None,None,None]*(np.exp(1j*phase)-1);K=np.sum(abs(d)**2,axis=0);E=np.sqrt(K)
x=np.fft.fftfreq(N)*N;xyz=np.array(np.meshgrid(x,x,x,indexing='ij'));pos=np.einsum('ia,axyz->ixyz',B,xyz);rad=np.sqrt(np.sum(pos**2,axis=0))
tails=[]
for t in [4,8,12,16]:
 wave=np.fft.ifftn(np.cos(E*t));P=abs(wave)**2;s=np.where(E>1e-10,np.sin(E*t)/np.maximum(E,1e-10),t)
 for di in d:P+=abs(np.fft.ifftn(-1j*di*s))**2
 assert abs(P.sum()-1)<1e-12
 tails.append(P[rad>1.5*t].sum())
 print('t',t,'radial tail 1.25c',P[rad>1.25*t].sum(),'1.5c',tails[-1],'axis 1.5c',P[pos[0]>=1.5*t].sum(),'rms/t',np.sqrt((rad**2*P).sum())/t)
assert all(a>b for a,b in zip(tails,tails[1:])) and tails[-1]<1e-9
assert np.isclose(4*2*w.sum(),166/15)
print('QFI of vertex probe',4*2*w.sum())
