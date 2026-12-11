#!/usr/bin/env python3
"""Gauge-covariant high-order FCC directional incidence and quantum ring.
Uniform tagged-coordinate speed bound under arbitrary dynamical links;
not full many-body signal bound or overlap/chiral QFT.
"""
import numpy as np,itertools as it
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,expm_multiply
import sympy as s
p=s.symbols('p',real=True);f=2*s.sin(p)*(1+s.sin(p)**2/6+3*s.sin(p)**4/40)
# sin polynomial: f(p)=75/32 sin p -25/192 sin3p +3/320 sin5p.
coef=[s.Rational(75,32),-s.Rational(25,192),s.Rational(3,320)]
assert s.trigsimp(s.expand_trig(f-sum(c*s.sin(j*p) for c,j in zip(coef,[1,3,5]))))==0
# Directional FCC staggered incidence D_r=F(k.r)/2 is f(p)/2 with p=k.r/2.
# With unitary covariant half-step shift S_r, D_r=f(arg S_r)/2;
# ||d_n D_r||<=|n.r|/2 by functional calculus, independent of link state.
# Stacking all six gives <=1 even if shifts of different r do not commute.
I=np.eye(3);R=np.array([I[i]+e*I[j] for i,j in it.combinations(range(3),2) for e in [-1,1]])
assert np.array_equal(R.T@R,4*I)
rng=np.random.default_rng(20261211);m=16
S=[]
for r in R:
 # unitary permutations with arbitrary link phases; noncommuting controls.
 P=np.eye(m)[:,rng.permutation(m)];S.append(P@np.diag(np.exp(2j*np.pi*rng.random(m))))
assert np.linalg.norm(S[0]@S[1]-S[1]@S[0])>1
for n in [I[0],I[1],np.ones(3)/np.sqrt(3),np.array([1,2,3])/np.sqrt(14)]:
 blocks=[]
 for r,U in zip(R,S):
  A=sum(float(c)*j*(np.linalg.matrix_power(U,j)+np.linalg.matrix_power(U.conj().T,j))/2 for c,j in zip(coef,[1,3,5]))
  assert np.linalg.norm(A,2)<=2+1e-12
  blocks.append((n@r)*A/4)
 assert np.linalg.norm(np.concatenate(blocks,axis=0),2)<=1+1e-12
 print('noncommuting covariant shift directional norm',np.linalg.norm(np.concatenate(blocks,axis=0),2))
# Actual dynamical Z12 electric links on a periodic 12-half-site axial ring.
# Gauss div e = delta_p-delta_m, choose e[-1]=flux.
L=12;N=12
states=list(it.product(range(L),range(L),range(N)));idx={a:i for i,a in enumerate(states)}
def links(p,m,h):
 a=np.zeros(L,int);a[p]+=1;a[m]-=1;return (h+np.cumsum(a))%N
def hop(st,i,step):
 p,m,h=st;loc=[p,m];v=loc[i];q=1-2*i;loc[i]=(v+step)%L
 e=links(p,m,h);ee=e.copy()
 for j in range(abs(step)):
  bond=(v+j)%L if step>0 else (v-1-j)%L
  ee[bond]=(ee[bond]-q*np.sign(step))%N
 out=tuple(loc)+(int(ee[-1]),)
 assert np.array_equal(links(*out),ee)
 return idx[out]
rows=[];cols=[];vals=[];curr=[]
for j,st in enumerate(states):
 for i in range(2):
  for k,c in zip([1,3,5],coef):
   # H=f(p), lattice spacing .5, speed <=1. sin = (S-S†)/(2i).
   for step in [k,-k]:
    t=hop(st,i,step);v=float(c)*np.sign(step)/(2j)
    rows.append(t);cols.append(j);vals.append(v)
H=coo_matrix((vals,(rows,cols)),shape=(len(states),)*2).tocsr()
assert np.linalg.norm((H-H.conj().T).data)<1e-12
E=np.array([sum(1-np.cos(2*np.pi*links(*st)/N)) for st in states])
contact=np.array([st[0]==st[1] for st in states],float)
# Density continuity: exact commutator current for each species, individual site.
for i in range(2):
 dn=[]
 for v in range(L):
  a=np.array([st[i]==v for st in states],float);D=diags(a)
  C=1j*(H@D-D@H);assert np.linalg.norm((C-C.conj().T).data)<1e-12;dn.append(C)
 assert np.linalg.norm(sum(dn).data)<1e-12
psi=np.zeros(len(states),complex);psi[idx[(0,0,0)]]=1
for g in [0,.15,.6]:
 A=H+diags(g*E+.4*contact)
 vals=eigsh(A,k=4,which='SA',return_eigenvectors=False,tol=1e-9,v0=rng.normal(size=len(states)))
 out=expm_multiply(-2j*A,psi);P=abs(out)**2;assert abs(P.sum()-1)<1e-11
 dist=np.array([min(st[0],L-st[0])*.5 for st in states])
 print('gauge electric strength',g,'ground energies',sorted(vals),'contact t2',P@contact,'tagged rms',np.sqrt(P@(dist*dist)))
# Infinite-volume exponential position conjugation of tagged H:
# gauge-only terms and diagonal density interactions commute with X_tag.
# Imaginary part of each covariant direction polynomial bounded uniformly
# in unitary shift spectrum by eta*|n.r|/2+O(eta^3).
# Gives limiting directional tagged speed <=1; not a general many-body
# signal cone, since gauge excitations and other species have own dynamics.
print('PASS 1728 Gauss states, covariant improved hopping, exact continuity and interacting tagged speed bound')
