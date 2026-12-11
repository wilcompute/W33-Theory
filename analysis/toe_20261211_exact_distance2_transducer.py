#!/usr/bin/env python3
"""Exact algebraic distance-two D4 logical carrier and qutrit phase kickback.
Six logical toric coordinates only. Full unprotected reference distance1.
"""
import numpy as np,itertools as it
import sympy as s
from toe_20261211_d4_reference_phase_lift import U,D,Ra,P1,P2,pauli,h,power,Q,mult,n,basis,lk
I=s.I;r=1+s.sqrt(3)
entries={0:-r,15:1+I,53:I*r,58:-1+I,
4:-r,5:-1-I,10:-r,11:-1-I,48:-1+I,49:-I*r,62:-1+I,63:-I*r,
1:-1-I,14:r,52:1-I,59:-I*r}
v=s.zeros(64,1)
for j,a in entries.items():v[j]=a
def exact_pauli(M):
 return s.Matrix(M.shape[0],M.shape[1],lambda i,j:s.Integer(round(M[i,j].real))+I*s.Integer(round(M[i,j].imag)))
X=s.Matrix([[0,1],[1,0]]);Z=s.diag(1,-1);P=exact_pauli(P1);ZL=exact_pauli(P2)
V=v.row_join(P*v);simpl=lambda M:M.applyfunc(s.expand)
N=16*(3+s.sqrt(3))
assert simpl(V.conjugate().T*V-N*s.eye(2))==s.zeros(2)
assert simpl(P*V-V*X)==s.zeros(64,2) and simpl(ZL*V-V*Z)==s.zeros(64,2)
for k in h:
 d=D[tuple(Ra[k])]
 d=s.Matrix(2,2,lambda i,j:s.Rational(round(2*d[i,j].real),2)+I*s.Rational(round(2*d[i,j].imag),2))
 z=(-1+I*s.sqrt(3))/2;ck=s.expand(z**(power[k]%3))
 perm=np.argmax(U[k],axis=1);UV=V.extract(list(map(int,perm)),[0,1])
 assert simpl(UV-ck*V*d)==s.zeros(64,2)
print('exact 16-support carrier in Q(sqrt3,i), norm',N)
def compress(x,z):
 # Pauli action as signed permutation, exact algebra.
 t=s.zeros(64,2);phase=I**int(x@z)
 for k,b in enumerate(basis):
  j=lk[tuple(b^x)];sg=phase*(-1)**int(z@b)
  t[j,0]=sg*V[k,0];t[j,1]=sg*V[k,1]
 m=simpl(V.conjugate().T*t)
 return simpl(m-s.trace(m)/2*s.eye(2))
for i in range(6):
 for a,b in [(1,0),(0,1),(1,1)]:
  x=np.zeros(6,int);z=x.copy();x[i]=a;z[i]=b
  assert compress(x,z)==s.zeros(2)
fail=[]
for i,j in it.combinations(range(6),2):
 for a,b in it.product([(1,0),(0,1),(1,1)],repeat=2):
  x=np.zeros(6,int);z=x.copy();x[i],z[i]=a;x[j],z[j]=b
  m=compress(x,z)
  if m!=s.zeros(2):fail.append((i,j,a,b,m))
assert fail
print('all 18 weight1 Pauli errors detected exactly; weight2 failures',len(fail),'first',fail[0])
# Q = monomial induced character representation. Realize every Q using
# a 24-state permutation and one qutrit Fourier ancilla.
omega=np.exp(2j*np.pi/3);perms=[]
for q in Q:
 p=np.argmax(abs(q),axis=0)
 a=np.array([np.argmin(abs(q[p[i],i]-omega**np.arange(3))) for i in range(8)])
 assert np.allclose(q[p,np.arange(8)],omega**a)
 perms.append(np.array([3*p[i]+(j+a[i])%3 for i,j in it.product(range(8),range(3))]))
for g,k in it.product(range(n),repeat=2):assert np.array_equal(perms[g][perms[k]],perms[mult[g,k]])
anc=omega**(-np.arange(3))/np.sqrt(3)
J=np.kron(np.eye(8),anc[:,None])
for g,p in enumerate(perms):
 t=np.zeros_like(J);t[p]=J
 assert np.allclose(t,J@Q[g])
print('24-state permutation lift: all 2304 group products and 48 kickback maps verified')
# Mixed-prime Pauli automorphisms preserve 2- and 3-primary subgroups,
# hence a Clifford on qubit x qutrit cannot perform nontrivial
# cross-primary conditional translation. Kickback moves rather than
# removes the non-Clifford resource.
print('PASS exact distance2 logical carrier; qutrit reference kickback not free mixed-prime Clifford')
