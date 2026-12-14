import sympy as s
from itertools import product
from collections import Counter
import random, json

def cross(x):
 a,b,c=x;return s.Matrix([[0,-c,b],[c,0,-a],[-b,a,0]])
I=s.eye(3); Z=s.zeros(3); J=Z.row_join(I).col_join((-I).row_join(Z)); t=s.symbols('t');rng=random.Random(1426)
for _ in range(30):
 X=s.Matrix(3,3,[rng.randrange(-3,4) for _ in range(9)]); A=I+X.T*X; v=s.Matrix([rng.randrange(-2,3) for _ in range(3)]); k=s.Matrix([rng.randrange(-3,4) for _ in range(3)]); C=cross(v); K=cross(k); H=A.row_join(C).col_join((-C).row_join(A)); M=Z.row_join(K).col_join((-K).row_join(Z))*H
 q=(k.T*A.adjugate()*k)[0]; assert s.expand(M.charpoly(t).as_expr()-t**2*((t-k.dot(v))**2-q)**2)==0
 assert H*J==J*H
 assert s.factor(H.det())==s.factor(A.det()**2*(1-(v.T*A*v)[0]/A.det())**2)
# Independent enumeration of flat bundles on torus and genus two using Burnside and commutator convolution.
def omega(a,b,p): return sum(a[i]*b[i+1]-a[i+1]*b[i] for i in range(0,len(a),2))%p
def surface(p,n,g):
 V=list(product(range(p),repeat=2*n)); zero=V[0]; total=0
 for w in V:
  allowed=[v for v in V if omega(w,v,p)==0]
  hist=Counter(omega(a,b,p) for a in allowed for b in allowed)
  h=[1]+[0]*(p-1)
  for _ in range(g):h=[sum(h[i]*hist[(j-i)%p] for i in range(p)) for j in range(p)]
  total+=p*p**(2*g)*h[0]
 return total//(p**(2*n+1))
def spectrum(p,n):
 d=Counter({1:p**(2*n+1)});d[p]+=(p**(2*n)-1)*p**(2*n-1);d[p**n]+=p*(p-1)*p**(2*n);return d
out={}
for p,n in [(3,1),(3,2),(5,1),(5,2)]:
 d=spectrum(p,n); N=p**(2*n+1);assert sum(k*k*v for k,v in d.items())==N*N
 for g in (1,2):
  expect=sum(v*(N//k)**(2*g-2) for k,v in d.items()); assert surface(p,n,g)==expect
 out[f'{p},{n}']={'dimensions':dict(d),'torus':sum(d.values()),'genus2':sum(v*(N//k)**2 for k,v in d.items())}
print(json.dumps({'maxwell_exact_checks':30,'double_surface_burnside':out},indent=2))
