#!/usr/bin/env python3
"""Higher bracket obstruction on finite lattice; exact cyclic Jacobiator rank.
A two-term contractible L-infinity completion exists but removes all H0
gauge parameters. Alternative exact matrix Lie group and its nonholonomic
local subspace; not nonlinear gravitational Dirac closure.
"""
import numpy as np
import itertools as it
import sympy as s
def der(n,imp):
 I=np.eye(n,dtype=np.int64);T=np.roll(I,-1,axis=1).T;L=2*I-T-T.T
 return (T-I)@(1920*I+80*L+9*L@L) if imp else T-I
def b(D,x,y):return x*(D@y)-y*(D@x)
def J(D,x,y,z):return b(D,x,b(D,y,z))+b(D,y,b(D,z,x))+b(D,z,b(D,x,y))
def rankmod(A,p=1009):
 A=np.array(A,dtype=np.int64)%p;r=0
 for i in range(A.shape[1]):
  j=next((j for j in range(r,len(A)) if A[j,i]),None)
  if j is None:continue
  A[[r,j]]=A[[j,r]];A[r]=A[r]*pow(int(A[r,i]),-1,p)%p
  for j in range(r+1,len(A)):A[j]=(A[j]-A[j,i]*A[r])%p
  r+=1
 return r
for n in [5,7,9,11,13,17,31,63]:
 for imp in [False,True]:
  D=der(n,imp);E=np.eye(n,dtype=np.int64);v=J(D,*E[:3])
  cols=np.array([np.roll(v,i) for i in range(n)]).T
  assert rankmod(cols)==n
  print('N',n,'improved',imp,'translated Jacobiators span',n)
# L_infinity identity l1 l3 = +/- Jacobiator forces image l1=all V0
# whenever translated Jacobiators span V0. Hence H0=0. This is exact
# for tested N, and for ordinary forward difference all N>=4.
# Explicit contractible completion: l1=id, l2 on degree0 and mixed=b,
# l3=J (sign according to convention). Coherence is universal
# Nijenhuis-Richardson [b,[b,b]]=0. Verify alternating 4-bracket identity.
for n in [5,7]:
 D=der(n,True);E=np.eye(n,dtype=np.int64)
 # work mod p to avoid overflow in nested brackets
 p=1009;D%=p
 def bb(a,c):return b(D,a,c)%p
 def jj(a,c,d):return (bb(a,bb(c,d))+bb(c,bb(d,a))+bb(d,bb(a,c)))%p
 for ids in it.combinations(range(n),4):
  v=[E[i] for i in ids];left=np.zeros(n,dtype=np.int64);right=left.copy()
  for i in range(4):
   others=[v[j] for j in range(4) if j!=i]
   left+=(-1)**i*bb(v[i],jj(*others))
  for i,j in it.combinations(range(4),2):
   other=[v[k] for k in range(4) if k not in [i,j]]
   right+=(-1)**(i+j-1)*jj(bb(v[i],v[j]),*other)
  assert not np.any((left-right)%p)
print('PASS contractible Jacobi homotopy coherence (mod 1009), no physical H0')
# Exact alternative: full row-sum-zero algebra has local directed
# differences Eij-Eii. Along directed path i->j->k, commutator
# [Aij,Ajk]=Aik-Aij. Strongly connected local graph generates all.
for n in [5,7]:
 E=np.eye(n,dtype=np.int64)
 def A(i,j):return np.outer(E[i],E[j]-E[i])
 for i,j,k in it.permutations(range(n),3):assert np.array_equal(A(i,j)@A(j,k)-A(j,k)@A(i,j),A(i,k)-A(i,j))
# Volume-preserving orthogonal subgroup has Lie algebra so(N-1).
# Triangle circulations of complete graph give independent basis.
for n in [5,7,9]:
 E=np.eye(n,dtype=np.int64)
 def wedge(a,b):return np.outer(a,b)-np.outer(b,a)
 V=[wedge(E[i]-E[0],E[j]-E[0]) for i,j in it.combinations(range(1,n),2)]
 assert rankmod([v.flatten() for v in V])==(n-1)*(n-2)//2
 assert all(not np.any(v@np.ones(n,dtype=int)) for v in V)
 print('volume-preserving row-null Lie dimension',n,len(V))
print('PASS: nonholonomic local truncation or changed degree-zero space required')
