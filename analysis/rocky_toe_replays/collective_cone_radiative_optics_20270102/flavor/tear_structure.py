"""Exact fixed-tear algebra and rank-three scalar-source obstruction."""
from pathlib import Path
import json
from tear_reference import *

def qb(G,var):
 lm=[tuple(p.LM(order=G.order).exponents)for p in G.polys]
 # A pure power of each coordinate bounds all standard monomials.
 bounds=[min(m[i]for m in lm if m[i]>0 and sum(m)==m[i]) for i in range(len(var))]
 M=[m for m in it.product(*(range(b)for b in bounds)) if not any(all(a>=b for a,b in zip(m,k))for k in lm)]
 return sorted(M,key=lambda m:(sum(m),m))

def coords(G,var,M,p):
 q=s.Poly(G.reduce(s.expand(p))[1],*var)
 return s.Matrix([q.coeff_monomial(m)for m in M])
def matrix_rows(M):
 return [[str(v) for v in M.row(i)]for i in range(M.rows)]

def run(seed=1):
 F,f,g,p=fixture(seed);z=s.symbols('z0:6');var=z[2:];subs={z[0]:0,z[1]:1-sum(z[2:])}
 ls=[expr(fi,z).subs(subs).expand()for fi in f];fs=[ls[0]]+[ls[i]-ls[1]for i in (2,3,4,5)]
 G=s.groebner(fs,*var,order='grevlex')
 M=qb(G,var);mb=[s.prod(x**a for x,a in zip(var,m))for m in M];N=len(M)
 assert N==9 and hilbert(f,p,seed)['hilbert'][2:]==[9]*11
 def vec(p):return coords(G,var,M,p)
 def vm(m):return vec(expr({m:1},z).subs(subs))
 T4=[(0,)+m for m in mon(4,5)];P=s.Matrix.hstack(*[vm(m)for m in T4]);r=s.Matrix([F.get(m,0)for m in T4])
 lam=P.T.gauss_jordan_solve(r)[0];assert P.T*lam==r and P.rank()==9
 A=s.Matrix(9,9,lambda i,j:(lam.T*vec(mb[i]*mb[j]))[0]);assert A.rank()==7
 matrices=[s.Matrix.hstack(*[vec(x*b)for b in mb])for x in var]
 separator=sum(((i+1)*m for i,m in enumerate(matrices)),s.zeros(9));char=s.factor(separator.charpoly().as_expr())
 local=[]
 for eig,dim in sorted(separator.eigenvals().items()):
  L=s.Matrix.hstack(*((separator-eig*s.eye(9))**dim).nullspace());assert L.cols==dim
  point=[s.trace(L.gauss_jordan_solve(m*L)[0])/dim for m in matrices]
  Soc=s.Matrix.vstack(*[(m-v*s.eye(9))*L for m,v in zip(matrices,point)]).nullspace()
  local.append(dict(separator=str(eig),dimension=dim,point=[str(x)for x in point],socle_dimension=len(Soc),actual_trace_rank=(A*L).rank(),scalar_trace_rank_upper=dim-len(Soc)+1))
 assert [(a['dimension'],a['socle_dimension'],a['actual_trace_rank']) for a in local]==[(2,1,2),(7,3,5)]
 # Effective scalar functional must annihilate cubic relations and wrong deck weights.
 lin=[expr({(0,)+m:1},z).subs(subs)for m in mon(1,5)]
 B=s.Matrix.hstack(*[vec(expr(P,z).subs(subs)*l)for P in p for l in lin])
 assert B.rank()==8 and B.T*lam==s.zeros(B.cols,1)
 W0=s.Matrix.hstack(*[vm(m)for m in T4 if wt(m)!=2]);allowed=s.Matrix.hstack(B,W0).T.nullspace();assert len(allowed)==1
 # Local deck-equivariant trivializations at e4, e5. Unit chart factors are disjoint by dimensions above.
 charts=[]
 for j in (4,5):
  vi=[i for i in range(1,6)if i!=j];vv=[z[i]for i in vi];ss={z[0]:0,z[j]:1}
  J=s.groebner([expr(fi,z).subs(ss)for fi in f],*vv,order='grevlex')
  mm=qb(J,vv);bb=[s.prod(x**a for x,a in zip(vv,m))for m in mm]
  weights=[sum((W[i]-W[j])*a for i,a in zip(vi,m))%3 for m in mm]
  mats=[s.Matrix.hstack(*[coords(J,vv,mm,x*b)for b in bb])for x in vv]
  Soc=s.Matrix.hstack(*s.Matrix.vstack(*mats).nullspace())
  ssoc=[];basis=[]
  for c in range(3):
   rows=[list(Soc[k,:])for k,x in enumerate(weights)if x!=c]
   N0=s.Matrix(rows).nullspace()if rows else s.eye(Soc.cols).columnspace()
   ssoc.append(len(N0))
   basis.append([str(s.expand(sum(a*b for a,b in zip(Soc*v,bb))))for v in N0])
  charts.append(dict(point=j,length=len(mm),weights=[weights.count(c)for c in range(3)],socle_weights=ssoc,socle_by_character=basis,physical_ten_sector_lengths=[weights.count((c+1-2*W[j])%3)for c in range(3)]))
 assert charts[0]['socle_weights']==[0,1,0] and charts[1]['socle_weights']==[1,1,1]
 # e5: degree-four trace weight 2 becomes invariant in z5 chart. Its weight1,2 socle annihilates every deck-correct trace.
 assert (2-4*W[5])%3==0
 # In homogeneous degree two, class 10_c has weight c+1; at e5 it has local character c.
 assert all((c+1-2*W[5])%3==c for c in range(3))
 # Physical up pairing. Select basis for each degree-two class using exact R quotient.
 T=[]
 for c in range(3):
  t=mc(2,c+1,True);C=s.Matrix.hstack(*[vm(m)for m in t]);inds=C.rref()[1];assert len(inds)==3
  T.append([t[i]for i in inds])
 Up=s.Matrix(3,3,lambda i,j:F.get(add(T[2][i],T[1][j]),0))
 assert Up.rank()==2
 # Confirm exact null vectors are the two local e5 nontrivial socle directions and vanish at e4.
 for j in (4,5):
  cvars=[z[i]for i in range(1,6)if i!=j];ss={z[0]:0,z[j]:1}
  J=s.groebner([expr(fi,z).subs(ss)for fi in f],*cvars,order='grevlex')
  for c,nul in ((1,Up.nullspace()[0]),(2,Up.T.nullspace()[0])):
   v=J.reduce(s.expand(sum(a*expr({m:1},z).subs(ss)for a,m in zip(nul,T[c]))))[1]
   if j==4:assert v==0
   else:assert v!=0 and all(J.reduce(s.expand(v*x))[1]==0 for x in cvars)
 return dict(scope='exact rational supported fixture; no smooth/free CY or physical quantum instanton amplitude assumed',seed=seed,tear_length=9,standard_basis=list(M),trace=[str(x)for x in lam],trace_rank=A.rank(),separator_characteristic=str(char),local_factors=local,deck_charts=charts,cubic_linear_relation_rank=B.rank(),allowed_trace_dimension=len(allowed),up_matrix=matrix_rows(Up),up_rank=Up.rank(),ten_basis=T,up_left_null=[str(x)for x in Up.T.nullspace()[0]],up_right_null=[str(x)for x in Up.nullspace()[0]])

if __name__=='__main__':
 r=run();print('tear',r['local_factors'],'deck socles',[a['socle_weights']for a in r['deck_charts']],'trace rank',r['trace_rank'],'allowed trace',r['allowed_trace_dimension'],'up',r['up_matrix'])
 Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
