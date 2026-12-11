"""Root-space symmetry breaking in the actual prior half-spin realization.
Finite holonomy vs adjoint-Higgs distinction; no chirality claim."""
import numpy as np,itertools as it
from collections import Counter
from toe_20261211_w33_native_e8_halfspin_jacobi import B,ij,C,T
# Cartan E_(2i,2i+1), with matrices on halfspin.
J=[B[ij.index((2*i,2*i+1))].astype(float) for i in range(8)]
D=[]
for s in it.product([-1,1],repeat=8):
 P=np.eye(128,dtype=complex)
 for a,b in zip(s,J):P=(P-1j*a*b@P)/2
 rank=round(np.trace(P).real)
 assert rank==int(np.prod(s)==1)
 if rank:
  k=np.argmax(P.diagonal().real);v=P[:,k]/np.sqrt(P[k,k].real)
  assert all(np.allclose(b@v,1j*a*v) for a,b in zip(s,J))
  D.append(s)
# doubled root weights: so16 wedge vector weights plus actual spin weights.
R=np.array([tuple(2*(a*np.eye(8,dtype=int)[i]+b*np.eye(8,dtype=int)[j])) for i,j in it.combinations(range(8),2) for a,b in it.product([-1,1],repeat=2)]+D)
assert R.shape==(240,8) and len(set(map(tuple,R)))==240
# explicit Cartan generators in native basis.
C0=np.array([C[:,ij.index((2*i,2*i+1))]/8 for i in range(8)])
assert np.allclose(C0@C,np.eye(120)[[ij.index((2*i,2*i+1)) for i in range(8)]])
# E6 x A2 fixed by finite order3 holonomy h=(1,1,-2)/3.
v=np.array([1,1,-2,0,0,0,0,0]);fixed=R[(R@v)%6==0]
assert len(fixed)==78
E6=R[(R[:,0]==R[:,1])&(R[:,1]==R[:,2])]
A2=np.array([a for a in fixed if not np.any(a[3:])])
assert len(E6)==72 and len(A2)==6
print('finite order3 holonomy centralizer dimension',8+len(fixed),'E6 roots',len(E6),'A2 roots',len(A2))
# Single adjoint Cartan direction v has centralizer only roots with exact zero.
print('same infinitesimal adjoint VEV centralizer dimension',8+sum(R@v==0))
# E6 breaking by h=(1,1,1,0,...), D5 + U1.
q=E6[:,:3].sum(1)
assert sum(q==0)==40
print('E6 adjoint weights under D5 charge (doubled)',Counter(q),'Cartan6')
# Extract one 27 from the (27,3) sector by fixing A2 projection.
mix=np.array([r for r in R if not any(np.array_equal(r,x) for x in fixed)])
def a2(r):return tuple(3*r[:3]-sum(r[:3]))
fib=Counter(map(a2,mix));assert sorted(fib.values())==[27]*6
p=sorted(fib)[0];W=np.array([r for r in mix if a2(r)==p]);assert len(W)==27
# q=sum first three, scale signs so 16 charge +1,10 charge -2,1 charge +4.
charges=W[:,:3].sum(1)
print('one 27 charge groups',Counter(charges))
# standard SU5 subset of D5 (e_i-e_j). Hypercharge weights doubled,
# Y=(-2,-2,-2,3,3)/6 on last 5 coordinates.
Y=np.array([-2,-2,-2,3,3]);hy=W[:,3:]@Y
# weights per D5 charge, actual hypercharge = hy/12.
print('27 hypercharge per D5 charge', {int(c):dict(Counter(hy[charges==c])) for c in np.unique(charges)})
assert sum((E6[:,3:]@Y==0)&(E6[:,:3].sum(1)==0))==8
# full adjoint real, weight multiplicities paired, so no chiral index.
assert all(tuple(-r) in set(map(tuple,R)) for r in R)
# Explicit native so16 root generator as complex wedge of Cartan eigenvectors.
for i,j in it.combinations(range(8),2):
 for s,t in it.product([-1,1],repeat=2):
  a=np.zeros(16,complex);b=a.copy();a[2*i]=1;a[2*i+1]=1j*s;b[2*j]=1;b[2*j+1]=1j*t
  A=np.outer(a,b)-np.outer(b,a)
  coeff=np.array([np.trace(z.T@A)/16 for z in T])
  assert np.allclose(np.einsum('i,ijk->jk',coeff,T),A)
print('PASS explicit 240 root weights and native D8 generator coefficients; adjoint VEV cannot replace finite holonomy; no net chirality')
