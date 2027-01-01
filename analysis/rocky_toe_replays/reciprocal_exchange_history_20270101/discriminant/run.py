"""Finite quadratic forms of graph correction sectors, toroidal harmonic gluing."""
import sympy as s
import numpy as np
from pathlib import Path
import json, math
from itertools import combinations,product
from collections import Counter
from sympy.matrices.normalforms import smith_normal_form
P=Path(__file__).parent
def matrices():
 E=list(combinations(range(7),2));idx={e:i for i,e in enumerate(E)}
 B=s.zeros(7,21)
 for k,(i,j) in enumerate(E):B[i,k]=-1;B[j,k]=1
 T=[(i,(i+1)%7,(i+3)%7) for i in range(7)]+[(i,(i+3)%7,(i+2)%7) for i in range(7)]
 F=s.zeros(21,14)
 for j,t in enumerate(T):
  for a,b in zip(t,t[1:]+t[:1]):F[idx[tuple(sorted((a,b)))],j]=1 if a<b else -1
 D={1:(1,0),2:(0,1),3:(1,1),4:(-1,-1),5:(0,-1),6:(-1,0)}
 W=s.Matrix([D[(j-i)%7] for i,j in E])
 C=B.T[:,:-1];A=F[:,:-1];Z=C.row_join(A).row_join(W)
 G=[C.T*C,A.T*A,W.T*W]
 assert Z.T*Z==s.diag(*G)
 return G,Z
def qi_data(L):
 n=L.rows;den=math.lcm(*[int(x.q) for x in L.inv()]);M=L.inv()*den;assert all(x.q==1 for x in M)
 g=[tuple(int(x)%den for x in M[:,j]) for j in range(n)]
 zero=(0,)*n;seen={zero:zero}
 for j,gen in enumerate(g):
  if gen in seen:continue
  old=list(seen.items());step=gen;k=1
  while step not in seen:
   # subgroup intersection only in old until period wraps
   for y,x in old:
    t=tuple((a+b)%den for a,b in zip(y,step));q=list(x);q[j]+=k
    assert t not in seen
    seen[t]=tuple(q)
   k+=1;step=tuple((a+b)%den for a,b in zip(step,gen))
  assert step in dict(old)
 assert len(seen)==int(L.det())
 return den,seen,M
x=s.Symbol('x')
def form(L,which):
 m,seen,M=qi_data(L);odd=m%2
 wlist=[None] if odd else [w for w in product((0,1),repeat=L.rows) if all(z%2==0 for z in L*s.Matrix(w)-s.Matrix(L.diagonal()).T)]
 outputs=[]
 for w in wlist:
  d=m if odd else 2*m;hist=Counter()
  for r,v in seen.items():
   a=sum(i*j for i,j in zip(r,v))
   # denominator m for odd groups, for even retain full quadratic lift
   if odd:q=(a*pow(2,-1,m))%m if m>1 else 0
   else:
    exact=sum(v[i]*int(M[i,j])*v[j] for i in range(L.rows) for j in range(L.cols))
    q=(exact-m*sum(i*j for i,j in zip(v,w)))%(2*m)
   hist[q]+=1
   if odd:assert (2*q-a)%m==0
  poly=s.Poly(sum(c*x**i for i,c in hist.items()),x,domain=s.ZZ)
  cyc=s.Poly(s.cyclotomic_poly(d,x),x,domain=s.ZZ)
  sq=(poly**2).rem(cyc)
  phase=sum(c*np.exp(2j*np.pi*i/d) for i,c in hist.items())/math.sqrt(len(seen))
  assert abs(abs(phase)-1)<1e-10
  # exact norm identity by conjugate polynomial
  conj=s.Poly(sum(c*x**((-i)%d) for i,c in hist.items()),x,domain=s.ZZ)
  assert (poly*conj).rem(cyc)==s.Poly(len(seen),x,domain=s.ZZ)
  outputs.append(dict(characteristic=w,denominator=d,histogram=[hist[i] for i in range(d)],gauss_phase=[float(phase.real),float(phase.imag)],exact_squared_sum=str(sq.as_expr())))
 return dict(name=which,order=len(seen),exponent=m,smith=[abs(int(a)) for a in smith_normal_form(L,domain=s.ZZ).diagonal() if abs(a)>1],refinements=outputs)
def gluing(G,Z):
 L=s.diag(*G); X=Z.T
 # integer ambient vector v induces dual coordinate x=Z^T v; pairing integral in direct discriminant
 assert X.T*L.inv()*X==s.eye(21)
 # test each block generator q and all pairings
 for i in range(21):
  a=0; off=0
  for B in G:
   n=B.rows;u=X[off:off+n,i]
   b=(u.T*B.inv()*u)[0]
   m=math.lcm(*[int(z.q) for z in B.inv()])
   num=int(b*m);a+=s.Rational((num*pow(2,-1,m))%m,m);off+=n
  assert a.q==1
 return int(abs(Z.det()))
def main():
 G,Z=matrices();res=[form(g,n) for g,n in zip(G,('Csaszar','Szilassi','harmonic'))]
 K=4*s.eye(3)-s.ones(3);res.append(form(K,'tetrahedron'))
 index=gluing(G,Z)
 # Multiply three exact Gauss sums in common conductor, no numerical cancellation
 d=math.lcm(*[r['refinements'][0]['denominator'] for r in res[:3]])
 cyc=s.Poly(s.cyclotomic_poly(d,x),x,domain=s.ZZ);poly=s.Poly(1,x,domain=s.ZZ)
 for r in res[:3]:
  a=r['refinements'][0];k=d//a['denominator'];poly=(poly*s.Poly(sum(c*x**(i*k) for i,c in enumerate(a['histogram'])),x,domain=s.ZZ)).rem(cyc)
 assert poly==s.Poly(index,x,domain=s.ZZ)
 out=dict(forms=res,gluing_index=index,gluing_smith=[abs(int(a)) for a in smith_normal_form(Z,domain=s.ZZ).diagonal() if abs(a)>1],ambient_pairing_checks=441,gluing_generator_quadratic_checks=21,gauss_product_exact=str(poly.as_expr()),common_conductor=d)
 (P/'results.json').write_text(json.dumps(out,indent=2)+'\n')
 for r in res:print(r['name'],r['smith'],[(q['characteristic'],q['gauss_phase']) for q in r['refinements']])
 print("metabolic gluing",index,d)
if __name__=='__main__':main()
