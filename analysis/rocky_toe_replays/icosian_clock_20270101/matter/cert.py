"""Exact rank and point support certificate of the full-height branch."""
from exterior import *
import exterior as E
def exactrank(cols,p):
 cols=[{i:Fraction(v)for i,v in r.items()if v}for r in cols]
 count=co.Counter(i for r in cols for i in r);piv={}
 for r in sorted(cols,key=len):
  while True:
   j=next((i for i in r if i in piv),None)
   if j is None:break
   a=r.pop(j)
   for i,b in piv[j].items():
    if (q:=r.get(i,0)-a*b):r[i]=q
    elif i in r:del r[i]
  if r:
   j=min(r,key=lambda i:count[i]);a=1/r.pop(j);piv[j]={i:b*a for i,b in r.items()}
 return len(piv)
E.rank=exactrank
res={}
d=json.load(open(Path(__file__).with_name('exterior.json')))['data']
for k,dual,t in it.product((1,2),(False,True),range(5)):
 r=gen(k,t,dual,0);assert r=={int(k):v for k,v in d[str((k,dual,t))].items()}
 res[str((k,dual,t))]=r;print(k,dual,t,flush=True)
# Locally free: both maps have full rank at all quintic points by projective modular unit-ideal certificate.
p=101;Q=sum(z**5 for z in Z)
to_mod=lambda a:s.Poly(a,*Z).as_expr()
def ppoly(v,z):
 P=s.Poly(v.subs(z,1),*[w for w in Z if w!=z]);return sum(mod(x,p)*math.prod(w**a for w,a in zip(P.gens,m))for m,x in P.terms())
minors=[s.expand(F[:,J].det())for J in it.combinations(range(9),3)]
gc=[];fc=[]
for z in Z:
 for rr,polys in ((gc,g),(fc,minors)):
  G=s.groebner([ppoly(v,z)for v in [*polys,Q]],*[w for w in Z if w!=z],modulus=p,order='grevlex')
  assert len(G.polys)==1 and G.polys[0].as_expr()==1;rr.append(1)
 print("chart",z,flush=True)
# all H2 row-zero exterior2 derived from fixed point e0. evaluation on first row residual
B,C,M=dcols(2,1,0,False);target=C.index(((0,(),(2,0,0)),(4,0,0,0,0)))
assert all(col.get(target,0)==0 for col in M)
assert E.rank(M,0)==len(C)-1
from up import up
Y=[]
for t,u in ((0,0),(1,4),(2,3)):
 a,b,mats=up(t,u);Y.append([t,u,[m.rank()for m in mats]])
assert Y==[[0,0,[1]],[1,4,[0]],[2,3,[0]]]
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(all_ranks_exact=True,ranks=res,gchart=gc,fchart=fc,point='e0',point_functional_index=target,up_ranks=Y),indent=2)+'\n')
