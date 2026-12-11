"""Two rotated E8 cubic cardinal frames: deterministic erasure guarantee
from cross-coherence, numerical frame conditioning for larger losses."""
import numpy as np,itertools as it
roots=[tuple(2*(np.eye(8,dtype=int)[i]*a+np.eye(8,dtype=int)[j]*b)) for i,j in it.combinations(range(8),2) for a,b in it.product([-1,1],repeat=2)]
roots+=list(s for s in it.product([-1,1],repeat=8) if sum(x==-1 for x in s)%2==0)
U=np.array([r for r in roots if next(a for a in r if a)>0])/np.sqrt(8)
def ell(t):return (4*t**3-t)/3
rng=np.random.default_rng(12885);best=1;Q=None
for _ in range(2500):
 q,r=np.linalg.qr(rng.normal(size=(8,8)));q*=np.sign(np.diag(r));q[:,0]*=np.linalg.det(q)
 B=ell(U@q@U.T);mu=np.max(abs(B))
 if mu<best:best=mu;Q=q
# Use explicit rational orthogonal Cayley transform approximating best Q.
# Cayley inverse K=(I-Q)(I+Q)^-1, skew; quantize to integer/1000.
from fractions import Fraction
import sympy as sp
I=np.eye(8);K=(I-Q)@np.linalg.inv(I+Q);K=np.rint(1000*(K-K.T)/2).astype(int)
K=np.triu(K,1)-np.triu(K,1).T
K0=sp.Matrix(K)/1000;Q0=(sp.eye(8)-K0)*(sp.eye(8)+K0).inv()
assert Q0.T*Q0==sp.eye(8)
# exact rational dot products because doubled roots /sqrt8.
V=np.rint(U*np.sqrt(8)).astype(int);num,den=Q0.as_numer_denom() if hasattr(Q0,'as_numer_denom') else (None,None)
# common denominator via lcm; Python bigint matrix product.
den=sp.ilcm(*[x.q for x in Q0]);num=np.array(Q0*den,dtype=object)
d=V.astype(object)@num@V.T.astype(object);D=int(den)*8
# cross-coherence polynomial (4d³-dD²)/(3D³)
bound=max(abs(int(4*x**3-x*D**2)) for x in d.ravel());denom=3*D**3
mu=bound/denom;assert bound<denom
print('exact coherence certificates: 2 erasures',bound<denom,'3 erasures',2*bound*bound<denom*denom,'4 erasures',2*bound<denom)
B=ell(U@np.array(Q0,dtype=float)@U.T);assert np.allclose(B@B.T,np.eye(120))
assert np.isclose(np.max(abs(B)),mu)
print('Cayley skew integer matrix',K.tolist(),'coherence',mu,'exact rational numerator/denominator',bound,denom,flush=True)
# A=[I;B] (orientation transpose irrelevant). Full Gram2I. Erasing
# r rows from first and s from second, lost Gram norm <=1+||B_sub||,
# <=1+mu sqrt(rs), so lower remaining Gram >=1-mu sqrt(rs).
for n in range(1,9):
 low=1-mu*np.sqrt((n//2)*(n-n//2))
 print('arbitrary total erasures',n,'certified lower frame bound',low)
# Monte Carlo conditioning beyond worst-case certified range.
for r,s in [(1,1),(2,2),(5,5),(10,10),(20,20),(50,50)]:
 vals=[]
 for _ in range(300):
  a=rng.choice(120,r,replace=False);b=rng.choice(120,s,replace=False)
  vals.append(1-np.linalg.norm(B[np.ix_(a,b)],2))
 print('erasures per frame',r,s,'min sampled lower bound',min(vals),'median',np.median(vals))
# Explicit least-squares recovery from erased directions, white noise
# variance of recovered coefficient <= sigma²/lower bound.
c=rng.normal(size=120);F=np.vstack([np.eye(120),B]);y=F@c
for _ in range(20):
 dead=rng.choice(240,10,replace=False);keep=np.ones(240,bool);keep[dead]=0
 assert np.allclose(np.linalg.lstsq(F[keep],y[keep],rcond=None)[0],c)
print('PASS rational rotated E8 frame, deterministic coherence erasure certificate and sampled larger losses')
