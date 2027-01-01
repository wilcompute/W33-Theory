"""Conic-class residue degree and explicit degeneration of the same determinant numerators."""
import itertools as it
from pathlib import Path
import json, math
from collections import defaultdict
import sympy as s
P=Path(__file__).resolve().parent

# integer polynomial helper for top-Chern integration
def add(a,b):
 c=defaultdict(int,a)
 for k,v in b.items():c[k]+=v
 return {k:v for k,v in c.items() if v}
def neg(a):return {k:-v for k,v in a.items()}
def mul(a,b):
 c=defaultdict(int)
 for k,v in a.items():
  for l,w in b.items():c[tuple(i+j for i,j in zip(k,l))]+=v*w
 return {k:v for k,v in c.items() if v}
def weights(n):return [(i,j,n-i-j)for i in range(n+1)for j in range(n-i+1)]
N=11;unit={(0,)*4:1}
X=[{tuple(int(i==j)for i in range(4)):1}for j in range(4)]
def lin(w):return {tuple(int(i==j)for i in range(4)):v for j,v in enumerate(w)if v}
def chern():
 c=[unit]+[{}for _ in range(N)]
 for w in weights(5):
  p=lin((*w,0))
  for i in range(N,0,-1):c[i]=add(c[i],mul(c[i-1],p))
 for w in weights(3):
  # 1/(1+(w-b)t) recursively
  p=lin((*w,-1))
  for i in range(1,N+1):c[i]=add(c[i],neg(mul(c[i-1],p)))
 # π_* b^{5+k}=(-1)^k h_k(Sym² S*).
 h=[unit]+[{} for _ in range(6)]
 for w in weights(2):
  p=lin((*w,0))
  for i in range(1,7): h[i]=add(h[i],neg(mul(h[i-1],p)))
 out={}
 for m,v in c[11].items():
  if m[3]<5:continue
  out=add(out,mul({(*m[:3],0):v},h[m[3]-5]))
 for i,j in it.combinations(range(3),2): out=mul(out,add(X[i],neg(X[j])))
 assert out.get((4,3,2,0))==609250
 return dict(conic_count=out[(4,3,2,0)],quotient_if_free=out[(4,3,2,0)]//5,c1_rank11_equation=[25,10],canonical=[-9,-6],residue=[16,4],smooth_normalized_Pfaffian_class=[20,10],discriminant=[2,3],regular_adjugate_class=[40,40],difference_in_discriminants=12)

x=s.symbols('x0:5');a,b,c,d=x[1:]
src=[s.sympify(z)for z in json.loads((P/'source_aligned.json').read_text(encoding='utf-8'))['cubics']]
z,e=s.symbols('z e')
n=7;F=s.zeros(n,2*(n+2));J=s.zeros(2*(n+2))
for i in range(n):
 for j,xx in enumerate((x[1],x[2],x[3])):F[i,i+j]=xx
 for j,xx in enumerate((x[4],x[0],7*x[1])):F[i,n+2+i+j]=xx
for i in range(n+2):J[i,2*(n+2)-1-i]=1;J[2*(n+2)-1-i,i]=-1
G=J*F.T;assert F*G==s.zeros(n)
def pos(poly,h):
 return s.Add(*(co*z**(j-h) for (j,),co in s.Poly(poly,z).terms() if j>=h))
def conv(U,V,W,mode='smooth'):
 # x=Us^2+Vst+Wt^2; in affine s=1, z=t/s.
 if mode=='rank2':
  W=[e*t for t in W]
 elif mode=='rank1':
  V=[e*t for t in V];W=[e*t for t in W]
 return dict(zip(x,[a+b*z+c*z*z for a,b,c in zip(U,V,W)]))
def visible_mat(sub):
 f=[s.expand(x0.subs(sub,simultaneous=True))for x0 in src]+[sub[x[0]]]
 gg=[sub[xx]for xx in x[1:]]+[sub[x[0]],-f[4]]
 # 4 middle H0 sections (O(3)), 2 source H1 representatives O(-3)
 cols=[s.expand(sub[x[0]]*z**j)for j in range(4)]
 for h in (1,2):
  col=s.expand(sum(fi*pos(gi,h)for fi,gi in zip(f,gg)));assert s.Poly(col,z).degree()<=5
  cols.append(col)
 return s.Matrix(6,6,lambda i,j:s.Poly(cols[j],z).nth(i))
def hidden_mat(sub):
 f=F.subs(sub,simultaneous=True);g=G.subs(sub,simultaneous=True)
 # direct connecting map; each of 7*2 source copies contributes target degree<=1
 cols=[]
 for j in range(n):
  for h in (1,2):
   v=f*s.Matrix([pos(poly,h) for poly in g[:,j]])
   v=[s.expand(q)for q in v]
   assert all(s.Poly(q,z).degree()<=1 for q in v)
   cols.append([s.Poly(q,z).nth(k)for q in v for k in (0,1)])
 return s.Matrix(2*n,2*n,lambda i,j:cols[j][i])
def val(det):
 pp=s.Poly(det,e)
 if pp.is_zero:return None
 return min(ee[0] for ee,co in pp.terms())
def line_dets(U,V):
 sub=dict(zip(x,[u+z*v for u,v in zip(U,V)]))
 f=[s.expand(q.subs(sub,simultaneous=True))for q in src]+[sub[x[0]]]
 g=[sub[xx]for xx in x[1:]]+[sub[x[0]],-f[4]]
 c=s.expand(sum(fi*pos(gi,1)for fi,gi in zip(f,g)))
 dv=s.Matrix(3,3,lambda i,j:s.Poly([sub[x[0]],sub[x[0]]*z,c][j],z).nth(i)).det()
 hd=F.subs(dict(zip(x,U)))*J*F.subs(dict(zip(x,V))).T
 return dv,hd.det(),hd
def det_control(U,V,W):
 sub=conv(U,V,W,'rank2');M=visible_mat(sub);N=hidden_mat(sub)
 uv,huv,A=line_dets(U,V);uw,huw,B=line_dets(U,W);vw,hvw,C=line_dets(V,W)
 order=[2*i for i in range(n)]+[2*i+1 for i in range(n)]
 assert N.extract(order,order)==A.row_join(e*B).col_join((e*B).row_join(e*C))
 # Scale high rows (3,4,5) and high columns as described in report.
 # Remove the regular degree<=3 part of g6/z² from the second connecting column.
 f5=s.Poly(src[4].subs(sub,simultaneous=True),z)
 M2=M.copy()
 M2[:,5]+=sum((f5.nth(k+2)*M[:,k]for k in range(4)),s.zeros(6,1))
 M2[:,5]=M2[:,5]/e;M2[:,3]=e*M2[:,3]
 M2[4,:]=M2[4,:]/e;M2[5,:]=M2[5,:]/e**2
 lim=M2[:,[0,1,4,2,3,5]].applyfunc(lambda q:s.cancel(q).subs(e,0))
 assert lim[3:6,0:3]==s.zeros(3)
 assert lim[:3,:3].det()==uv and lim[3:,3:].det()==vw
 vd=s.expand(M.det(method='domain-ge'));hd=s.expand(N.det(method='domain-ge'))
 assert val(vd)==3 and val(hd)==7
 assert s.Poly(vd,e).nth(3)==uv*vw and s.Poly(hd,e).nth(7)==huv*hvw
 return dict(frame=[U,V,W],component_line_determinants=[[str(uv),str(huv)],[str(vw),str(hvw)]],exact_leading_factorization=True,degree_visible=s.Poly(vd,e).degree(),degree_hidden=s.Poly(hd,e).degree(),visible_valuation=val(vd),hidden_valuation=val(hd),visible_coeffs=[str(c)for c in s.Poly(vd,e).all_coeffs()],hidden_coeffs=[str(c)for c in s.Poly(hd,e).all_coeffs()])
if __name__=='__main__':
 out=chern();print(out,flush=True)
 controls=[]
 for U,V,W in [([1,2,1,-1,0],[0,1,2,1,-1],[2,0,1,2,1]),([1,1,-1,2,1],[-1,0,1,-2,2],[2,-1,1,0,2]),([1,0,1,2,3],[1,1,2,3,4],[2,3,1,1,1])]:
  r=det_control(U,V,W);controls.append(r);print({k:v for k,v in r.items()if 'coeffs' not in k},flush=True)
 out['degenerations']=controls
 (P/'conic.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
