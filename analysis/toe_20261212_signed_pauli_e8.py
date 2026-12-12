"""Signed E8 Eisenstein fixed algebra -> native W33 Pauli bracket, plus full Z3 grading.
Uses integral Chevalley basis and exact Eisenstein phases, no numerical fitting."""
import json
from itertools import product
from collections import Counter,defaultdict
import numpy as np
import sympy as sp
from toe_20261212_vogel_ladder import root_system

def run():
 G,L,R=root_system(8,'E');I=np.eye(8,dtype=np.int64)
 C=-np.array(sp.Matrix(L).inv(),dtype=np.int64)@L.T
 rho=np.linalg.matrix_power(C,10);assert np.array_equal(rho.T@L@rho,L)
 ix={tuple(r):i for i,r in enumerate(R)}
 f=[ix[tuple(rho@r)] for r in R];orbs=[];rem=set(range(240))
 while rem:
  i=min(rem);o=[i,f[i],f[f[i]]];assert len(set(o))==3 and f[o[-1]]==i
  orbs.append(o);rem-=set(o)
 owner={i:j for j,o in enumerate(orbs) for i in o}
 # Quotient Z^8/(I-rho)Z^8 = F3^4, left nullspace mod3.
 H=(I-rho)%3;basis=[]
 for z in product(range(3),repeat=8):
  if not any(z):continue
  if np.any(np.array(z)@H%3):continue
  if tuple(z) not in {tuple(sum((c*np.array(b) for c,b in zip(cs,basis)),np.zeros(8,int))%3) for cs in product(range(3),repeat=len(basis))}:basis.append(z)
  if len(basis)==4:break
 P=np.array(basis);assert len(basis)==4
 reps=R[[o[0] for o in orbs]]
 labels=[tuple(P@a%3) for a in reps];assert len(set(labels))==80 and all(any(v) for v in labels)
 li={v:i for i,v in enumerate(labels)}
 # symplectic form on quotient from rho-rho².
 O=G@(rho-rho@rho)%3
 # solve J from a right inverse of P
 cols=next(c for c in __import__('itertools').combinations(range(8),4) if int(sp.Matrix(P[:,c]).det())%3)
 inv=np.array(sp.Matrix(P[:,cols]).inv_mod(3),int);T=np.zeros((8,4),int);T[list(cols)]=inv
 J=T.T@O@T%3;assert np.array_equal(P.T@J@P%3,O) and int(sp.Matrix(J).det())%3
 # fixed sums: signs from genuine Chevalley cocycle, no support-only claim.
 def eps(a,b):return 1-2*int(a@L@b%2)
 coeff={};eq=[];census=Counter()
 for i,j in product(range(80),repeat=2):
  z=defaultdict(int);h=np.zeros(8,int)
  for a,b in product(orbs[i],orbs[j]):
   u,v=R[a],R[b];w=tuple(u+v)
   if not any(w):h-=u
   elif w in ix:z[ix[w]]+=eps(u,v)
  z={k:v for k,v in z.items() if v};assert not h.any()
  v,w=np.array(labels[i]),np.array(labels[j]);om=int(v@J@w%3)
  if om==0:assert not z;continue
  k=li[tuple((v+w)%3)];assert set(z)==set(orbs[k]) and len(set(z.values()))==1
  s=next(iter(z.values()));assert abs(s)==1
  e=1 if om==1 else -1
  coeff[i,j]=(k,s);census[s*e]+=1
  eq.append(((1<<i)^(1<<j)^(1<<k),int(s!=e)))
 # GF2 gauge solver, 80 unknown signs; exact consistency.
 piv={}
 for row,b in eq:
  while row:
   p=row.bit_length()-1
   if p not in piv:piv[p]=(row,b);break
   v,c=piv[p];row^=v;b^=c
  else:assert b==0
 x=0
 for p,(row,b) in sorted(piv.items()):
  if ((row&x).bit_count()%2)^b:x|=1<<p
 signs=[(-1)**(x>>i&1) for i in range(80)]
 for (i,j),(k,s) in coeff.items():
  om=int(np.array(labels[i])@J@np.array(labels[j])%3)
  assert signs[i]*signs[j]*signs[k]*s==(1 if om==1 else -1)
 # full lift: Cartan eigenvalues rho are omega and omega^2, 4 each;
 # root orbit Fourier vectors each have one state at every grade.
 # verify equivariance of actual bracket on every root pair, Cartan-root.
 rr=0
 for i,j in product(range(240),repeat=2):
  u,v=R[i],R[j];w=tuple(u+v)
  if w in ix:
   assert eps(u,v)==eps(rho@u,rho@v) and f[ix[w]]==ix[tuple(rho@(u+v))];rr+=1
  assert int(u@G@v)==int((rho@u)@G@(rho@v))
 assert np.array_equal(rho@rho+rho+I,0*I)
 # induced A8 action on grade +/- root modes + Cartan, calculate
 # Killing trace using E8 root bracket and orbit sums directly.
 # trace on fixed algebra computed from signed Pauli (=-54 paired).
 # total E8 Killing of orbit sums opposite is -3*60=-180.
 # grade traces by Fourier projection tr(P_g adX adY); use trace of rho^k
 # on full basis, computing a representative opposite pair per orbit.
 W=[(0,)*8]*8+list(map(tuple,R))
 def ad(a,b):
  if a<8 and b<8:return []
  if a<8:
   q=int(G[a]@R[b-8]);return [(b,q)] if q else []
  if b<8:return [(k,-v) for k,v in ad(b,a)]
  u,v=R[a-8],R[b-8];z=tuple(u+v)
  if not any(z):return [(k,-int(t)) for k,t in enumerate(u) if t]
  return [(8+ix[z],eps(u,v))] if z in ix else []
 def orbit_ad(o):
  out=[]
  for j in range(248):
   c=defaultdict(int)
   for a in o:
    for k,v in ad(a+8,j):c[k]+=v
   out.append(c)
  return out
 def trace_rot(X,Y,power):
  r=np.linalg.matrix_power(rho,power);ans=0
  for i in range(248):
   for j,a in Y[i].items():
    for k,b in X[j].items():
     if k<8 and i<8:ans+=a*b*int(r[i,k])
     elif k>=8 and i>=8 and ix[tuple(r@R[k-8])]==i-8:ans+=a*b
  return ans
 tests=[]
 for i,o in enumerate(orbs):
  j=owner[ix[tuple(-R[o[0]])]]
  X,Y=orbit_ad(o),orbit_ad(orbs[j])
  t=[trace_rot(X,Y,p) for p in range(3)]
  assert t==[-180,9,9],(i,t)
  tests.append(t)
 # projected traces fixed=-54, each nonzero grade=-63.
 assert (tests[0][0]+2*tests[0][1])//3==-54
 assert (tests[0][0]-tests[0][1])//3==-63
 return dict(quotient_projection=P.tolist(),quotient_symplectic=J.tolist(),
  gauge_rank=len(piv),gauge_free_signs=80-len(piv),ordered_nonzero_brackets=len(coeff),ordered_brackets=6400,sign_ratio_census=dict(census),
  signed_orbit_dictionary=[dict(label=list(v),root_coordinates=R[o].tolist(),sign=s) for v,o,s in zip(labels,orbs,signs)],
  root_equivariance_pairs=rr,grade_dimensions=[80,84,84],Killing_trace_rotated=tests[0],
  Killing_restrictions=[-54,-63,-63],embedding_index_ratio='10/3',scope='exact signed fixed-algebra identification over C, with chosen Coxeter lift and quotient basis; not uniqueness or dynamical derivation of E8')
if __name__=='__main__':print(json.dumps(run(),indent=2,default=int))
