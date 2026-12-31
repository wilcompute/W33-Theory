"""Flat toroidal matter response: exact static refinement versus dynamic spectral response."""
import json,itertools as it,math
import numpy as np, sympy as sp
from scipy.linalg import eigh
from collections import Counter,defaultdict
G=np.array([[1.,-.5,0],[-.5,1.,0],[0,0,1.]])
Dxy={0:(0,0),1:(1,0),2:(0,1),3:(1,1),4:(-1,-1),5:(0,-1),6:(-1,0)}
def w0(i,j):return np.array([*Dxy[(j-i)%7],(j//7-i//7+1)%3-1],float)
def seed():
 fs={tuple(sorted((i,(i+1)%7,(i+j)%7)))for i in range(7)for j in (3,5)}
 cells=[]
 for l in range(3):
  for f in sorted(fs):
   lo=[7*l+i for i in f];hi=[7*((l+1)%3)+i for i in f]
   for j in range(3):
    ids=tuple(sorted(lo[:j+1]+hi[j:]));p=np.array([w0(ids[0],k)for k in ids])
    cells.append((ids,p))
 assert len(cells)==126
 return cells,21
def local(p,metric=G):
 A=np.c_[np.ones(4),p];grad=np.linalg.inv(A)[1:,:]
 V=abs(np.linalg.det(A))*np.sqrt(np.linalg.det(metric))/6
 K=V*grad.T@np.linalg.inv(metric)@grad;M=V*(np.eye(4)+np.ones((4,4)))/20
 return K,M,V
def compose(cells,n,metric=G):
 K=np.zeros((n,n));M=K.copy();V=0.
 for ids,p in cells:
  k,m,v=local(p,metric)
  K[np.ix_(ids,ids)]+=k;M[np.ix_(ids,ids)]+=m;V+=v
 return K,M,V
def refine(cells,n,P):
 new=[];P0=[x for x in P]
 for ids,p in cells:
  x=n;n+=1;mid=p.mean(axis=0);P0.append(P[list(ids)].mean(axis=0))
  for j in range(4):
   k=[i for i in range(4)if i!=j]
   new.append((tuple(ids[i]for i in k)+(x,),np.vstack([p[k],mid])))
 return new,n,np.array(P0)
def symbolic_flip():
 h,k=sp.symbols('h k',positive=True)
 v=[(0,0,0),(1,0,0),(0,1,0),(sp.Rational(1,3),sp.Rational(1,3),h),(sp.Rational(1,3),sp.Rational(1,3),-k)]
 def ass(cells):
  K=sp.zeros(5);M=sp.zeros(5)
  for ids in cells:
   P=sp.Matrix([[1,*v[i]]for i in ids]);V=sp.Abs(P.det())/6;g=P.inv()[1:,:];K0=V*g.T*g;M0=V*(sp.eye(4)+sp.ones(4))/20
   for a,i in enumerate(ids):
    for b,j in enumerate(ids):
     K[i,j]+=K0[a,b];M[i,j]+=M0[a,b]
  return sp.simplify(K),sp.simplify(M)
 A=[(0,1,2,3),(0,1,2,4)];B=[(0,1,3,4),(1,2,3,4),(2,0,3,4)]
 K0,M0=ass(A);K1,M1=ass(B)
 S=sp.simplify(K1-K0);R=sp.simplify(M1-M0)
 P=sp.Matrix([[1,*p]for p in v]);assert sp.simplify(S*P)==sp.zeros(5,4);assert sp.simplify(P.T*R*P)==sp.zeros(4)
 c=k*(12*h*k-1)/(6*h*(h+k));assert sp.simplify(S[3,3]-c)==0
 vals=[]
 for a,b in [(sp.Rational(1,5),sp.Rational(1,5)),(sp.Rational(1,3),sp.Rational(1,4)),(1,1)]:
  C=S.subs({h:a,k:b});D=R.subs({h:a,k:b})
  vals.append(dict(h=str(a),k=str(b),K_difference_rank=C.rank(),M_difference_rank=D.rank(),apex_K_change=str(C[3,3]),apex_M_change=str(D[3,3]),mass_matrix_difference=[[str(x) for x in row]for row in D.tolist()]))
 assert [v['K_difference_rank']for v in vals]==[1,0,1] and vals[1]['M_difference_rank']>0
 return dict(apex_K_change_formula=str(c),cases=vals)
def local_births(cells):
 # Across all actual 126 tetrahedra and 24 arbitrary barycentric permutations.
 res=0.;count=0;freq=0.;samples=[]
 for ids,p in cells:
  K0,M0,V=local(p);grad=np.linalg.inv(np.c_[np.ones(4),p])[1:,:]
  for b in it.permutations([.1,.2,.3,.4]):
   b=np.array(b);x=b@p;ref=[]
   for j in range(4):
    k=[i for i in range(4)if i!=j];ref.append((tuple(k)+(4,),np.vstack([p[k],x])))
   K,M,V1=compose(ref,5);P=np.vstack([np.eye(4),b])
   E=np.eye(5)[:,4:]
   kh=V*sum((grad[:,j]@np.linalg.inv(G)@grad[:,j])/b[j]for j in range(4))
   mh=V/10;cross=V*(1+b)/20
   res=max(res,abs(V1-V),np.linalg.norm(P.T@K@P-K0,np.inf),np.linalg.norm(P.T@M@P-M0,np.inf),np.linalg.norm(P.T@K@E),abs(float((E.T@K@E)[0,0])-kh),abs(float((E.T@M@E)[0,0])-mh),np.linalg.norm((P.T@M@E).ravel()-cross))
   nu=.7;A=K+nu*nu*M
   # P transforms to old affine DOFs while E changes interior bubble only.
   Aeff=P.T@A@P-(P.T@A@E)@np.linalg.inv(E.T@A@E)@(E.T@A@P)
   exact=K0+nu**2*M0-nu**4*np.outer(cross,cross)/(kh+nu**2*mh)
   freq=max(freq,np.linalg.norm(Aeff-exact,np.inf));count+=1
 assert res<1e-11 and freq<1e-11
 return dict(cases=count,max_static_formula_residual=res,max_dynamic_formula_residual=freq)
def actual_flips(cells):
 # Use the same exact seed-lift barycentric rule of the previous flat growth
 # certificate; all adjacent opposite barycentric negative values are -1.
 faces=defaultdict(list)
 for ids,p in cells:
  for f in it.combinations(ids,3):faces[f].append(ids)
 signs=Counter();mass_ranks=Counter();volume_res=0.;affine_res=0.;rank_res=0.;count=0
 for ids,pos in cells:
  L=[];ys=[];F=[]
  for i in range(4):
   f=tuple(v for j,v in enumerate(ids)if i!=j);nbr=next(x for x in faces[f]if x!=ids);y=next(v for v in nbr if v not in f)
   q=pos[ids.index(f[0])]+w0(f[0],y)
   b=np.linalg.solve(np.vstack([pos.T,np.ones(4)]),np.r_[q,1])
   b=np.rint(b).astype(int)
   assert np.max(abs(b@pos-q))<1e-12 and b[i]==-1
   ys.append(q);L.append(b);F.append(f)
  for omit in range(4):
   I=[i for i in range(4)if i!=omit]
   arcs=[(i,j)for i in I for j in range(4)if j!=i and L[i][j]<0]
   assert all(L[i][j]==-1 for i,j in arcs)
   order=[];rem=set(range(4))
   while rem:
    v=next(j for j in sorted(rem)if all(j!=y or x not in rem for x,y in arcs));order.append(v);rem.remove(v)
   b=np.zeros(4)
   for j,v in enumerate(order):b[v]=(j+1)/10
   x=b@pos
   for i in I:
    f=[j for j in range(4)if j!=i]
    assert all((-L[i][i])*b[j]+b[i]*L[i][j]>1e-9 for j in f)
    P=np.vstack([pos[f],x,ys[i]])
    old=[((0,1,2,j),P[[0,1,2,j]])for j in (3,4)]
    new=[((a,b,3,4),P[[a,b,3,4]])for a,b in [(0,1),(1,2),(0,2)]]
    K0,M0,V0=compose(old,5);K1,M1,V1=compose(new,5)
    D=K1-K0;R=M1-M0;A=np.c_[np.ones(5),P]
    v=eigh(D,eigvals_only=True);nz=v[abs(v)>1e-9]
    assert len(nz)<=1
    signs['zero'if len(nz)==0 else ('negative' if nz[0]<0 else 'positive')]+=1
    mass_ranks[int(np.linalg.matrix_rank(R,tol=1e-10))]+=1
    volume_res=max(volume_res,abs(V0-V1))
    affine_res=max(affine_res,np.linalg.norm(D@A,np.inf),np.linalg.norm(A.T@R@A,np.inf))
    count+=1
 assert count==1512 and volume_res<1e-10 and affine_res<1e-10
 return dict(cases=count,stiffness_difference_signs=dict(signs),mass_difference_ranks=dict(mass_ranks),volume_residual=volume_res,affine_match_residual=affine_res)

def global_refinement():
 cells,n=seed();P=np.eye(n);K0,M0,V=compose(cells,n);w=eigh(K0,M0,eigvals_only=True)
 d=len(K0);out=[];last=0.
 for layer in (1,2,3):
  # Depth 3 yields 291? 126*4^3=8064, internal 2646; expensive dense.
  # Only first two explicitly, the third is analytically available.
  if layer==3:break
  cells,n,P=refine(cells,n,P);K,M,V1=compose(cells,n)
  assert abs(V1-V)<1e-10
  assert np.linalg.norm(P.T@K@P-K0,np.inf)<1e-10 and np.linalg.norm(P.T@M@P-M0,np.inf)<1e-10
  KI=K[d:,d:];MI=M[d:,d:];B=P.T@M[:,d:]
  assert np.linalg.norm(P.T@K[:,d:],np.inf)<1e-10
  lam,U=eigh(KI,MI);assert lam[0]>0
  trans=B@U
  # Positive Euclidean spectral filter and total oscillator strength.
  strength=trans@trans.T;assert np.min(np.linalg.eigvalsh(M0-strength))>-1e-10
  low=(trans/lam)@trans.T
  uni=np.ones(d);constant=float(uni@low@uni);strength_constant=float(uni@strength@uni)
  assert constant>last and strength_constant<=V+1e-9 and constant<=V/lam[0]+1e-10 and lam[0]>=np.pi**2
  last=constant
  fs=[]
  for nu in [.1,.5,1.,2.]:
   delta=(trans*(nu**4/(lam+nu**2)))@trans.T
   direct=nu**4*B@np.linalg.solve(KI+nu**2*MI,B.T)
   assert np.linalg.norm(delta-direct,np.inf)<1e-9
   fs.append(dict(nu=nu,correction_norm=float(np.linalg.norm(delta,2)),constant_response=float(uni@delta@uni),upper_bound=float(nu**4*V/(lam[0]+nu**2)),uniform_depth_upper_bound=float(nu**4*V/(np.pi**2+nu**2))))
  eig=eigh(K,M,eigvals_only=True,subset_by_index=[0,8])
  assert eig[1]<=w[1]+1e-8
  out.append(dict(layer=layer,vertices=n,cells=len(cells),volume=V1,lowest_eigenvalues=eig.tolist(),lowest_bubble_eigenvalue=float(lam[0]),bubble_modes=len(lam),visible_modes=int(np.count_nonzero(np.linalg.norm(trans,axis=0)>1e-10)),constant_static_susceptibility=constant,constant_total_spectral_weight=strength_constant,volume_bound=V,euclidean_response=fs))
 return dict(seed_volume=V,seed_eigenvalues=w[:9].tolist(),refinements=out)
def retarded(cells):
 from scipy.integrate import solve_ivp
 ids,pos=cells[0];b=np.array([.1,.2,.3,.4]);K,M,V=local(pos)
 grad=np.linalg.inv(np.c_[np.ones(4),pos])[1:,:]
 k=V*sum((grad[:,j]@np.linalg.inv(G)@grad[:,j])/b[j]for j in range(4))
 mb=V/10;m=V*(1+b)/20;om=np.sqrt(k/mb)
 a=np.array([1.,-2.,.5,.3]);rows=[]
 for w in (.5,1.,3.,7.):
  amp=float(m@a)*w*w/mb
  def rhs(t,y):return [y[1],-om*om*y[0]-amp*np.cos(w*t)]
  t=np.linspace(0,5,201);v=solve_ivp(rhs,[0,5],[0.,0.],t_eval=t,rtol=1e-11,atol=1e-12)
  ex=-amp/(om*om-w*w)*(np.cos(w*t)-np.cos(om*t))
  err=float(np.max(abs(v.y[0]-ex)));assert err<1e-9
  rows.append(dict(boundary_frequency=w,hidden_frequency=float(om),max_error=err,hidden_oscillation_amplitude=abs(amp/(om*om-w*w))))
 return rows
def main():
 cells,n=seed()
 print(json.dumps(dict(local=local_births(cells),flip=symbolic_flip(),actual_torus_flips=actual_flips(cells),torus=global_refinement(),retarded_memory=retarded(cells)),indent=2))
if __name__=='__main__':main()
