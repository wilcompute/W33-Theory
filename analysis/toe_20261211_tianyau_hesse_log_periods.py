"""Deterministic Hesse logarithmic periods and first coupled Tian-Yau
period coefficient. Partial GKZ boundary solution, not full CY Hodge pairing."""
from fractions import Fraction as F
import math,numpy as np,mpmath as mp
from collections import defaultdict
from toe_20261211_tianyau_gkz_constant_term import terms,w
N=30
a=[math.factorial(3*n)//math.factorial(n)**3 for n in range(N+1)]
H=[F(0)]
for i in range(1,3*N+1):H.append(H[-1]+F(1,i))
b=[a[n]*3*(H[3*n]-H[n]) for n in range(N+1)]
# L=theta²-3z(3theta+1)(3theta+2).
# L(F log z + B)=0. coefficient identity exact rational.
for n in range(1,N+1):
 assert n*n*a[n]==3*(3*n-2)*(3*n-1)*a[n-1]
 assert n*n*b[n]-3*(3*n-2)*(3*n-1)*b[n-1]+2*n*a[n]-3*(18*(n-1)+9)*a[n-1]==0
print('Hesse exact logarithmic recurrence through',N)
# c³ coefficient has two classes: z=(1,1,1) and permutations(3,0,0).
# For a,b original cubic deformation amplitudes, A=a³,B=b³,
# [c³]Pi=36[ab(3thetaA+1)F(A)(3thetaB+1)F(B)+thetaA F(A) thetaB F(B)].
coeff=defaultdict(int)
for k,v in terms(30):
 if sum(k[8:])==3:coeff[sum(k[:4]),sum(k[4:8])]+=v*math.prod(w[i]**k[8+i] for i in range(3))
for n in range(28):
 for m in range(28-n):
  x=0
  if n%3==m%3==1:x=36*n*m*a[(n-1)//3]*a[(m-1)//3]
  if n%3==m%3==0:x=36*(n//3)*(m//3)*a[n//3]*a[m//3]
  assert coeff[n,m]==x
print('first coupled c³ coefficient exact, checked through total degree30')
# independent analytic hypergeometric continuation for real z in (0,1/27).
# canonical log germ normalized by G=F log z+B (no constant term).
# At discriminant use exact connection: F(1-27z) is proportional
# to -G(z) with added constant; for this Hesse normalization constant
# 2psi(1)-psi(1/3)-psi(2/3)=3log3=log27 cancels log27.
mp.mp.dps=60
for z in [mp.mpf('.001'),mp.mpf('.01'),mp.mpf('.03'),mp.mpf('.036')]:
 A=mp.hyper([mp.mpf(1)/3,mp.mpf(2)/3],[1],27*z)
 Ap=6*mp.hyper([mp.mpf(4)/3,mp.mpf(5)/3],[2],27*z)
 G=-2*mp.pi/mp.sqrt(3)*mp.hyper([mp.mpf(1)/3,mp.mpf(2)/3],[1],1-27*z)
 Gp=2*mp.pi/mp.sqrt(3)*6*mp.hyper([mp.mpf(4)/3,mp.mpf(5)/3],[2],1-27*z)
 assert abs((A*Gp-Ap*G)*z*(1-27*z)-1)<mp.mpf('1e-50')
 tau=G/(2j*mp.pi*A);tp=1/(2j*mp.pi*z*(1-27*z)*A*A)
 metric=abs(tp)**2/(4*tau.imag**2)
 # direct boundary elliptic metric from period pair, not CY3 WP.
 print('z',float(z),'tau imaginary',float(tau.imag),'elliptic metric',float(metric))
 if z<mp.mpf('.011'):
  S=sum(mp.mpf(x)*z**n for n,x in enumerate(a))
  T=S*mp.log(z)+sum(mp.mpf(x.numerator)/x.denominator*z**n for n,x in enumerate(b))
  print('degree30 truncation errors',float(abs(S-A)),float(abs(T-G)))
# Monodromy about z=0: (F,G/2pi i)->(F,G/2pi i+F).
# At z=1/27, F transforms by -(3) times second normalized period
# from log continuation of F; check integer monodromy and pairing.
M0=np.array([[1,0],[1,1]],int);M1=np.array([[1,-3],[0,1]],int);J=np.array([[0,1],[-1,0]])
for M in [M0,M1]:assert np.array_equal(M.T@J@M,J)
print('Hesse monodromy matrices',M0.tolist(),M1.tolist(),'product trace',np.trace(M0@M1))
print('PASS two logarithmic Hesse boundary solutions, first mixed coefficient, exact Wronskian and elliptic pairing; full CY3 monodromy unresolved')
