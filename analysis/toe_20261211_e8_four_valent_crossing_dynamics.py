"""Exact E8 four-valent recoupling in delta/f tensor basis and finite
gauge invariant competing pair-Casimir Hamiltonian. Known decomposition
recovered in native normalization, not a novel representation theorem."""
import numpy as np,sympy as sp,itertools as it
from fractions import Fraction as F
d=248;c=60
# A=delta_ab delta_cd, B=delta_ac delta_bd, C=delta_ad delta_bc,
# F=f_abe f_cde, K=f_ace f_bde. Gram from contraction f f=c I
# and Jacobi F-K+f_ade f_bce=0.
G=sp.Matrix([[d*d,d,d,0,c*d],[d,d*d,d,c*d,0],[d,d,d*d,-c*d,-c*d],[0,c*d,-c*d,c*c*d,c*c*d//2],[c*d,0,-c*d,c*c*d//2,c*c*d]])
A,B,C,F1,K=[sp.eye(5)[:,i] for i in range(5)]
# Derive highest weights and Casimirs directly from E8 roots.
roots=[tuple(2*(a*np.eye(8,dtype=int)[i]+b*np.eye(8,dtype=int)[j])) for i,j in it.combinations(range(8),2) for a,b in it.product([-1,1],repeat=2)]+[v for v in it.product([-1,1],repeat=8) if np.prod(v)==1]
h=np.array([1,4,16,64,256,1024,4096,16384]);R=np.array(roots);assert np.all(R@h)
pos=[v for v in roots if np.dot(v,h)>0];ss=set(pos)
decomp={tuple(np.array(a)+b) for a,b in it.combinations_with_replacement(pos,2)}&ss
simple=np.array([v for v in pos if v not in decomp]);assert len(simple)==8
rho=np.sum(pos,axis=0)//2
# rho is doubled; check simple dot /4 =1.
assert np.all(simple@rho==4)
weights=roots+[(0,)*8]
sums={tuple(np.array(a)+b) for a,b in it.combinations_with_replacement(weights,2)}
dom=[np.array(v) for v in sums if np.all(simple@v>=0)]
reps={}
for v in dom:
 dim=F(1)
 for a in pos:dim*=F(int(np.dot(v+rho,a)),int(np.dot(rho,a)))
 cas=F(int(v@(v+2*rho)),4)
 if dim in [1,248,3875,27000,30380]:reps[int(dim)]=int(cas)
assert reps=={1:0,248:60,3875:96,27000:124,30380:120}
# known decomposition dimensions sum d² and occur with multiplicity1;
# highest weights checked here, use established representation result.
P1=A/d;Pa=F1/c;Ps=(B+C)/2
P3875=(K-F1/2+2*Ps-62*P1)/14
P27000=Ps-P1-P3875;P30380=(B-C)/2-Pa
P=sp.Matrix.hstack(P1,Pa,P3875,P27000,P30380);dims=[1,248,3875,27000,30380]
assert P.T*G*P==sp.diag(*dims) and sum(dims)==d*d
assert P*sp.ones(5,1)==B
# Crossing b<->c; and swap a<->b. Exact S3 representation.
T=sp.Matrix.hstack(B,A,C,K,F1);U=sp.Matrix.hstack(A,C,B,-F1,K-F1)
assert T.T*G*T==G and U.T*G*U==G
assert T*T==U*U==sp.eye(5) and (T*U)**3==sp.eye(5)
X=P.inv()*T*P
D=sp.diag(*[sp.sqrt(v) for v in dims]);O=D*X*D.inv()
assert sp.simplify(O.T*O-sp.eye(5))==sp.zeros(5)
print('E8 four-valent Casimirs',reps,'crossing unnormalized',X.tolist())
# Orthogonal channel basis, competing two-pair total Casimirs.
H=np.diag([reps[k]/60 for k in dims]);O=np.array(O,float);K2=O@H@O.T
assert np.linalg.norm(H@K2-K2@H)>0
for g in [.1,.5,1,2,10]:
 e,V=np.linalg.eigh(H+g*K2);p=abs(V[:,0])**2
 print('g',g,'ground',e[0],'gap',e[1]-e[0],'channel probabilities',p.tolist())
# Initial singlet in one pairing expanded in crossed channels:
assert np.allclose(O[:,0]**2,np.array(dims)/d**2)
print('crossed singlet probability distribution', (O[:,0]**2).tolist())
print('PASS complete four-valent invariant space, exact crossing and competing-channel dynamics; no continuum scaling claim')
