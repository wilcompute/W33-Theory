"""Outside idea 3: lens-space interferometric fingerprint of Z12 DW twists.
Exact cyclotomic state sums, modular control; not an experimental prediction
unless this TQFT is physically realized.
"""
import itertools as it
from math import gcd
import numpy as np,sympy as s
N=12;x=s.symbols('x');Phi=s.Poly(s.cyclotomic_poly(N*N,x),x)
labels=list(it.product(range(N),repeat=2));ix={a:i for i,a in enumerate(labels)}
def q(a,p):return (N*a[0]*a[1]+p*a[0]*a[0])%(N*N)
def fusion(a,b,p):
 u=a[0]+b[0];return (u%N,(a[1]+b[1]+2*p*(u//N))%N)
def gauss(n,p):
 g=gcd(n,N);cnt=[0]*(N*N)
 for j in range(g):cnt[(n*p*(N//g*j)**2)%(N*N)]+=1
 return tuple(s.rem(s.Poly.from_list(cnt[::-1],x),Phi).nth(i) for i in range(Phi.degree()))
def direct(n,p):
 cnt=[0]*(N*N)
 for a in labels:cnt[n*q(a,p)%(N*N)]+=1
 P=s.rem(s.Poly.from_list(cnt[::-1],x),Phi)
 return tuple(P.nth(i)/N for i in range(Phi.degree()))
for p in [0,4,6,10]:
 for a,b in it.product(labels,repeat=2):
  z=fusion(a,b,p);assert (q(z,p)-q(a,p)-q(b,p)-(N*(a[0]*b[1]+a[1]*b[0])+2*p*a[0]*b[0]))%(N*N)==0
 # Modular matrices for q and negative bilinear form.
 A=np.array(labels);a,b=A.T
 bil=N*(a[:,None]*b[None,:]+b[:,None]*a[None,:])+2*p*a[:,None]*a[None,:]
 S=np.exp(-2j*np.pi*bil/(N*N))/N;T=np.diag(np.exp(2j*np.pi*np.array([q(v,p) for v in labels])/(N*N)))
 assert np.allclose(S.conj().T@S,np.eye(N*N))
 assert np.allclose(np.linalg.matrix_power(S@T,3),S@S)
 for n in [1,2,3,4,6,8,12,24]:
  assert gauss(n,p)==direct(n,p)
  val=(S@np.linalg.matrix_power(T,n)@S)[0,0]
  g=gcd(n,N);expected=sum(np.exp(2j*np.pi*n*p*j*j/g**2) for j in range(g))/N
  assert abs(val-expected)<1e-10
  print('twist',p,'lens',n,'Z',np.round(val,9))
# Same fusion group for p0 and p6; distinct partition functions iff n=4 mod8.
assert all(fusion(a,b,0)==fusion(a,b,6) for a,b in it.product(labels,repeat=2))
for n in range(1,145):
 assert (gauss(n,0)!=gauss(n,6))==(n%8==4)
# Classify lens fingerprints of all 12 twists, minimal initial prefix.
finger=[tuple(gauss(n,p) for n in [1,2,3,4,6,8,12,24]) for p in range(12)]
classes={}
for p,f in enumerate(finger):classes.setdefault(f,[]).append(p)
print('lens fingerprints of all twists',list(classes.values()))
assert len({(gauss(3,p),gauss(4,p)) for p in range(12)})==12
# Each n is periodic mod144 since all spin phases have order dividing144.
# A single closed lens space never separates all twelve twists.
maxsep=max(len({gauss(n,p) for p in range(12)}) for n in range(1,145))
assert maxsep<12
print('minimal two lens spaces L(3,1), L(4,1) distinguish all12; best single lens separates',maxsep)
# Exact D(Z12) vs p6 have same fusion, torus count144 and higher-genus 144^g;
# L(4,1) amplitude 1/3 vs0. Orientation conjugation doesn't affect p6.
print('PASS fusion-identical twists distinguished by L(4,1), all n mod8 classified')
