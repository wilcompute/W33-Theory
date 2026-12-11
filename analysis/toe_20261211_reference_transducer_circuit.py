#!/usr/bin/env python3
"""Executable coherent logical interface from prior phase-lift certificate.
Gate library: prefix-controlled Ry/phase, controlled Pauli, conditional
single-qubit unitary and controlled CNOT. Counts are in this library,
not optimized hardware/T counts. No fault-tolerant physical implementation.
"""
import numpy as np,itertools as it
from collections import Counter
from toe_20261211_d4_reference_phase_lift import V,Vframes,reps,U,D,Ra,W,P1,P2,basis,lk,pauli
N=6
z=V[:,0];p=abs(z)**2
# State preparation via binary probability tree, with conditional phase at leaves.
# Gate acts on next qubit, conditioned on already prepared prefix.
ops=[];state=np.zeros(64,complex);state[0]=1
for j in range(N):
 for pref in range(2**j):
  size=2**(N-j);lo=pref*size;mid=lo+size//2;hi=lo+size
  a=p[lo:mid].sum();b=p[mid:hi].sum()
  if a+b<1e-14 or b<1e-14:continue
  ang=2*np.arctan2(np.sqrt(b),np.sqrt(a));ops.append(('Ry',j,pref,ang))
  t=state[lo:mid].copy();u=state[mid:hi].copy()
  state[lo:mid]=np.cos(ang/2)*t-np.sin(ang/2)*u
  state[mid:hi]=np.sin(ang/2)*t+np.cos(ang/2)*u
for i,a in enumerate(z):
 if abs(a)>1e-8 and abs(np.angle(a))>1e-12:
  ops.append(('phase',i,np.angle(a)));state[i]*=np.exp(1j*np.angle(a))
assert np.allclose(state,z)
print('base |0_L> support',np.count_nonzero(abs(z)>1e-8),'Ry by prefix controls',Counter(j for typ,j,*_ in ops if typ=='Ry'),'leaf phase gates',sum(t[0]=='phase' for t in ops))
# The actual coherent transfer: c-P1 followed by H c-P2 H on input.
# Tensor ordering input data qubit, six logical toric qubits.
I=np.eye(64);HH=np.kron(np.array([[1,1],[1,-1]])/np.sqrt(2),I)
def cp(P):
 a=np.zeros((128,128),complex);a[:64,:64]=I;a[64:,64:]=P;return a
transfer=HH@cp(P2)@HH@cp(P1)
# For U_i, synthesize binary linear permutation W_i with row-add CNOTs.
def cnots(m):
 a=m.copy();g=[]
 for i in range(N):
  j=next(j for j in range(i,N) if a[j,i])
  if j!=i:
   for c,t in [(j,i),(i,j),(j,i)]:a[t]^=a[c];g.append((c,t))
  for j in range(N):
   if j!=i and a[j,i]:a[j]^=a[i];g.append((i,j))
 assert np.array_equal(a,np.eye(N,dtype=int))
 return g[::-1]
err=0;cnt=[]
for i,r in enumerate(reps):
 gates=cnots(W[r]);cnt.append(len(gates));pmap=np.arange(64)
 for c,t in gates:
  a=basis[pmap].copy();a[:,t]^=a[:,c];pmap=np.array([lk[tuple(v)] for v in a])
 assert np.array_equal(pmap,np.argmax(U[r],axis=0))
 for b in range(2):
  input=np.eye(2)[:,b];out=transfer@np.kron(D[tuple(Ra[r])].conj().T@input,state)
  assert np.linalg.norm(out[64:])<1e-12
  target=np.zeros(64,complex);target[pmap]=out[:64]
  err=max(err,np.max(abs(target-Vframes[i][:,b])))
assert err<1e-12
print('frame controlled linear-network CNOT counts',cnt,'total conditional CNOT',sum(cnt),'eight conditional input 2x2 gates (identity may be omitted)')
print('16 basis input/frame circuit residual',err)
# Pauli detection test, distance of the base two-dimensional abstract code.
# These are six logical toric qubits, not the underlying physical toric qubits.
bad=[]
for q in range(N):
 for x,z0 in [(1,0),(0,1),(1,1)]:
  xx=np.zeros(N,int);zz=xx.copy();xx[q]=x;zz[q]=z0
  m=V.conj().T@pauli(xx,zz)@V
  res=np.linalg.norm(m-np.trace(m)/2*np.eye(2))
  if res>1e-10:bad.append((q,x,z0,res))
print('undetectable single-site Pauli errors in base logical carrier',bad)
if not bad:
 for i,j in it.combinations(range(N),2):
  for p,q in it.product([(1,0),(0,1),(1,1)],repeat=2):
   x=np.zeros(N,int);z0=x.copy();x[i],z0[i]=p;x[j],z0[j]=q
   m=V.conj().T@pauli(x,z0)@V
   if np.linalg.norm(m-np.trace(m)/2*np.eye(2))>1e-10:bad.append((i,j,p,q))
 print('undetectable weight-two errors',len(bad))
# Complete reference+data isometry has distance one under logical-reference
# noise: Z on any reference bit is an undetected encoded logical operation.
print('full unprotected reference interface distance 1; logical-only model')
print('PASS coherent circuit in specified controlled-gate library')
