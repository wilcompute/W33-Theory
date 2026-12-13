"""Sparse exact polynomial cochain engine for minimum-order higher Yukawa coefficients."""
from pathlib import Path
# Load ideal setup, but not the evaluation loop of the earlier interpolation.
exec(Path(__file__).with_name('toe_20261213_higher_yukawa_ideal.py').read_text(encoding='utf-8').split('\nentry=')[0])
entry=[(0,2),(1,2)] if d==2 else [(2,2)]
def mono(A,B):
 c=tuple(sorted(A+B))
 if sum(i<4 for i in c)>1 or sum(i>=10 for i in c)>1 or sum(4<=i<10 for i in c)>d:return None
 return c
def accum_poly(out,k,v):
 if v:out[k]=addmat((1,out.get(k,{})),(1,v))
def poly_product(A,B,mult):
 out={}
 for a,u in A.items():
  for b,v in B.items():
   k=mono(a,b)
   if k is None:continue
   w=mult(u,v)
   if w:accum_poly(out,k,w)
 return {k:v for k,v in out.items() if v}
def addpolys(*args):
 out={}
 for A in args:
  for k,v in A.items():accum_poly(out,k,v)
 return {k:v for k,v in out.items() if v}
def primitive_poly(A,K):
 out={}
 for k,v in A.items():
  q=rawprim(v,K);q={ij:x for ij,x in q.items() if not zero(x)}
  if q:out[k]=q
 return out
As=[{}, {(i,):v for i,v in enumerate(aa+ff+rr)}]
for k in range(2,n+1):
 obs=addpolys(*(poly_product(As[i],As[k-i],productmat) for i in range(1,k)))
 As.append(primitive_poly(obs,lambda q:line(*q)))
 print('A',k,len(As[-1]),flush=True)
def module(start,K,lifter):
 Ws=[{m:lifter(A) for m,A in aa.items()} for aa in As]
 jets=[{():start}]
 for k in range(1,n+1):
  obs=addpolys(*(poly_product(Ws[i],jets[k-i],lambda A,B:ob(A,B,K)) for i in range(1,k+1)))
  jets.append(primitive_poly(obs,K))
  print('module',str(list(start)),k,len(jets[-1]),flush=True)
 return jets
matter={i:module(starts[i],dK,dual) for i in sorted({i for ij in entry for i in ij})}
higgs=module(h0,deg2,liftw)
coeffs=[]
for i,j in entry:
 out={}
 for l in range(n+1):
  for m in range(n+1-l):
   k=n-l-m
   for a,A in matter[i][l].items():
    for b,B in matter[j][m].items():
     u=mono(a,b)
     if u is None:continue
     for c,C in higgs[k].items():
      v=mono(u,c)
      if v is None or len(v)!=n:continue
      # Exactly one top and reverse, d lower.
      if sum(t<4 for t in v)!=1 or sum(t>=10 for t in v)!=1:continue
      q=cup(A,B,C)
      if not zero(q):
       val=sum(P(q,(0,0,0,0))[1].values())
       if val:
        z=idx[v[0],tuple(t-4 for t in v[1:-1]),v[-1]-10]
        out[z]=out.get(z,0)+val
 coeffs.append({k:Fraction(v) for k,v in out.items() if v})
 print('entry',i,j,'nonzero',len(coeffs[-1]),flush=True)
rest=[reduce0(c) for c in coeffs]
out=dict(order=n,entries=entry,monomials=len(coords),quadratic_ideal_rank=len(basis),quotient_dimension=len(coords)-len(basis),
 nonzero_polynomial_coefficients=list(map(len,coeffs)),remainder_nonzero_coefficients=list(map(len,rest)),
 ideal_membership=[not r for r in rest],coefficients=[{str(k):str(v) for k,v in c.items()} for c in coeffs],
 remainder=[{str(k):str(v) for k,v in c.items()} for c in rest],
 scope='exact sparse polynomial cochain recursion, minimal charge-required order for entries with one/two matter3 classes; one shifted insertion makes result independent of F. Necessary quadratic ideal membership proves vanishing at this order only.')
print({k:v for k,v in out.items() if k not in ('coefficients','remainder')},flush=True)
(Path(__file__).resolve().parents[1]/'data'/('toe_20261213_yukawa_ideal_sparse_order'+str(n)+'.json')).write_text(json.dumps(out,indent=2),encoding='utf-8')
