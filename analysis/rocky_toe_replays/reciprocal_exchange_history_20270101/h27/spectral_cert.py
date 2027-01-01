"""CRT reconstruction of exact T†T characteristic polynomial, with rigorously isolated singular gaps."""
from h27 import logical,matpow
import numpy as np
import sympy as sy
import math,json
D=27
# C_i are sums of 55 involutions, so ||T|| <= 165 and each squared singular value <= 27225.
bound=max(math.comb(D,k)*27225**k for k in range(D+1))
def coeffs(p):
 C,S=logical(p)
 w=next(pow(x,(p-1)//3,p) for x in range(2,p) if pow(x,(p-1)//3,p)!=1)
 T=sum(pow(w,-j,p)*C[j] for j in range(3))%p
 Tdag=sum(pow(w,j,p)*C[j] for j in range(3))%p
 A=Tdag@T%p
 # Faddeev-LeVerrier: coefficients descending from leading monic term.
 I=np.eye(D,dtype=np.int64)
 B=I.copy();out=[1]
 for k in range(1,D+1):
  Z=A@B%p
  c=(-int(np.trace(Z))*pow(k,-1,p))%p
  B=(Z+c*I)%p;out.append(c)
 assert not np.any(B)
 return out
def main():
 x=[0]*(D+1);mod=1;p=20000000;ps=[]
 while mod<=2*bound:
  p=int(sy.nextprime(p))
  if p%3!=1:continue
  y=coeffs(p);k=pow(mod,-1,p)
  x=[a+mod*((b-a)*k%p) for a,b in zip(x,y)]
  mod*=p;ps.append(p);print('prime',p,'crt_digits',len(str(mod)),flush=True)
 x=[a-mod if a>mod//2 else a for a in x]
 assert x[0]==1 and all((-1)**j*a>0 for j,a in enumerate(x))
 assert all(abs(a)<=math.comb(D,j)*27225**j for j,a in enumerate(x))
 lam=sy.symbols('lambda');P=sy.Poly.from_list(x,gens=lam,domain=sy.ZZ)
 fac=P.factor_list()[1]
 # Rational isolation of each distinct eigenvalue of T†T.
 rr=[]
 for f,m in fac:
  roots=f.intervals(eps=sy.Rational(1,10**9))
  assert sum(k for interval,k in roots)==f.degree()
  for (a,b),k in roots:
   assert a>0 and b<=27225
   rr.append((a,b,k*m))
 rr.sort()
 assert sum(m for a,b,m in rr)==D
 out=dict(primes=ps,crt_modulus=str(mod),global_coefficient_bound=str(bound),coefficients_descending=[str(a) for a in x],factors=[dict(degree=f.degree(),multiplicity=m,coefficients_descending=[str(a) for a in f.all_coeffs()]) for f,m in fac],all_squared_singular_root_intervals=[dict(lower=str(a),upper=str(b),multiplicity=m) for a,b,m in rr],squared_singular_min_interval=[str(rr[0][0]),str(rr[0][1])],squared_singular_max_interval=[str(rr[-1][0]),str(rr[-1][1])],exact_determinant_squared=str(-x[-1]),singular_min_numeric=float(sy.sqrt((rr[0][0]+rr[0][1])/2)))
 print(json.dumps(out,indent=2))
 open('spectral_cert.json','w').write(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
