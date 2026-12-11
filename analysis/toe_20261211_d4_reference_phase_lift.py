#!/usr/bin/env python3
"""Lift the eight-frame D4 Pauli-label repair to logical Hilbert isometries.
Abstract CSS toric action and specified honest S3 qubit representation;
not a physical GKP metaplectic phase, locality or fault-tolerance proof.
"""
import numpy as np,itertools as it
from toe_20261211_d4_reference_frame_repair import M,W,R,Ra,P,f,g,h,mult,e,n
basis=np.array(list(it.product(range(2),repeat=6)));lk={tuple(v):i for i,v in enumerate(basis)}
def pauli(x,z):
 out=np.zeros((64,64),complex)
 for k,v in enumerate(basis):out[lk[tuple(v^x)],k]=(1j)**int(x@z)*(-1)**int(z@v)
 return out
P1=pauli(f[0],P@g[0]%2);P2=pauli(f[1],P@g[1]%2);P3=1j*P1@P2
Ps=[P1,P2,P3];X=np.array([[0,1],[1,0]],complex);Z=np.diag([1,-1]);Y=1j*X@Z;I2=np.eye(2)
C=-(I2+1j*(X+Y+Z))/2;T=(X-Z)/np.sqrt(2)
assert np.allclose(C@C@C,I2) and np.allclose(T@T,I2) and np.allclose(T@C@T,C.conj().T)
D={};Psmall=[X,Z,Y]
for k in range(3):
 for t in range(2):
  u=np.linalg.matrix_power(C,k)@np.linalg.matrix_power(T,t)
  perm=tuple(int(np.argmax([abs(np.trace(y@u@x@u.conj().T)) for y in Psmall])) for x in Psmall)
  D[perm]=u
assert len(D)==6
U=[]
for k in range(n):
 u=np.zeros((64,64))
 for j,v in enumerate(basis):u[lk[tuple(W[k]@v%2)],j]=1
 U.append(u)
for k,l in it.product(range(n),repeat=2):
 assert np.allclose(D[tuple(Ra[k])]@D[tuple(Ra[l])],D[tuple(Ra[mult[k,l]])])
 # U_M is an exact representation because W is; check composition as permutations.
 assert np.array_equal(np.argmax(U[k],axis=0)[np.argmax(U[l],axis=0)],np.argmax(U[mult[k,l]],axis=0))
for k in h:
 for j,p in enumerate(Ps):assert np.allclose(U[k]@p@U[k].T,Ps[Ra[k,j]])
gen=next(k for k in h if np.array_equal(np.linalg.matrix_power(U[k],6),np.eye(64)) and not np.array_equal(np.linalg.matrix_power(U[k],3),np.eye(64)) and not np.array_equal(np.linalg.matrix_power(U[k],2),np.eye(64)))
power={e:0};k=e
for j in range(1,6):k=mult[k,gen];power[k]=j
assert set(power)==set(h)
zval,zvec=np.linalg.eigh(P2);maps=[np.stack([z,P1@z],axis=1) for z in zvec[:,zval>.5].T]
assert len(maps)==32
ranks=[];V=None
for ch in range(6):
 def chi(k):return np.exp(2j*np.pi*ch*power[k]/6)
 vs=[sum(U[k]@v@D[tuple(Ra[k])].conj().T*chi(k).conjugate() for k in h)/len(h) for v in maps]
 rank=np.linalg.matrix_rank(np.stack([v.flatten() for v in vs]),tol=1e-8)
 ranks.append(rank)
 if rank and ch==2:
  V=next(v for v in vs if np.linalg.norm(v)>1e-8);V/=np.sqrt(np.trace(V.conj().T@V).real/2)
assert ranks==[0,6,10,0,10,6] and V is not None
print('Pauli-intertwiner multiplicities by Z6 character:',ranks)
chi=lambda k:np.exp(2j*np.pi*2*power[k]/6)
assert np.allclose(V.conj().T@V,I2) and np.allclose(P1@V,V@X) and np.allclose(P2@V,V@Z)
assert all(np.allclose(U[k]@V,chi(k)*V@D[tuple(Ra[k])]) for k in h)
Vframes=[];cosets=[];reps=[]
for k in range(n):
 if any(k in c for c in cosets):continue
 reps.append(k);cosets.append(set(mult[k,list(h)]));Vframes.append(U[k]@V@D[tuple(Ra[k])].conj().T)
assert len(cosets)==8
# Source reference transforms by Ind_H^G chi, target reference by permutation.
# E maps psi tensor |i> to V_i psi tensor |i>.
err=0;Q=[]
for k in range(n):
 q=np.zeros((8,8),complex)
 for i,r in enumerate(reps):
  gr=mult[k,r];j=next(j for j,c in enumerate(cosets) if gr in c);hh=next(t for t in h if mult[reps[j],t]==gr)
  q[j,i]=chi(hh)
  err=max(err,np.max(abs(U[k]@Vframes[i]-chi(hh)*Vframes[j]@D[tuple(Ra[k])])))
 Q.append(q)
assert err<1e-12
for k,l in it.product(range(n),repeat=2):assert np.allclose(Q[k]@Q[l],Q[mult[k,l]])
print('384 phase-corrected isometry covariance equations, max residual',err)
print('PASS: logical Hilbert-space isometry with monomial eight-state source reference')
