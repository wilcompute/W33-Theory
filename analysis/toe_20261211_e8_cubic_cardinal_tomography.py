"""Outside 3: exact minimal cubic tomography with the 120 E8 root lines.
Classical directional polynomial sensing, not a claim about physical
dimension eight or general quantum tomography."""
import numpy as np,itertools as it
from fractions import Fraction as F
from math import factorial
roots=[tuple(2*(np.eye(8,dtype=int)[i]*a+np.eye(8,dtype=int)[j]*b)) for i,j in it.combinations(range(8),2) for a,b in it.product([-1,1],repeat=2)]
roots+=list(s for s in it.product([-1,1],repeat=8) if sum(x==-1 for x in s)%2==0)
V=np.array([r for r in roots if next(a for a in r if a)!=-abs(next(a for a in r if a))],int)
assert V.shape==(120,8) and np.all(np.sum(V*V,axis=1)==8)
D=V@V.T
assert set(D[np.triu_indices(120,1)])=={-4,0,4}
# Unit normalized root u. Cubic cardinal polynomial
# l_u(x)=(4(u.x)^3-(u.x)|x|²)/3. Exact Kronecker delta on root lines.
# Integer coordinates with root norm²=8: 4 D³ -64 D =1536 I.
assert np.array_equal(4*D**3-64*D,1536*np.eye(120,dtype=int))
# Cubic symmetric tensors in 8 dims have C(10,3)=120 coefficients.
# Interpolation is exact for arbitrary homogeneous cubic.
rng=np.random.default_rng(12884);U=V/np.sqrt(8)
mon=list(it.combinations_with_replacement(range(8),3));assert len(mon)==120
A=np.array([np.prod(U[:,m],axis=1) for m in mon]).T
assert np.linalg.matrix_rank(A)==120
for _ in range(10):
 c=rng.normal(size=120);f=A@c
 x=rng.normal(size=8);x/=np.linalg.norm(x);t=U@x
 y=f@(4*t**3-t)/3;assert np.isclose(y,c@np.array([np.prod(x[list(m)]) for m in mon]))
# L2 sphere orthogonality: 7-design means product of cubics integrates
# exactly by 120 lines. Derive reproducing kernel K=120*l.
# Harmonic rank 112 plus trace vector 8, exact Gram in orthonormal metric.
def sphere_moment(ex):
 if any(a%2 for a in ex):return F(0)
 num=1;den=1
 for a in ex:
  for j in range(1,a,2):num*=j
 for j in range(sum(ex)//2):den*=8+2*j
 return F(num,den)
for m in it.combinations_with_replacement(range(8),6):
 ex=np.bincount(m,minlength=8);v=np.prod(V[:,m],axis=1).sum()
 assert F(int(v),120*8**3)==sphere_moment(ex)
# All degrees 2,4 follow by contractions; odd full-root moments vanish.
# White independent observation error variance sigma²: integrated MSE
# =sigma² for full exact reconstruction; pointwise variance constant
# because sum l_u(x)^2=1 on sphere (7-design or addition theorem).
for _ in range(30):
 x=rng.normal(size=8);x/=np.linalg.norm(x);t=U@x
 assert np.isclose(np.sum(((4*t**3-t)/3)**2),1)
# One erased line leaves one exact null polynomial, even if antipodal
# signs measured separately. Quartic rank <=120 of330.
assert np.linalg.matrix_rank(A[:-1])==119
Q=np.array([np.prod(U[:,m],axis=1) for m in it.combinations_with_replacement(range(8),4)]).T
print('quartic rank',np.linalg.matrix_rank(Q),'columns',Q.shape[1])
# Quadratic symmetric Frobenius-isometric measurement, known 4-design:
# (A^T A) eigenvalues 120/8 for trace, 240/(8*10)=3 traceless.
M=np.array([np.stack([U[:,i]*U[:,j]*(np.sqrt(2) if i!=j else 1) for i,j in it.combinations_with_replacement(range(8),2)],axis=1)])[0]
e=np.linalg.eigvalsh(M.T@M);assert np.allclose(e,[3]*35+[15])
print('quadratic information eigenvalues',e[[0,-1]],'cubic interpolation dim120, one line erasure nullity1, white noise pointwise gain1')
print('PASS exact E8 cardinal polynomials and rational sixth moments; no general quantum state reconstruction')
