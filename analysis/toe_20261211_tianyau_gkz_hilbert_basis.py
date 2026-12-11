"""Exact Hilbert basis of the positive coefficient cone for the
Tian-Yau constant-term germ. The toric germ is not the full WP metric."""
import numpy as np,itertools as it
from toe_20261211_tianyau_gkz_constant_term import E,terms
# z_i=3u_i+r, n=3N+r, m=3M+r, a3=b3=sum u+r;
# a_i=N-u_i,b_i=M-u_i, min(N,M)>=max(u).
def vector(N,M,u,r):
 return np.array([N-x for x in u]+[sum(u)+r]+[M-x for x in u]+[sum(u)+r]+[3*x+r for x in u])
ex=vector(1,0,[0,0,0],0);ey=vector(0,1,[0,0,0],0);g=vector(0,0,[0,0,0],1)
sub={s:vector(1,1,list(s),0) for s in it.product([0,1],repeat=3) if 0<sum(s)<3}
B=[ex,ey,g,*sub.values()]
assert len(B)==9 and all(not np.any(E@b) for b in B)
# Constructive factorization: peel off r, then layers of the u_i;
# all-three subset equals 3g. Leftover N,M become pure elliptic factors.
def decompose(k):
 a,b,z=k[:4],k[4:8],k[8:];r=z[0]%3;u=[(t-r)//3 for t in z]
 N=(sum(a)-r)//3;M=(sum(b)-r)//3
 assert np.array_equal(vector(N,M,u,r),k)
 m=max(u);v=(N-m)*ex+(M-m)*ey+r*g
 for i in range(1,m+1):
  s=tuple(int(x>=i) for x in u);v+=3*g if all(s) else sub[s]
 assert np.array_equal(v,k)
 return v
T=dict(terms(36))
for k in T:decompose(np.array(k))
# Minimality: a nonzero generator cannot be expressed as a sum of other
# positive generators, because each other candidate would have to fit
# componentwise. In this case none does.
assert all(not any(i!=j and np.all(a>=b) for j,b in enumerate(B)) for i,a in enumerate(B))
# The full integer relation lattice: r unrestricted, u unrestricted;
# r=1 and increments u_i, N,M give an integral basis. Derive u_i from
# z_i-z_0 and N,M; use integer z_0 directly rather than r mod3.
# Choose u0=0, r=z0, u1,u2 unrestricted; 5 integer parameters.
C=np.array([ex,ey,g,vector(0,0,[0,1,0],0),vector(0,0,[0,0,1],0)]).T
assert np.linalg.matrix_rank(C)==5 and not np.any(E@C)
for k in T:
 a,b,z=k[:4],k[4:8],k[8:];r=z[0];u=[0,(z[1]-r)//3,(z[2]-r)//3]
 N=(sum(a)-r)//3;M=(sum(b)-r)//3
 assert np.array_equal(C@np.array([N,M,r,u[1],u[2]]),k)
print('positive kernel Hilbert basis',len(B),'checked exponent vectors',len(T),'integral relation rank',5)
print('generators',[(b.tolist(),int(sum(b))) for b in B])
print('PASS positive-semigroup and saturated integer relation parameterization')
