"""Exact rank-four monad restricted to Fermat coordinate pair lines."""
import itertools as it,json
from pathlib import Path
from collections import Counter
import sympy as s
P=Path(__file__).resolve().parent
K=s.QQ.cyclotomic_field(5);z=K.unit;assert z**5==K.one
x=s.symbols('x0:5')
src=json.loads((P/'source_aligned.json').read_text())
f=[s.Poly(s.sympify(v),*x).terms() for v in src['cubics']]
G=[s.Poly(v,*x).terms() for v in [*x[1:],x[0],-s.sympify(src['cubics'][-1])]]
F=f+[s.Poly(x[0],*x).terms()]
def evalp(poly,U,V):
 a=[K.zero]*6
 for m,c in poly:
  w=K.convert(c);d=0
  for i,k in enumerate(m):
   if k:
    if V[i]:d+=k
    w*=(U[i]+V[i])**k
  a[d]+=w
 return a
def rank(A):
 A=[row[:] for row in A];r=0
 for j in range(len(A[0])):
  pivot=next((i for i in range(r,len(A)) if A[i][j]),None)
  if pivot is None:continue
  A[r],A[pivot]=A[pivot],A[r]
  for k in range(r+1,len(A)):
   if A[k][j]:
    q=A[k][j]/A[r][j];A[k]=[a-q*b for a,b in zip(A[k],A[r])]
  r+=1
 return r
def hidden(U,V):
 k=7;n=k+2;N=2*n
 def mf(v):
  F=[[K.zero]*N for _ in range(k)]
  for i in range(k):
   for j,w in enumerate(v[:3]):F[i][i+j]=w
   for j,w in enumerate([v[3],v[4],7*v[0]]):F[i][n+i+j]=w
  return F
 X,Y=mf(U),mf(V)
 Z=[[sum((X[i][j]*Y[k0][N-1-j]-X[i][N-1-j]*Y[k0][j] for j in range(n)),K.zero) for k0 in range(k)] for i in range(k)]
 assert all(Z[i][j]==Z[j][i] for i,j in it.product(range(k),repeat=2))
 return k-rank(Z)
def test(U,V):
 g=[evalp(p,U,V) for p in G];f=[evalp(p,U,V) for p in F]
 b=[K.zero]*12;c=[K.zero]*12
 for ff,gg in zip(f,g):
  for i,j in it.product(range(6),repeat=2):
   if not ff[i] or not gg[j]:continue
   if j:b[i+j-1]+=ff[i]*gg[j]
   else:c[i]+=ff[i]*gg[j]
 assert not c[0] and all(b[i]+c[i+1]==K.zero for i in range(11)) and not any(b[3:])
 # H0(O(1)) contributes two sections to H0(X(-1)); H1(O(-2)) one.
 mat=[[f[-1][i],f[-1][i-1] if i else K.zero,b[i]] for i in range(3)]
 raw=rank(mat);h0=3-raw
 # Independent restriction for twist -2: H0(B(-2))=1, H1(A(-2))=2.
 # Twist -2, regular part for t^-1 and t^-2; omit negative powers according to degrees.
 # For B0(-2), H1(B0(-2)) dimensions1 each; source H1(A(-3)) two;
 # map from source to B0 H1: constant negative t^-1 coefficient of g/t^k.
 # First five g=U_i+V_i t; map rows [U_i,V_i]. Since embedding line genuine rank2,
 # both source H1 killed here; H0(B(-2)) alone survives kernel iff s=0. 
 g1rank=rank([[gg[0],gg[1]] for gg in g[:5]])
 assert g1rank==2
 h0m2=1-int(bool(f[-1][0] or f[-1][1]))
 # h0(V(-3))=0: middle H0 absent, source H1(O(-4)) three
 # first5 H1(O(-3)) each two, map of U_i,V_i on basis t^-1,t^-2,t^-3
 # each row [U_i,V_i,0],[0,U_i,V_i].
 q=[r for gg in g[:5] for r in [[gg[0],gg[1],K.zero],[K.zero,gg[0],gg[1]]]]
 assert rank(q)==3
 # Thus positive splitting weights bounded ≤2, multiplicities from h0(-2),h0(-1).
 # Dual twist -2: H1(O(-5)) -> H1(O(-2))^5 + H1(O(-4)).
 # Laurent multiplication by degree3 f_i and degree1 l.
 Rdual=[[ff[k] for k in range(4)] for ff in f[:5]]
 Rdual += [[f[-1][j-i] if 0<=j-i<2 else K.zero for j in range(4)] for i in range(3)]
 dualm2=4-rank(Rdual)
 assert dualm2>=0 and 2*dualm2<=h0
 splitplus=[2]*h0m2+[1]*(h0-2*h0m2)
 splitminus=[-2]*dualm2+[-1]*(h0-2*dualm2)
 splitting=sorted(splitplus+splitminus+[0]*(4-len(splitplus)-len(splitminus)))
 assert sum(splitting)==0 and len(splitting)==4
 return dict(h0_hidden=hidden(U,V),h0_Vminus1=h0,h0_Vminus2=h0m2,h0_Vminus3=0,dual_minus2=dualm2,splitting=splitting,
             positive_degrees=[2]*h0m2+[1]*(h0-2*h0m2),connecting_nonzero=bool(any(b)))
rows=[]
for m in range(5):
 a,*rest=sorted(set(range(5))-{m})
 for b in rest:
  c,d=sorted(set(rest)-{b});vals=[]
  # all 25 pair phases as independent certificate; collapse to 5 by clock action.
  for mu,nu in it.product(range(5),repeat=2):
   U=[K.zero]*5;V=U.copy();U[a]=K.one;U[b]=-z**mu;V[c]=K.one;V[d]=-z**nu
   out=test(U,V);rows.append(dict(missing=m,pairs=[[a,b],[c,d]],phases=[mu,nu],**out))
counts=Counter(r['h0_Vminus1'] for r in rows)
assert len(rows)==375 and all(v%5==0 for v in counts.values())
joint=Counter((r['h0_Vminus1'],r['h0_hidden']) for r in rows)
out=dict(joint_quotient_counts={str(k):v//5 for k,v in joint.items()},hidden_quotient_counts={str(k):v//5 for k,v in Counter(r['h0_hidden'] for r in rows).items()},visible_splitting_quotient={str(k):v//5 for k,v in Counter(tuple(r['splitting']) for r in rows).items()},raw_count=375,quotient_count=75,h0_counts=dict(counts),quotient_h0_counts={k:v//5 for k,v in counts.items()},by_missing={m:dict(Counter(r['h0_Vminus1'] for r in rows if r['missing']==m)) for m in range(5)},rows=rows)
(P/'lines.json').write_text(json.dumps(out,indent=1)+'\n');print({k:v for k,v in out.items() if k!='rows'})
