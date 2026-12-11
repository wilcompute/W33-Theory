"""Outside 1: compact integer electrostatic response beyond spectral data.
Extends existing Pass82 critical group comparison with low-support probes.
Exact integer arithmetic; no physical gauge theory claim."""
import numpy as np,itertools as it
from collections import Counter
from w33_pass76_cospectral_mates import build_Q43
P=np.array([(0,)*i+(1,)+s for i in range(4) for s in it.product(range(3),repeat=3-i)])
J=np.block([[np.zeros((2,2),int),np.eye(2,dtype=int)],[-np.eye(2,dtype=int),np.zeros((2,2),int)]])
A=(P@J@P.T)%3==0;np.fill_diagonal(A,False);A=A.astype(int)
_,Q=build_Q43()
def histogram(A,n):
 G=14*np.eye(40,dtype=int)+A;L=12*np.eye(40,dtype=int)-A
 assert np.array_equal(L@G,160*np.eye(40,dtype=int)-4*np.ones((40,40),int))
 # For zero-sum integer source b, L x=b has rational solution Gb/160.
 # Order in critical group = smallest multiplier clearing all potential
 # differences (an additive constant is allowed).
 G=G-G[-1:,:];out=Counter();witness={}
 if n==2:
  v=np.array(list(it.combinations(range(40),2)));u=G[:,v[:,0]].T-G[:,v[:,1]].T
  z=160//np.gcd(160,np.gcd.reduce(abs(u),axis=1));return Counter(z)
 for chunk in np.array_split(np.array(list(it.combinations(range(40),4))),16):
  for j in [1,2,3]:
   k,l=[i for i in [1,2,3] if i!=j]
   u=(G[:,chunk[:,0]]+G[:,chunk[:,j]]-G[:,chunk[:,k]]-G[:,chunk[:,l]]).T
   z=160//np.gcd(160,np.gcd.reduce(abs(u),axis=1));out.update(z)
   for v in np.unique(z):
    if v not in witness:witness[v]=chunk[np.flatnonzero(z==v)[0]][[0,j,k,l]].tolist()
 print('balanced quadrupole order witnesses (+,+,-,-)',witness)
 return out
for name,a in [('W33',A),('Q43',Q)]:
 print(name,'all dipoles',histogram(a,2),'all balanced quadrupoles',histogram(a,4))
 # Compact Laplacian equation L phi=0 over Z/m: SNF from prior Pass82
 # gives kernel dimensions. Independent modular elimination for primes.
 from w33_pass76_cospectral_mates import rank_mod_p
 print(name,'binary and quinary compact zero mode counts',2**(40-rank_mod_p(12*np.eye(40,dtype=int)-a,2)),5**(40-rank_mod_p(12*np.eye(40,dtype=int)-a,5)))
print('PASS exact low-support integer charge probe census; prior critical group result credited')
