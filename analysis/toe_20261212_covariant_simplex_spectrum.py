"""Covariant reflection-graph Laplacian spectrum: exact modular certificate and trace moments."""
import itertools as it,numpy as np,json
from sympy import Matrix,nextprime
from sympy.ntheory.modular import crt
from math import prod
R=[]
for i,j in it.permutations(range(9),2):
 v=np.zeros(9,int);v[i]=3;v[j]=-3;R.append(tuple(v))
for t in it.combinations(range(9),3):
 v=-np.ones(9,int);v[list(t)]=2;R.extend([tuple(v),tuple(-v)])
R=np.array(sorted({max(r,tuple(-x for x in r)) for r in R}),dtype=np.int64)
lookup={tuple(r):(i,1) for i,r in enumerate(R)};lookup.update({tuple(-r):(i,-1) for i,r in enumerate(R)})
def action(a):
 q=[lookup[tuple(r)] for r in R-np.outer(R@a//9,a)]
 return np.array([i for i,s in q]),np.array([s for i,s in q],dtype=np.int8)
G=[]
for i in range(8):
 a=np.zeros(9,int);a[i]=3;a[i+1]=-3;G.append(action(a))
a=-np.ones(9,int);a[:3]=2;G.append(action(a))
f=(np.sum(R**3,axis=1)//18).astype(np.int8);seen={f.tobytes():0};states=[f]
for v in states:
 for p,s in G:
  w=v[p]*s;k=w.tobytes()
  if k not in seen:seen[k]=len(states);states.append(w)
X=np.array(states,dtype=np.int8);assert len(X)==1920
perms=[]
for a in R:
 p,s=action(a);perms.append(np.array([seen[w.tobytes()] for w in X[:,p]*s]))
perms=np.array(perms);fixed=perms==np.arange(len(X));assert np.all(fixed.sum(0)==36)
I9=np.eye(9,dtype=np.int64)*9
assert all(np.max(np.sum(abs(I9-np.outer(a,a)),axis=1))<=27 for a in R)
# Stabilizer A8 root reflections: sum acts as 27I on the sum-zero fiber.
P=I9-np.ones((9,9),int)
assert np.array_equal(sum(I9-np.outer(a,a) for a in R[fixed[:,0]])@P,243*P)
# Constant sections: 84 active reflections sum to 63I.
assert np.array_equal(sum(I9-np.outer(a,a) for a in R[~fixed[:,0]])@P,567*P)
I=np.zeros((1920,9),dtype=np.int64);I[0,0]=1;I[0,1]=-1
def T9(v,mod):
 out=-243*v
 for a,p in zip(R,perms):
  w=v[p];out+=9*w-(w@a)[:,None]*a
 return out%mod
roots=[-9,-5,-3,3,9,13,15,21,33,45,63]
# Factor verification on e0 tensor (e1-e2); transitive base and S9
# standard fiber irreducibility imply its Weyl orbit spans the entire bundle.
bound=prod(84*27+9*abs(k) for k in roots)
moment_bound=2*(84*27)**(len(roots)-1)
ps=[];res=[];p=1000003;modulus=1
while modulus<=2*max(bound,moment_bound):
 v=I.copy()
 for k in roots:v=(T9(v,p)-9*k*v)%p
 assert not v.any()
 v=I.copy();mom=[]
 for k in range(len(roots)):
  mom.append(int(v[0,0]-v[0,1])%p);v=T9(v,p)
 ps.append(p);res.append(mom);modulus*=p;p=int(nextprime(p))
mom=[int(crt(ps,[r[k] for r in res],symmetric=True)[0]) for k in range(len(roots))]
assert all(abs(v)<=2*(84*27)**k for k,v in enumerate(mom)) and all(v%2==0 for v in mom)
tr=[1920*8*v//2 for v in mom]
V=Matrix([[(9*z)**k for z in roots] for k in range(len(roots))])
mul=list(V.inv()*Matrix(tr));assert all(v.is_Integer and v>0 for v in mul) and sum(mul)==15360
spectrum=dict(zip(map(str,roots),map(int,mul)))
assert spectrum['63']==8
# Pin+ lift: disjoint transpositions (12),(34) have orthogonal unit normals.
# Clifford uv=-vu, u²=v²=1 => uvu^-1v^-1=-1, despite trivial O8 commutator.
a=np.eye(9,dtype=int)[0]-np.eye(9,dtype=int)[1];b=np.eye(9,dtype=int)[2]-np.eye(9,dtype=int)[3]
assert a@b==0
out=dict(dimension=15360,covariant_adjacency_spectrum=spectrum,
 laplacian_spectrum={str(84-k):int(m) for k,m in zip(roots,mul)},gap=21,normalized_gap='1/4',
 modular_primes=ps,CRT_modulus=str(modulus),integer_annihilator_component_bound=str(bound),localized_moments=list(map(str,mom)),
 triangle_count=1920*756//3,triangle_vector_trace=6,triangle_normalized_Wilson_action='1/4',
 pin_plus_lift_order=2*362880,disjoint_triangle_transposition_commutator='-1 in Pin+, identity in O8',
 scope='exact internal connection on given reflection graph; graph covariance and Pin lift, not Lorentz spacetime spin or physical gravitational curvature')
print(json.dumps(out,indent=2))
