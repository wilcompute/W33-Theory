"""Actual L1 x (E12/L1) x (V/E12) determinant cup, via base Cech and residues.
GF(10009). Computes mixed flag coefficient, not full cubic or HYM metric."""
import runpy,sys,json,itertools as it,numpy as np,sympy as sp
from pathlib import Path
from collections import defaultdict
P=Path(__file__).parent;p=10009
sys.argv=[sys.argv[0],str(p)]
g=runpy.run_path(str(P/'toe_20261211_tianyau_yoneda_blowdown_jet_pencils.py'))
rr=g['rr'];null=g['null'];mons=g['mons'];ev=g['ev'];b=g['bpol'];pts=g['pts'];w=g['w']
def read(name):return json.loads((P/('toe_20261215_'+name+'_results.json')).read_text())['rows']
def dic(v,d):return {e:int(c) for e,c in zip(mons(d),v) if c%p}
def add(*ds):
 r=defaultdict(int)
 for d in ds:
  for e,v in d.items():r[e]=(r[e]+v)%p
 return {e:v for e,v in r.items() if v}
def scale(d,k):return {e:v*k%p for e,v in d.items() if v*k%p}
def mul(a,b):
 r=defaultdict(int)
 for e,v in a.items():
  for f,z in b.items():
   k=tuple(i+j for i,j in zip(e,f));r[k]=(r[k]+v*z)%p
 return {e:v for e,v in r.items() if v}
def vec(d,n):
 assert all(min(e)>=0 and sum(e)==n for e in d)
 return np.array([d.get(e,0) for e in mons(n)],dtype=np.int64)
def solve(A,B):
 R,pv=rr(A);ids=rr(A.T)[1];assert len(ids)==len(pv)
 z=np.zeros((A.shape[1],B.shape[1]),dtype=np.int64)
 z[pv]=g['inv'](A[np.ix_(ids,pv)])@B[ids]%p
 assert np.array_equal(A@z%p,B%p)
 return z
pairs=[(0,1),(0,2),(1,2)]
# alpha_j on overlaps: delta(alpha)=b_j t, t a degree -4 Cech2 generator.
bd=[dic(q,3) for q in b]
alphas=[]
for k in range(3):
 t={tuple(-1-int(i==k) for i in range(3)):1};a=[[{} for _ in range(4)] for _ in range(3)]
 for j in range(4):
  for e,c in mul(bd[j],t).items():
   r=next(i for i in range(3) if e[i]>=0)
   pair=tuple(i for i in range(3) if i!=r);a[pairs.index(pair)][j][e]=(-1)**r*c%p
  assert add(a[0][j],scale(a[1][j],-1),a[2][j])==mul(bd[j],t)
 alphas.append(a)
def lift(co):
 # delta beta = co on U_i cap U_j, beta_i poles only in u_i.
 assert not add(co[0],scale(co[1],-1),co[2])
 out=[{} for _ in range(3)]
 for e in set().union(*co):
  d=[v.get(e,0) for v in co];neg=[i for i,z in enumerate(e) if z<0]
  assert len(neg)<=1
  if not neg:q=[0,d[0],d[1]]
  elif neg==[0]:q=[-d[0],0,0]
  elif neg==[1]:q=[0,d[0],0]
  else:q=[0,0,d[1]]
  assert [(q[j]-q[i])%p for i,j in pairs]==d
  for i,v in enumerate(q):
   if v%p:out[i][e]=v%p
 return out
def jet(d):
 # all six base points in u0=1, Laurent monomials in u1,u2 are regular there.
 out=[]
 for q in pts:
  assert q[0]==1
  for i,j in g['jetbasis'](2):
   z=0
   for e,c in d.items():
    assert e[1]>=0 and e[2]>=0 # for beta0
    if e[1]>=i and e[2]>=j:
     z+=c*int(sp.binomial(e[1],i))*int(sp.binomial(e[2],j))*pow(int(q[1]),e[1]-i,p)*pow(int(q[2]),e[2]-j,p)
   out.append(z%p)
 return np.array(out,dtype=np.int64)
K,_=null(ev(5,2));assert K.shape==(21,3)
B=np.column_stack([g['pm'](q,3,5)@K%p for q in b]);N,_=null(B);assert N.shape==(12,3)
secs=[[dic(v,5) for v in (K@N[:,j].reshape(4,3).T%p).T] for j in range(3)]
Q,V=g['quot'](ev(4,2));assert Q.shape==(3,18)
G=Q@g['jetaction'](4,2)@V%p;rhs=[]
for i in range(3):
 z=V@null(G-pow(w,i,p)*np.eye(3,dtype=int))[0][:,0]%p
 T=g['jetaction'](4,2);z=(z+pow(w,-i,p)*(T@z%p)+pow(w,-2*i,p)*(T@T%p@z%p))*pow(3,-1,p)%p;rhs.append(z)
J=np.column_stack([Q@z%p for z in rhs]);assert len(rr(J)[1])==3
# Actual cup H0(U*2R) x H1(U) -> H1(2R) in added-curve eigenbasis.
Cup=np.zeros((3,3,3),dtype=np.int64)
for i,s in enumerate(secs):
 for j,a in enumerate(alphas):
  co=[add(*(mul(s[k],z[k]) for k in range(4))) for z in a]
  beta=lift(co);Cup[i,j]=g['inv'](J)@Q@jet(beta[0])%p
print('actual base cup rank',len(rr(Cup.reshape(9,3))[1]),flush=True)
RUR=read('matter_divisor_rur');MAP=read('matter_evaluation_map');SPL=read('matter_curve_intrinsic_split');FL=read('matter_residue_flag');AA=read('tianyau_spectral_curve')
u,v=sp.symbols('u v');U=lambda z:sp.Poly(z,u,modulus=p);P2=lambda terms:sp.Poly.from_dict({tuple(e):c for e,c in terms},u,v,modulus=p)
def main():
 rows=[]
 for r,m,c,f,a in zip(RUR,MAP,SPL,FL,AA):
  ap=[[None]*4 for j in range(4)];av=np.array(a['matrix_coefficients'],dtype=np.int64)%p
  for k,(i,j) in enumerate(g['pairs']):ap[i][j]=ap[j][i]=dic(sum(int(t)*x for t,x in zip(av[10*k:10*k+10],g['xx']))%p,6)
  # lift U classes through symmetric a into actual coker section: delta beta=a alpha.
  lifts=[]
  for al in alphas:
   co=[[add(*(mul(ap[i][j],z[j]) for j in range(4))) for i in range(4)] for z in al]
   beta=[lift([co[k][i] for k in range(3)]) for i in range(4)]
   for i in range(4):
    cor=dic(g['rightinv'](ev(5,2))@jet(beta[i][0])%p,5)
    beta[i]=[add(z,scale(cor,-1)) for z in beta[i]]
    assert not np.any(jet(beta[i][0]))
   bprod=[add(*(mul(bd[i],beta[i][j]) for i in range(4))) for j in range(3)]
   assert bprod[0]==bprod[1]==bprod[2]
   cor=solve(B,vec(bprod[0],8)[:,None])[:,0]
   for i in range(4):
    d=dic(K@cor[3*i:3*i+3]%p,5);beta[i]=[add(z,scale(d,-1)) for z in beta[i]]
   assert all(not add(*(mul(bd[i],beta[i][j]) for i in range(4))) for j in range(3))
   lifts.append([z[0] for z in beta])
  # fixed affine chart: evaluate actual section residue vector exactly as prior flag script.
  R=U(sum(q*u**j for j,q in enumerate(m['R36'])));H=U(sum(q*u**j for j,q in enumerate(m['v_as_polynomial_u'])))
  F=P2(r['curve']);up=[U(1)];vp=[U(1)]
  for j in range(45):up.append((up[-1]*U(u)).rem(R));vp.append((vp[-1]*H).rem(R))
  def ep(P):
   y=U(0)
   for (i,j),q in P.terms():y=(y+q*up[i]*vp[j]).rem(R)
   return y
  def affine(d):return sp.Poly.from_dict({e[1:]:z for e,z in d.items()},u,v,modulus=p)
  wts=f['adjugate_linear_combination'];Js=[ep(F.diff(v)*z.diff(u)-F.diff(u)*z.diff(v)) for z in map(P2,r['minors'])]
  inv=sum((t*h for t,h in zip(wts,Js)),U(0)).rem(R).invert(R)
  tr=[sum(int((q*up[i]).rem(R).nth(i)) for i in range(36))%p for q in up[:36]]
  def trace(q):return sum(int(q.nth(i))*t for i,t in enumerate(tr))%p
  AP=[[affine(z) for z in q] for q in ap]
  def residue(s):
   s=list(map(affine,s));num=[]
   for j in range(1,4):
    X=[[s[i] if b==j else AP[i][b] for b in range(1,4)] for i in range(1,4)]
    a0,a1,a2=X[0];b0,b1,b2=X[1];c0,c1,c2=X[2]
    num.append(a0*(b1*c2-b2*c1)-a1*(b0*c2-b2*c0)+a2*(b0*c1-b1*c0))
   z=(ep(sum((t*h for t,h in zip(wts,num)),sp.Poly(0,u,v,modulus=p)))*inv).rem(R)
   return [trace((z*q).rem(R)) for q in up[:36]]
  L=np.array([residue(s) for s in secs+lifts],dtype=np.int64).T
  assert len(rr(L)[1])==6
  # embed archived flag x,y,z in full cover and express x,y in lifted basis.
  coords=[];zdual=[]
  for i in range(3):
   FAM=np.array(f['blocks'][i]['filtered_family_basis_x_y_z']);vecs=np.zeros((36,3),dtype=np.int64);vecs[i::3,:]=FAM
   xy=solve(L,vecs[:,:2]);assert not np.any(xy[3:,:1])
   extra=np.array(c['blocks'][i]['evaluation_12_by_10'])[:,-1];z=np.zeros(3,dtype=np.int64);z[i]=extra@FAM[:,2]%p
   assert z[i]!=0
   coords.append(xy);zdual.append(z)
  # Trilinear determinant restriction, scalar overall sign from Cech convention.
  tensor=[]
  for i,j,k in it.product(range(3),repeat=3):
   x=coords[i][:3,0];y=coords[j][3:,1];z=zdual[k]
   val=int(np.einsum('a,b,c,abc',x,y,z,Cup)%p)
   tensor.append({'x_weight':i,'y_weight':j,'z_weight':k,'value':val})
  perms=list(it.permutations(range(3)));Vt={(t['x_weight'],t['y_weight'],t['z_weight']):t['value'] for t in tensor}
  for yy,zz in it.product(perms,repeat=2):
   if all(bool(Vt[i,yy[j],zz[k]])==((i,j,k) in perms) for i,j,k in it.product(range(3),repeat=3)):break
  else:raise AssertionError('not determinant support')
  sign=lambda q:(-1)**sum(q[i]>q[j] for i,j in it.combinations(range(3),2))
  from math import prod
  even=prod(Vt[i,yy[j],zz[k]] for i,j,k in perms if sign((i,j,k))>0)%p
  odd=prod(Vt[i,yy[j],zz[k]] for i,j,k in perms if sign((i,j,k))<0)%p
  assert even and (even+odd)%p==0
  rows.append({'epsilon_normal_form':True,'permutations_y_z':[list(yy),list(zz)],'even_odd_products':[even,odd],'char':r['char'],'lift_residue_rank':len(rr(L)[1]),'x_y_coordinates':np.array(coords).tolist(),'z_quotient_duals':np.array(zdual).tolist(),'mixed_flag_tensor':tensor,'same_weight_values':[t['value'] for t in tensor if t['x_weight']==t['y_weight']==t['z_weight']],'nonzero':sum(t['value']!=0 for t in tensor)})
  print('char',r['char'],'actual mixed same weight',rows[-1]['same_weight_values'],'nonzero',rows[-1]['nonzero'],flush=True)
 return {'prime':p,'base_cup_tensor':Cup.tolist(),'base_cup_flat_rank':len(rr(Cup.reshape(9,3))[1]),'rows':rows,'scope':'actual associated-flag determinant cup with one argument in L1, one E12, one V; residue and Cech frames, overall sign/trivialization conventional; not other cubic coefficients or metric'}
if __name__=='__main__':(P/'toe_20261215_actual_flag_cubic_results.json').write_text(json.dumps(main(),indent=2)+'\n')
