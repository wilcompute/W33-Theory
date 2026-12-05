"""Equal-gap Casimir completion, formal and finite-spin fourth-order checks."""
from fractions import Fraction as Q
import itertools as it,collections as co,math,json
from pathlib import Path

def casimir(S):
 K=S*(S+1);P=[((m,)*4,0) for m in range(-S,S+1)];PS=set(P)
 def gap(z):x,a=z;return sum(x[i]!=x[i-1] for i in range(4))+2*a.bit_count()
 def adj(z):
  x,a=z
  for i,m in enumerate(x):
   for d,w in [(1,Q(S-m,K)),(-1,Q(S+m))]:
    if w:y=list(x);y[i]+=d;yield (tuple(y),a),w
   if m:yield (x,a^(1<<i)),Q(2*m if a>>i&1 else m,K if not a>>i&1 else 1)
 def step(v,den=1,term=False):
  w=co.defaultdict(Q)
  for x,a in v.items():
   for y,b in adj(x):
    if (y in PS)==term:w[y]+=a*b/(1 if term else gap(y)**den)
  return w
 diag=[]
 for p in P:
  v={p:Q(1)};a=step(step(v),term=True);b=step(step(v,2),term=True);c=step(step(step(step(v))),term=True)
  assert a[p]==4 and len([x for x in a if a[x]])==1
  assert b[p]==2
  diag.append(4*b[p]-c[p]);m=p[0][0]
  if m<S:assert c[((m+1,)*4,0)]/Q(S-m,K)**4==Q(5,2)
 c0=diag[S];c2=diag[S+1]-c0
 if S>=2:
  d4=(diag[S+2]-c0-4*c2)/12;d2=c2-d4
  assert all(z==c0+d2*m*m+d4*m**4 for m,z in zip(range(-S,S+1),diag))
 else:d2=c2;d4=None
 return dict(S=S,diag=list(map(str,diag)),diag_c0=str(c0),diag_m2=str(d2),diag_m4=str(d4),J='5/2',U_uniform_quadratic=str(d2/2),g2=math.sqrt(float(d2/10)) if d2>=0 else None)

def symbolic():
 import sympy as sp
 m,u=sp.symbols('m u');P={((j,)*4,0) for j in range(-4,5)};p=((0,)*4,0)
 def D(z):x,a=z;return sum(x[i]!=x[i-1] for i in range(4))+2*a.bit_count()
 def adj(z):
  x,a=z
  for i,k in enumerate(x):
   for d,w in [(1,1),(-1,1-u*(m+k)*(m+k-1))]:
    y=list(x);y[i]+=d;yield (tuple(y),a),w
   yield (x,a^(1<<i)),(2*u*(m+k) if a>>i&1 else m+k)
 def step(v,den=1,term=False):
  w=co.defaultdict(lambda:0)
  for x,a in v.items():
   for y,b in adj(x):
    if (y in P)==term:w[y]+=a*b/(1 if term else D(y)**den)
  return {y:sp.expand(b) for y,b in w.items()}
 v={p:sp.S.One};A=step(step(v),term=True);B=step(step(v,2),term=True);C=step(step(step(step(v))),term=True)
 assert A[p]==4 and B[p]==2 and C[((1,)*4,0)]==sp.Rational(5,2)
 assert sp.expand(8-C[p]-(-sp.Rational(5,3)+u+(sp.Rational(10,3)*u-sp.Rational(4,3)*u*u)*m*m+u*u*m**4/3))==0
 return dict(A=str(A[p]),B=str(B[p]),H4diag=str(sp.factor(8-C[p])),J=str(C[((1,)*4,0)]))
if __name__=='__main__':
 out=dict(symbolic=symbolic(),finite=[casimir(S) for S in (1,2,3,4,8,16,32,40)]);print(json.dumps(out,indent=2));(Path(__file__).resolve().parents[1]/'data/toe_20261204_casimir_completion.json').write_text(json.dumps(out,indent=2)+'\n')
