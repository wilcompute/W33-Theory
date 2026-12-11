"""Recover the binary quadratic space and so(16) algebra from
native W33 partition orthogonality. Standard E8 mod2/Pauli facts
credited; new input is incidence-only adjacency and explicit labels."""
import numpy as np,itertools as it
from toe_20261211_native_w33_e8_orthogonality import N
M=(np.ones_like(N)-np.eye(120,dtype=int)-N)%2
def symp(a,b):return int(a@M@b%2)
rows=list(np.eye(120,dtype=int));a=[];b=[]
while True:
 ij=next(((i,j) for i,x in enumerate(rows) for j,y in enumerate(rows[i+1:],i+1) if symp(x,y)),None)
 if ij is None:break
 i,j=ij;x,y=rows[i],rows[j];a.append(x);b.append(y)
 rows=[(z+symp(z,y)*x+symp(z,x)*y)%2 for k,z in enumerate(rows) if k not in ij]
assert len(a)==4
V=np.column_stack([M@np.array(b).T%2,M@np.array(a).T%2])
J=np.block([[np.zeros((4,4),int),np.eye(4,dtype=int)],[np.eye(4,dtype=int),np.zeros((4,4),int)]])
assert np.array_equal(V@J@V.T%2,M)
def q0(v):return int(v[:4]@v[4:]%2)
ell=next(np.array(u) for u in it.product([0,1],repeat=8) if np.all((V@u+np.array([q0(v) for v in V]))%2==1))
def q(v):return (q0(v)+int(ell@v))%2
W=np.array(list(it.product([0,1],repeat=8)));assert sum(q(v) for v in W)==120
# Hyperbolic basis: find singular pair with B=1, restrict complement.
space=list(W);aa=[];bb=[]
for _ in range(4):
 x,y=next((x,y) for x in space for y in space if q(x)==q(y)==0 and x@J@y%2)
 aa.append(x);bb.append(y);space=[v for v in space if not (v@J@x%2 or v@J@y%2)]
U=np.column_stack([V@J@np.array(bb).T%2,V@J@np.array(aa).T%2])
assert all(q0(v)==1 for v in U) and len(set(map(tuple,U)))==120
assert np.array_equal(U@J@U.T%2,M)
# X^x Z^z real Pauli operators. q=1 iff antisymmetric.
X=np.array([[0,1],[1,0]],int);Z=np.diag([1,-1]);I=np.eye(2,dtype=int)
def pauli(v):
 p=np.ones((1,1),int)
 for x,z in zip(v[:4],v[4:]):p=np.kron(p,(X if x else I)@(Z if z else I))
 return p
T=np.array([pauli(v) for v in U]);ix={tuple(v):i for i,v in enumerate(U)}
assert np.array_equal(T.transpose(0,2,1),-T)
assert np.array_equal(T.reshape(120,-1)@T.reshape(120,-1).T,16*np.eye(120,dtype=int))
counts=[0,0]
for i,j in it.combinations(range(120),2):
 C=T[i]@T[j]-T[j]@T[i]
 if M[i,j]:
  k=ix[tuple((U[i]+U[j])%2)];sg=(-1)**int(U[i,4:]@U[j,:4])
  assert np.array_equal(C,2*sg*T[k]);counts[1]+=1
 else:assert not np.any(C);counts[0]+=1
print('binary rank 8, quadratic type plus, 120 anisotropic labels, skew basis of so(16)')
print('commuting/noncommuting unordered pairs',counts,'all structure constants 0 or +/-2')
print('native 120 binary labels',U.tolist())
print('PASS incidence-derived so16 operator algebra; E8 half-spin extension and physical gauge dynamics not derived')
