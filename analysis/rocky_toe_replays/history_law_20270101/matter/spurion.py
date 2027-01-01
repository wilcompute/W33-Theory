"""Exact first-order Higgs-preserving deformations at Pass13198 aligned rational point."""
from functools import lru_cache
from pathlib import Path
import itertools as it,json
import sympy as s
P=Path(__file__).resolve().parent
x=s.symbols('x1:5')
@lru_cache(None)
def mon(d,c):
 if d<0:return ()
 return tuple(t for t in it.product(range(d+1),repeat=4) if sum(t)==d and sum((i+1)*a for i,a in enumerate(t))%5==c%5)
def poly(t):return s.prod(a**b for a,b in zip(x,t))
def coeff(p,mons):
 p=s.Poly(s.expand(p),*x)
 return [p.coeff_monomial(m) for m in mons]
src=json.loads((P/'source_aligned.json').read_text())
f=list(map(s.sympify,src['cubics']))+[s.sympify(src['quintic'])]
ch=[0,4,3,2,1,0];deg=[3]*5+[5]
assert s.expand(sum(a*b for a,b in zip(x,f)))==0
assert s.groebner(f,*x,domain=s.QQ,order='grevlex').is_zero_dimensional
# Hoppe stability of SU(4) monad on cover (compare prior rational stable witness).
all3=sum([mon(3,c) for c in range(5)],())
all2=sum([mon(2,c) for c in range(5)],())
cubic_rank=s.Matrix([coeff(v,all3) for v in f[:5]]).rank()
cols=[]
for i,j in it.combinations(range(5),2):
 v=[0]*5;v[i]=f[j];v[j]=-f[i];cols.append(v)
for m in all2:cols.append([a*poly(m) for a in x]+[0])
S=s.Matrix([sum([coeff(v,all3) for v in col],[]) for col in cols]);sr=S.rank()
assert cubic_rank==5 and sr==20

def rows(c,d,F=f):
 T=mon(d,c)
 labs=[(i,m) for i,h in enumerate(ch) for m in mon(d-deg[i],c-h)]
 return s.Matrix([coeff(F[i]*poly(m),T) for i,m in labs]),labs
def basis(c):
 A,_=rows(c,3)
 piv=set(A.rref()[1]);return [m for i,m in enumerate(mon(3,c)) if i not in piv]
B={t:basis(t) for t in range(5)}
assert all(len(v)==3 for v in B.values())
N={}
for c in range(5):
 A,_=rows(c,6);ns=A.nullspace()
 assert len(ns)==int(c in (0,4))
 if ns:
  la=ns[0];k=next(i for i,v in enumerate(la) if v);la=la/la[k];N[c]=(la,k)
variations=[]
for i,j in it.combinations(range(4),2):
 for m in mon(2,-1-i-j):
  v=[0]*6;v[i]=poly(m)*x[j];v[j]=-poly(m)*x[i]
  omitted=(i,j)==(0,2) and m==(2,0,0,0)
  variations.append((f'A{i+1}{j+1}:{poly(m)}',v,omitted))
for i,d in [(4,3),(5,5)]:
 for m in mon(d,ch[i]):
  v=[0]*6;v[i]=poly(m)
  omitted=i==4 and m==(2,0,0,1)
  variations.append((f'f{i}:{poly(m)}',v,omitted))
def add(a,b):return tuple(i+j for i,j in zip(a,b))
def table(c,u,v,la):return s.Matrix([[la[mon(6,c).index(add(i,j))] for j in B[v]] for i in B[u]])
# aligned assignment sh=1, a=h=2: up (3,1)->4, neutrino (0,4)->4
U=table(4,3,1,N[4][0]);Nu=table(4,0,4,N[4][0]);assert U.rank()==1 and Nu==s.zeros(3)
L=s.Matrix.hstack(*U.T.nullspace());R=s.Matrix.hstack(*U.nullspace())

def test(keep_zeros):
 vs=[v for v in variations if not(keep_zeros and v[2])];n=len(vs);n0=len(mon(6,0));n4=len(mon(6,4))
 eq=[]
 for c,(la,k) in N.items():
  A,labs=rows(c,6);T=mon(6,c);D=[]
  for name,df,omit in vs:
   D.append(s.Matrix([sum(a*b for a,b in zip(coeff(df[i]*poly(m),T),la)) for i,m in labs]))
  D=s.Matrix.hstack(*D); Z=s.zeros(A.rows,n0 if c==4 else n4)
  eq.append(D.row_join(Z).row_join(A) if c==4 else D.row_join(A).row_join(Z))
  fix=s.zeros(1,n+n0+n4);fix[0,n+(n0 if c==4 else 0)+k]=1;eq.append(fix)
 M=s.Matrix.vstack(*eq);ker=M.nullspace();Kmat=s.Matrix.hstack(*ker)
 assert M*Kmat==s.zeros(M.rows,Kmat.cols)
 out={}
 for name,c,u,v in [('up',4,3,1),('down',0,3,2),('lepton',0,0,0),('neutrino',4,0,4)]:
  Y=table(c,u,v,N[c][0]); rank=Y.rank()
  L=s.Matrix.hstack(*Y.T.nullspace());R=s.Matrix.hstack(*Y.nullspace())
  projected=[];raw=[];mixleft=[];mixright=[]
  for z in ker:
   l=z[n+n0:,0] if c==4 else z[n:n+n0,0]
   dy=table(c,u,v,l);raw.append(s.Matrix(list(dy)));projected.append(s.Matrix(list(L.T*dy*R)))
   mixleft.append(s.Matrix(list(L.T*dy)));mixright.append(s.Matrix(list(dy*R)))
  out[name]={'tree_rank':rank,'raw_derivative_dimension':s.Matrix.hstack(*raw).rank(),
   'light_to_light_derivative_dimension':s.Matrix.hstack(*projected).rank(),
   'left_null_derivative_dimension':s.Matrix.hstack(*mixleft).rank(),
   'right_null_derivative_dimension':s.Matrix.hstack(*mixright).rank()}
 # Compare local heavy-doublet alignment: derivative of the joined left map, projected to its left/right nullspaces.
 Y0=table(4,3,1,N[4][0]).row_join(table(0,3,2,N[0][0]));assert Y0.rank()==1
 L=s.Matrix.hstack(*Y0.T.nullspace());R=s.Matrix.hstack(*Y0.nullspace());vv=[]
 for z in ker:
  up=table(4,3,1,z[n+n0:,0]);dn=table(0,3,2,z[n:n+n0,0])
  vv.append(s.Matrix(list(L.T*up.row_join(dn)*R)))
 return dict(keep_two_zeros=keep_zeros,parameters=n,tangent_dimension=len(ker),derivatives=out,heavy_quark_joint_map_rank=1,heavy_quark_alignment_break_derivative_dimension=s.Matrix.hstack(*vv).rank())
out=[test(True),test(False)]
(P/"spurion.json").write_text(json.dumps(out,indent=2)+chr(10))
print(json.dumps(out,indent=2))
