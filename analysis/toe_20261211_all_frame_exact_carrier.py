#!/usr/bin/env python3
"""Exact all-eight-frame distance-two carrier, and numerical d>=3 search.
No reference-register protection; exact data-only error detection also
holds for coherent reference superpositions.
Coherent reference superpositions require common scalar compression
across frames as well as diagonal detection, tested separately.
"""
import numpy as np,itertools as it
import sympy as s
from scipy.optimize import least_squares
from toe_20261211_exact_distance2_transducer import exact_pauli, P,ZL,X,Z,I,r,U,D,Ra,h,power,pauli,basis,lk
from toe_20261211_d4_reference_phase_lift import reps,maps,chi,Vframes
# Four disjoint support blocks; reconstructed from numerical sparse search.
blocks=[
 ([2,13,21,26,32,47,55,56],[-2*I,(1+I)*r,-2*I,(1+I)*r,2,(1-I)*r,2,(1-I)*r]),
 ([18,19,28,29,38,39,40,41],[-2,(-1+I)*r,-2,(-1+I)*r,(-1-I)*r,2*I,(-1-I)*r,2*I]),
 ([4,5,10,11,48,49,62,63],[(1-I)*r,2,(1-I)*r,2,-2*I,(1+I)*r,-2*I,(1+I)*r]),
 ([3,12,20,27,33,46,54,57],[-(1+I)*r,2*I,-(1+I)*r,2*I,(-1+I)*r,-2,(-1+I)*r,-2])]
v=s.zeros(64,1)
for ids,vals in blocks:
 for i,a in zip(ids,vals):v[i]=a
V=v.row_join(P*v);N=64*(3+s.sqrt(3))
simpl=lambda M:M.applyfunc(s.expand)
assert simpl(V.conjugate().T*V-N*s.eye(2))==s.zeros(2)
assert simpl(P*V-V*X)==s.zeros(64,2) and simpl(ZL*V-V*Z)==s.zeros(64,2)
for k in h:
 d=D[tuple(Ra[k])]
 d=s.Matrix(2,2,lambda i,j:s.Rational(round(2*d[i,j].real),2)+I*s.Rational(round(2*d[i,j].imag),2))
 ck=s.expand(((-1+I*s.sqrt(3))/2)**(power[k]%3))
 assert simpl(V.extract(list(map(int,np.argmax(U[k],axis=1))),[0,1])-ck*V*d)==s.zeros(64,2)
# Transport each physical logical-coordinate error to base frame.
def comp(E):
 t=s.zeros(64,2)
 for j in range(64):
  i=int(np.argmax(abs(E[:,j])));sg=s.Integer(round(E[i,j].real))+I*s.Integer(round(E[i,j].imag))
  t[i,0]=sg*V[j,0];t[i,1]=sg*V[j,1]
 return simpl(V.conjugate().T*t)
errors=[]
for site in range(6):
 for x,z in [(1,0),(0,1),(1,1)]:
  a=np.zeros(6,int);b=a.copy();a[site]=x;b[site]=z;errors.append(pauli(a,b))
scalars=[]
for k in reps:
 row=[]
 for E in errors:
  m=comp(U[k].T@E@U[k]);assert simpl(m-s.trace(m)/2*s.eye(2))==s.zeros(2)
  row.append(s.expand(s.trace(m)/2))
 scalars.append(row)
print('exact all 144 single-site error/frame compressions scalar')
print('frame-independent scalar syndromes',sum(all(row[i]==scalars[0][i] for row in scalars) for i in range(18)),'of 18')
# Detect errors on full logical input+reference: block diagonal compression
# must have same scalar in every frame. Otherwise reference info leaks.
assert all(row==scalars[0] for row in scalars)
print('PASS exact data-coordinate error detection even on coherent reference superpositions')
# Weight2 failures on base frame, enough to certify distance=2.
fails=0
for i,j in it.combinations(range(6),2):
 for a,b in it.product([(1,0),(0,1),(1,1)],repeat=2):
  x=np.zeros(6,int);z=x.copy();x[i],z[i]=a;x[j],z[j]=b
  m=comp(pauli(x,z));fails+=int(simpl(m-s.trace(m)/2*s.eye(2))!=s.zeros(2))
assert fails
print('base weight2 failures',fails,'norm',N)
# Numerical distance-three search in the full ten-dimensional character space.
# A failed multistart optimization is NOT an impossibility certificate.
vs=[sum(U[k]@v@D[tuple(Ra[k])].conj().T*chi(k).conjugate() for k in h)/len(h) for v in maps]
uu,ss,_=np.linalg.svd(np.stack([v.flatten() for v in vs],axis=1),full_matrices=False)
F=uu[:,:10].T.reshape(10,64,2)*np.sqrt(2)
EE=list(errors)
for i,j in it.combinations(range(6),2):
 for a,b in it.product([(1,0),(0,1),(1,1)],repeat=2):
  x=np.zeros(6,int);z=x.copy();x[i],z[i]=a;x[j],z[j]=b;EE.append(pauli(x,z))
Xn=np.array(X,complex);Zn=np.array(Z,complex);Yn=1j*Xn@Zn
A=np.array([np.einsum('iua,uv,jvb,ba->ij',F.conj(),E,F,L,optimize=True)/2 for E in EE for L in [Xn,Yn,Zn]])
def fun(v):
 c=v[:10]+1j*v[10:];return np.r_[np.einsum('i,aij,j->a',c.conj(),A,c).real,np.vdot(c,c).real-1]
def jac(v):
 c=v[:10]+1j*v[10:];b=A@c;return np.vstack([2*np.hstack([b.real,b.imag]),2*v])
rng=np.random.default_rng(42);best=10
for _ in range(12):
 v=rng.normal(size=20);v/=np.linalg.norm(v);res=least_squares(fun,v,jac=jac,max_nfev=250,ftol=1e-10,xtol=1e-10,gtol=1e-10)
 best=min(best,np.linalg.norm(fun(res.x)))
print('distance3 numerical search residual',best,'not no-go')
print('PASS all-frame exact coherent data detection; reference protection separately required')
