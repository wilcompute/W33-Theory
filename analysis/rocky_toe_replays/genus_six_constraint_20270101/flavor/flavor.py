"""Exact monad Yukawa cup product, determinantal flavor algebra, and metric constraints."""
import itertools as it
from collections import defaultdict,Counter
from fractions import Fraction as F
import time
import json,math,random
from pathlib import Path
import numpy as np,sympy as sp
A=[[7,7,1,5,9,8],[7,5,8,6,4,9],[3,5,3,2,5,9]]
bc=(0,1,2,3,4,0);cc=(0,1,4)
def mons(d,n):
 if n==1:yield (d,);return
 for i in range(d+1):
  for m in mons(d-i,n-1):yield (i,)+m
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def unit(i,n):return tuple(int(k==i) for k in range(n))
def w(m):return sum(i*j for i,j in enumerate(m))%5
def cv(c):return sum(i*j for i,j in zip(cc,c))%5
ADDITIONS=[]
def red(m):
 if m[4]<5:return [(m,1)]
 n=list(m);n[4]-=5
 return [(tuple(n[k]+(5 if k==j else 0)for k in range(5)),-1)for j in range(4)]+[(tuple(n[k]+v[k]for k in range(5)),-coef)for coef,v in ADDITIONS]
def basis():
 targets=[(p,m)for p in mons(3,3)for m in mons(6,5)if m[-1]<5 and (cv(p)-w(m))%5==0];idx={v:i for i,v in enumerate(targets)}
 rows=[]
 for j,u in enumerate(bc):
  for p in mons(2,3):
   for m in mons(5,5):
    if m[-1]>=5 or (u+cv(p)-w(m))%5:continue
    rel=defaultdict(int)
    for i,v in enumerate(cc):
     q=plus(p,unit(i,3));n=plus(m,unit((v-u)%5,5))
     for r,c in red(n):rel[idx[q,r]]+=c*A[i][j]
    rows.append(dict(rel))
 return targets,rows
# eliminate sparse rational relation rows via row/column sparsity.
def sparse_null(rows,n):
 rows=[{i:F(v)for i,v in r.items()if v}for r in rows]
 inv=[set()for _ in range(n)]
 for j,row in enumerate(rows):
  for i in row:inv[i].add(j)
 piv=[]
 while any(rows):
  j=min((j for j,row in enumerate(rows)if row),key=lambda j:(len(rows[j]),sum(len(inv[k])for k in rows[j])))
  row=rows[j]
  i=min(row,key=lambda i:len(inv[i]))
  v=row[i]
  rr={k:x/v for k,x in row.items()if k!=i}
  for k in row:inv[k].discard(j)
  rows[j]={}
  for l in tuple(inv[i]):
   r=rows[l];s=r.pop(i);inv[i].remove(l)
   for k,a in rr.items():
    x=r.get(k,0)-s*a
    if x:r[k]=x;inv[k].add(l)
    else:r.pop(k,None);inv[k].discard(l)
  piv.append((i,rr))

 free=set(range(n))-{i for i,_ in piv}
 assert len(free)==1
 x=[F(0)]*n;x[next(iter(free))]=F(1)
 for i,r in piv[::-1]:x[i]=-sum(v*x[k]for k,v in r.items())
 return x
def solve():
 B,R=basis();x=sparse_null(R,len(B))
 assert len(B)==410 and len(R)==900 and all(sum(x[i]*v for i,v in r.items())==0 for r in R)
 C=[(i,m)for i,v in enumerate(cc)for m in mons(2,5)if(v-w(m))%5==0];J={c:i for i,c in enumerate(C)}
 B1=[(j,m)for j,v in enumerate(bc)for m in mons(1,5)if(v-w(m))%5==0]
 N=sp.zeros(len(C),len(B1))
 for col,(j,m)in enumerate(B1):
  for i,v in enumerate(cc):N[J[i,plus(m,unit((v-bc[j])%5,5))],col]+=A[i][j]
 piv=N.T.rref()[1];assert len(piv)==6
 free=sorted(set(range(len(C)))-set(piv));reps=[C[j]for j in free];D={v:i for i,v in enumerate(B)};y={}
 for t in it.combinations_with_replacement(range(3),3):
  p=(0,0,0);m=(0,)*5
  for j in t:i,n=reps[j];p=plus(p,unit(i,3));m=plus(m,n)
  y[t]=sum(c*x[D[p,r]]for r,c in red(m))
 # Factor through H1 quotient: test multiplication of every relation column by
 # two of the nine C invariant sections; cubic functional annihilates these.
 for j in range(N.cols):
  for a,b in it.combinations_with_replacement(C,2):
   p=plus(unit(a[0],3),unit(b[0],3));m=plus(a[1],b[1]);v=0
   for l,(i,n) in enumerate(C):
    if not N[l,j]:continue
    q=plus(p,unit(i,3));z=plus(m,n)
    v+=int(N[l,j])*sum(c*x[D[q,r]]for r,c in red(z))
   assert v==0
 den=y[(0,0,0)];assert den
 y={k:v/den for k,v in y.items()}
 Y=[sp.Matrix([[sp.Rational(y[tuple(sorted((i,j,k)))].numerator,y[tuple(sorted((i,j,k)))].denominator)for j in range(3)]for i in range(3)])for k in range(3)]
 M1=Y[0].inv()*Y[1];M2=Y[0].inv()*Y[2]
 assert M1*M2==M2*M1 and sp.discriminant(M1.charpoly().as_expr())!=0
 return y,Y,M1,M2,reps
def geom(Y,M1,M2,reps):
 Z=sp.symbols('z0:5');AA=sp.Matrix([[A[i][j]*Z[(v-u)%5]for j,u in enumerate(bc)]for i,v in enumerate(cc)])
 minors=[sp.expand(AA[:,cols].det())for cols in it.combinations(range(6),3)]
 for k in range(4):
  G=sp.groebner([g.subs({Z[4]:0,Z[k]:1})for g in minors],*[z for i,z in enumerate(Z[:4])if i!=k],domain=sp.QQ,order='grevlex')
  assert len(G.polys)==1 and G.polys[0].as_expr()==1
 G=sp.groebner([g.subs(Z[4],1)for g in minors],*Z[:4],domain=sp.QQ,order='grevlex').fglm('lex')
 z=Z[3];t=sp.symbols('t');assert len(G.polys)==4
 def reduce5(poly,shift):
  p=sp.Poly(poly,z)
  assert all(m[0]%5==shift for m,c in p.terms())
  return sp.Poly(sum(c*t**((m[0]-shift)//5)for m,c in p.terms()),t,domain=sp.QQ)
 P=reduce5(G.polys[-1].as_expr(),0);assert P.degree()==3 and P.nth(0)!=0 and sp.gcd(P,P.diff()).degree()==0
 P0=reduce5(Z[0]-G.polys[0].as_expr(),4);P1=reduce5(Z[1]-G.polys[1].as_expr(),3);P2=reduce5(Z[2]-G.polys[2].as_expr(),2)
 assert reps==[(2,(0,0,2,0,0)),(2,(0,1,0,1,0)),(2,(1,0,0,0,1))]
 u=(P2*P2*sp.invert(P0,P)).rem(P);v=(P1*sp.invert(P0,P)).rem(P);one=sp.Poly(1,t,domain=sp.QQ)
 def vec(poly):return sp.Matrix([poly.nth(i)for i in range(3)])
 B0=sp.Matrix.hstack(vec(u),vec(v),vec(one));assert B0.det()!=0
 def mm(poly):return sp.Matrix.hstack(*(vec((poly*sp.Poly(t**i,t)).rem(P))for i in range(3)))
 MM1=B0.inv()*mm((v*sp.invert(u,P)).rem(P))*B0;MM2=B0.inv()*mm(sp.invert(u,P).rem(P))*B0
 assert MM1==M1 and MM2==M2
 # Show all ambient points are off quintic and the output-cokernel component y2 is nonzero.
 # Evaluate z0..z3 in Q[z]/P(z^5), z4=1. Remove y2 by checking first two rows of A have rank2 everywhere.
 BigP=sp.Poly(P.as_expr().subs(t,z**5),z,domain=sp.QQ)
 Zvals=[sp.Poly(Z[i]-G.polys[i].as_expr(),z,domain=sp.QQ)for i in range(3)]+[sp.Poly(z,z),sp.Poly(1,z)]
 q=sp.Poly(0,z,domain=sp.QQ)
 for val in Zvals:q=(q+val**5).rem(BigP)
 assert sp.gcd(q,BigP).degree()==0
 L=[sp.Poly(AA[:,j][0].subs(dict(zip(Z,[v.as_expr()for v in Zvals]))),z,domain=sp.QQ)for j in range(6)]
 Rr=[sp.Poly(AA[:,j][1].subs(dict(zip(Z,[v.as_expr()for v in Zvals]))),z,domain=sp.QQ)for j in range(6)]
 gg=BigP
 for i,j in it.combinations(range(6),2):gg=sp.gcd(gg,(L[i]*Rr[j]-L[j]*Rr[i]).rem(BigP))
 assert gg.degree()==0
 return dict(ambient_points=15,free_orbits=3,orbit_polynomial=[str(P.nth(i))for i in range(4)],orbit_roots=sorted(np.roots([float(P.nth(i))for i in range(3,-1,-1)]).real.tolist()),evaluation_basis_det_nonzero=True,multiplication_matrices_match=True,cokernel_y2_nonzero=True,quintic_disjoint=True)
def check_validity():
 Z=sp.symbols('z0:5');Q=sum(z**5 for z in Z)+sum(c*math.prod(z**k for z,k in zip(Z,p))for c,p in ADDITIONS)
 AA=sp.Matrix([[A[i][j]*Z[(v-u)%5]for j,u in enumerate(bc)]for i,v in enumerate(cc)])
 minors=[sp.expand(AA[:,cols].det())for cols in it.combinations(range(6),3)]
 for k,z in enumerate(Z):
  for eqs in ([Q,*minors],[sp.diff(Q,w)for w in Z]):
   G=sp.groebner([f.subs(z,1)for f in eqs],*[w for w in Z if w!=z],modulus=101,order='grevlex')
   if len(G.polys)!=1 or G.polys[0].as_expr()!=1:return False
 return True
def metric():
 # Illustrative dimensionless symmetric benchmark from 13191 ratios, angles,
 # supplied phase delta=1.2; not a fit or a measured normalization.
 s12=.225;s23=.042;s13=.0037;delta=1.2
 c12=np.sqrt(1-s12*s12);c23=np.sqrt(1-s23*s23);c13=np.sqrt(1-s13*s13);e=np.exp(1j*delta)
 V=np.array([[c12*c13,s12*c13,s13/e],[-s12*c23-c12*s23*s13*e,c12*c23-s12*s23*s13*e,s23*c13],[s12*s23-c12*c23*s13*e,-c12*s23-s12*c23*s13*e,c23*c13]])
 U=np.diag([6.3e-6,2.8e-3,1.]);D=V@np.diag([9e-4,1.8e-2,1.])@V.T
 w,P=np.linalg.eig(np.linalg.solve(U,D));T=np.linalg.inv(P);Ku=P.T@U@P;Kd=P.T@D@P;K=P.conj().T@P
 residual=[np.linalg.norm(T.conj().T@K@T-np.eye(3)),np.linalg.norm(T.T@np.diag(np.diag(Ku))@T-U),np.linalg.norm(T.T@np.diag(np.diag(Kd))@T-D)]
 assert max(residual)<1e-10
 corr=abs(K[np.triu_indices(3,1)]);lo=float((1+corr.max())/(1-corr.max()))
 def score(p):
  W=np.diag(np.exp(1j*np.r_[p[:2],0.]))@V@np.diag(np.exp(1j*np.r_[p[2:],0.]));dd=W@np.diag([9e-4,1.8e-2,1.])@W.T
  _,P=np.linalg.eig(np.linalg.solve(U,dd));K=P.conj().T@P;return max(abs(K[np.triu_indices(3,1)]))
 rng=np.random.default_rng(17);m=min(score(rng.uniform(-np.pi,np.pi,4))for _ in range(5000))
 from scipy.optimize import differential_evolution
 o=differential_evolution(score,[(-np.pi,np.pi)]*4,popsize=10,maxiter=100,seed=3,tol=1e-8)
 return dict(correlations=corr.tolist(),metric=[[str(complex(x))for x in r]for r in K],metric_condition=float(np.linalg.cond(K)),condition_lower_phase_convention=lo,residuals=list(map(float,residual)),phase_samples=5000,phase_sample_min_corr=float(m),phase_search_min_corr=float(o.fun),phase_search_condition_lower=float((1+o.fun)/(1-o.fun)))
def main():
 global A,ADDITIONS
 A0=[r[:]for r in A]
 y,Y,M1,M2,reps=solve();g=geom(Y,M1,M2,reps);Yf=np.array([np.array(M,dtype=float)for M in Y])
 Q=sp.symbols('x0:3');mat=sum((Q[i]*Y[i]for i in range(3)),sp.zeros(3));ad=mat.adjugate();pairs=list(it.combinations_with_replacement(range(3),2))
 coeff=sp.Matrix([[sp.Poly(ad[i,j],*Q).coeff_monomial(Q[a]*Q[b])for a,b in pairs]for i,j in pairs]);assert coeff.rank()==3
 # Characteristic polynomial exact discriminant and real-root verification.
 cp=M1.charpoly().as_expr();roots=sorted(np.roots(np.array(M1.charpoly().all_coeffs(),dtype=float)).real.tolist())
 assert sp.discriminant(cp)>0
 # Valid smooth invariant cases, independently certify smoothness/surjectivity in all charts mod101.
 data=[]
 for add in [[(-10,(1,1,1,1,1))],[(2,(3,1,0,0,1))],[(2,(3,0,1,1,0))],[(2,(3,1,0,0,1)),(3,(0,2,1,2,0))]]:
  A=A0;ADDITIONS=add
  valid=check_validity()
  if valid:solve()
  data.append(dict(additions=add,map=A,certified_valid=valid,commutes=valid))
 ADDITIONS=[]
 for seed in range(1,5):
  rng=random.Random(seed);A=[[rng.randint(1,9)for j in range(6)]for i in range(3)]
  valid=check_validity()
  if valid:solve()
  data.append(dict(seed=seed,map=A,certified_valid=valid,commutes=valid))
 A=A0
 out=dict(invariant_target_dim=410,invariant_relations=900,relation_rank=409,cup_descends_checks=6*45,representatives=reps,yukawa_normalized={str(k):str(v)for k,v in y.items()},yukawa_float={str(k):float(v)for k,v in y.items()},commutes=True,adjugate_quadratic_rank=3,multiplication_charpoly=str(cp),multiplication_real_eigenvalues=roots,geometric_certificate=g,axis_singular_values=[np.linalg.svd(M,compute_uv=False).tolist()for M in Yf],deformations=data,metric=metric())
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
if __name__=='__main__':main()
