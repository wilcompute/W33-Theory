"""Rational seven-term monad: local 10*bar obstruction at fat torn points."""
from pathlib import Path
import itertools as it, json
import numpy as np
import sympy as s
# independent read-only combinatorics from the previous supported-family comparator
W=[0,1,2,0,1,2];Z=[tuple(int(i==j) for j in range(6)) for i in range(6)]
SUP=[(0,1,0,3,0),(0,2,0,0,2),(1,0,1,0,2),(0,0,0,0,4),(0,0,0,3,1),(0,0,1,1,2),(0,1,0,0,3)]
def mon(d,n=6):
 if d<0:return []
 if n==1:return [(d,)]
 return [(i,)+m for i in range(d+1) for m in mon(d-i,n-1)]
MO={d:mon(d)for d in range(9)}
def wt(m):return sum(a*b for a,b in zip(m,W))%3
def mc(d,c,slice=False):return [m for m in MO.get(d,[]) if wt(m)==c%3 and(not slice or m[0]==0)]
def add(m,n):return tuple(x+y for x,y in zip(m,n))
def poly(M,v):return {m:s.Rational(x)for m,x in zip(M,v)if x}
def plus(*fs):
 o={}
 for c,f in fs:
  for m,x in f.items():o[m]=o.get(m,0)+c*x
 return {m:x for m,x in o.items()if x}
def mul(f,g):
 o={}
 for m,x in f.items():
  for n,y in g.items():q=add(m,n);o[q]=o.get(q,0)+x*y
 return {m:x for m,x in o.items()if x}
def null(A):return A.nullspace()
def rrvec(N,r,n):
 return sum((int(c)*b for c,b in zip(r.integers(-3,4,len(N)),N)),s.zeros(n,1))
def fixture(seed):
 r=np.random.default_rng(seed);F={(0,)+m:int(c)for m,c in zip(SUP,r.integers(1,7,size=7))}
 def kill(d,c):
  A,B=mc(d,c,True),mc(4-d,2-c,True)
  return A,null(s.Matrix(len(B),len(A),lambda i,j:F.get(add(A[j],B[i]),0)))
 K=[kill(2,1-W[i]) for i in range(6)]
 T=mc(3,1,True);ix={m:j for j,m in enumerate(T)};cols=[];lab=[]
 for i in range(1,6):
  M,N=K[i]
  for j,b in enumerate(N):
   v=s.zeros(len(T),1)
   for m,c in zip(M,b):v[ix[add(m,Z[i])]]+=c
   cols.append(v);lab.append((i,j))
 N=null(s.Matrix.hstack(*cols));y=rrvec(N,r,len(cols))
 f=[poly(K[0][0],rrvec(K[0][1],r,len(K[0][0])))]
 for i in range(1,6):f.append(poly(K[i][0],sum((y[a]*K[i][1][j]for a,(k,j)in enumerate(lab)if k==i),s.zeros(len(K[i][0]),1))))
 h=[poly(mc(1,1-W[i]),[int(c)for c in r.integers(-3,4,len(mc(1,1-W[i])))])for i in range(6)]
 f=[plus((1,fi),(1,mul({Z[0]:1},hi)))for fi,hi in zip(f,h)]+[{Z[0]:1}]
 g=[{z:1}for z in Z]+[plus((-1,f[0]),*[(-1,mul({Z[i]:1},h[i]))for i in range(1,6)])]
 assert not plus(*[(1,mul(fi,gi))for fi,gi in zip(f,g)])
 M,N=kill(3,0);polys=[plus((1,poly(M,rrvec(N,r,len(M)))),(1,mul({Z[0]:1},poly(mc(2,0),[int(c)for c in r.integers(-3,4,len(mc(2,0)))]))))for _ in (0,1)]
 return F,f,g,polys
def peval(f,j,deg):return f.get(tuple(deg if i==j else 0 for i in range(6)),s.S(0))
def bars(f,g,c,polys):
 shift=[-w for w in W]+[-1];db=[0]*6+[1]
 ix=[(i,m)for i,(b,t)in enumerate(zip(db,shift))for m in mc(2+b,c-t+1)]
 tgt=mc(4,c+2);tid={m:i for i,m in enumerate(tgt)};idx={x:i for i,x in enumerate(ix)}
 A=s.zeros(len(tgt),len(ix))
 for j,(i,m)in enumerate(ix):
  for n,u in f[i].items():A[tid[add(m,n)],j]+=u
 N=null(A); B=[]
 for i,j in it.combinations(range(7),2):
  for m in mc(db[i]+db[j],c-shift[i]-shift[j]):
   v=s.zeros(len(ix),1)
   for n,a in f[i].items():v[idx[j,add(m,n)]]+=a
   for n,a in f[j].items():v[idx[i,add(m,n)]]-=a
   B.append(v)
 for m in mc(1,c+1):
  v=s.zeros(len(ix),1)
  for i,gi in enumerate(g):
   for n,a in gi.items():v[idx[i,add(m,n)]]+=a
  B.append(v)
 B=s.Matrix.hstack(*B)
 assert A*B==s.zeros(A.rows,B.cols)
 
 return ix,N,B.rank()
def local(f,g,j,ix,N):
 gp=s.Matrix([peval(gi,j,1 if i<6 else 2)for i,gi in enumerate(g)])
 df=s.zeros(7,5)
 for i,fi in enumerate(f):
  for k,l in enumerate(a for a in range(6)if a!=j):
   # monomial x_j^(degree−1) x_l
   m=add(tuple((1 if i<6 else 0)if a==j else 0 for a in range(6)),Z[l]);df[i,k]=fi.get(m,0)
 assert df.T*gp==s.zeros(5,1)
 E=s.zeros(7,len(ix))
 for k,(i,m)in enumerate(ix):
  if m==tuple((2 if i<6 else 3) if a==j else 0 for a in range(6)):E[i,k]=1
 V=E*s.Matrix.hstack(*N);assert df.T*V==s.zeros(5,len(N))
 rank=s.Matrix.hstack(gp,V).rank()-1
 good=next((k for k in range(V.cols) if s.Matrix.hstack(gp,V[:,k]).rank()==2),None)
 return dict(derivative_rank=df.rank(),residue_rank=rank,witness=[str(q)for q in V[:,good]]if good is not None else [],g=[str(q)for q in gp],syzygy=[(i,list(m),str(v))for (i,m),v in zip(ix,N[good])if v]if good is not None else [])
def expr(f,z):return sum((v*s.prod(t**e for t,e in zip(z,m))for m,v in f.items()),s.S(0))
def hilbert(f,polys,j):
 z=s.symbols('z0:6'); zz=z[1:]
 G=s.groebner([expr(fi,z).subs(z[0],0)for fi in f[:6]],*zz,order='grevlex')
 LM=[tuple(p.LM(order=G.order).exponents)for p in G.polys]
 hf=[sum(not any(all(a>=b for a,b in zip(m,k))for k in LM)for m in mon(d,5))for d in range(13)]
 # exact Hilbert function by monomial ideal; dimension via supports of generators
 support=[set(i for i,a in enumerate(m)if a)for m in LM]
 dim=max(len(S)for i in range(6)for S in map(set,it.combinations(range(5),i))if not any(t<=S for t in support))
 H=s.groebner([expr(fi,z).subs(z[0],0)for fi in f[:6]+polys],*zz,order='grevlex')
 HL=[tuple(p.LM(order=H.order).exponents)for p in H.polys]; 
 dim2=max(len(S)for i in range(6)for S in map(set,it.combinations(range(5),i))if not any(t<=S for t in [set(i for i,a in enumerate(m)if a)for m in HL]))
 return dict(hilbert=hf,affine_cone_dimension=dim,tear_projective_dimension=dim-1,intersection_cone_dimension=dim2,leading_monomials=LM)
def witness(f,g,j,ix,N):
 z=s.symbols('z0:6');vars=[z[a]for a in range(1,6)if a!=j];subs={z[0]:0,z[j]:1}
 G=s.groebner([expr(fi,z).subs(subs)for fi in f],*vars,order='grevlex')
 gr=[expr(gi,z).subs(subs)for gi in g];assert gr[j]==1
 for v in N:
  u=[expr({m:vv for (k,m),vv in zip(ix,v)if k==i and vv},z).subs(subs)for i in range(7)]
  u=[G.reduce(s.expand(ui-u[j]*gi))[1]for ui,gi in zip(u,gr)]
  if any(u):
   m=tuple(2 if a==j else 0 for a in range(6));t=(2*W[j]-1)%3
   assert t==0
   return dict(ten_monomial=list(m),ten_sector=t,bar_sector=0,product_residue=[str(w)for w in u],bar_syzygy=[(i,list(k),str(d))for(i,k),d in zip(ix,v)if d],affine_groebner=[str(p.as_expr())for p in G.polys])
 raise AssertionError("no nonzero witness")
def main():
 F,f,g,polys=fixture(1); BN=[bars(f,g,c,polys)for c in range(3)]
 dims=[len(N)-b for ix,N,b in BN];assert dims==[3,3,3]
 ideal=hilbert(f,polys,1);assert ideal['tear_projective_dimension']==0 and ideal['intersection_cone_dimension']==0
 ix,N,b=BN[0];j=5
 assert all(peval(fi,j,2 if i<6 else 1)==0 for i,fi in enumerate(f))
 W0=witness(f,g,j,ix,N)
 print('ambient bar dimensions',dims,'tear',ideal['tear_projective_dimension'],'product residue',W0['product_residue'],flush=True)
 Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='rational supported fixture; smooth/free CY not certified; exact local cup obstruction',seed=1,ambient_bar_dimensions=dims,ideal=ideal,patch=5,witness=W0),indent=2)+'\n')
if __name__=='__main__':main()
