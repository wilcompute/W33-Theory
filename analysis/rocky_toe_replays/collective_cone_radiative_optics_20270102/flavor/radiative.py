"""Exact local Hermitian response and positive two-sided loop kernel, no flavor-spurion draws."""
from pathlib import Path
import numpy as np
import sympy as s
import itertools as it
import json
from scipy.integrate import quad
from tear_structure import fixture,expr,qb,coords,mc,add,W

def generate():
 F,f,g,p=fixture(1);z=s.symbols('z0:6');var=z[2:];subs={z[0]:0,z[1]:1-sum(z[2:])}
 ls=[expr(fi,z).subs(subs).expand()for fi in f];fs=[ls[0]]+[ls[i]-ls[1]for i in (2,3,4,5)]
 G=s.groebner(fs,*var,order='grevlex');M=qb(G,var)
 T=[]
 for c in range(3):
  t=mc(2,c+1,True)
  C=s.Matrix.hstack(*[coords(G,var,M,expr({m:1},z).subs(subs))for m in t])
  T.append([t[i]for i in C.rref()[1]])
 Y=s.Matrix(3,3,lambda i,j:F.get(add(T[2][i],T[1][j]),0));assert Y.rank()==2
 Pc={c:[] for c in range(3)};Hs={k:{c:[] for c in range(3)} for k in ('balanced','minimal','oriented','single_degree','single_linear')}
 for j in (4,5):
  vi=[i for i in range(1,6)if i!=j];vv=[z[i]for i in vi];ss={z[0]:0,z[j]:1}
  J=s.groebner([expr(fi,z).subs(ss)for fi in f],*vv,order='grevlex')
  mm=qb(J,vv);bb=[s.prod(x**a for x,a in zip(vv,m))for m in mm]
  w=[sum((W[i]-W[j])*a for i,a in zip(vi,m))%3 for m in mm]
  mats=[s.Matrix.hstack(*[coords(J,vv,mm,x*b)for b in bb])for x in vv]
  H0=sum((m*m.H+m.H*m for m in mats),s.zeros(len(mm)))
  if j==5:
   a,b,d,e=mats
   # Same-character channels; orientation phase tested, no fitted amplitudes.
   K=d+e**2;Ko=d+s.I*e**2
   Hdeg=K*K.H+K.H*K; Hlin=e*e.H+e.H*e
   H1=Hdeg+Hlin
   H2=Ko*Ko.H+Ko.H*Ko+e*e.H+e.H*e
  else:H1=H2=Hdeg=Hlin=s.zeros(len(mm))
  for c in range(3):
   ii=[i for i,x in enumerate(w)if x==(c+1-2*W[j])%3]
   if not ii:continue
   B=s.Matrix.hstack(*[coords(J,vv,mm,expr({m:1},z).subs(ss))for m in T[c]])
   Pc[c].append(B[ii,:]); assert all(B[i,:]==s.zeros(1,3)for i in range(len(mm))if i not in ii)
   for k,H in [('balanced',H0),('minimal',H1),('oriented',H2),('single_degree',Hdeg),('single_linear',Hlin)]:
    assert all(H[i,j]==0 for i,j in it.product(ii,[x for x in range(len(mm))if x not in ii]))
    Hs[k][c].append(H.extract(ii,ii))
 P={c:s.Matrix.vstack(*Pc[c])for c in Pc}
 assert all(m.shape==(3,3) and m.det()!=0 for m in P.values())
 Y=P[2].inv().T*Y*P[1].inv()
 Hs={k:{c:s.diag(*hs)for c,hs in v.items()}for k,v in Hs.items()}
 l=Y.T.nullspace()[0];r=Y.nullspace()[0]
 # In local orthonormal comparator, loop on both chiral fields is congruence-like L*Y*R.T.
 out={}
 for k,h in Hs.items():
  Z=(l.T*h[2]*Y*h[1].T*r)[0];out[k]=Z
  print(k,'Y=',Y,'H_L=',h[2],'H_R=',h[1],'mixed=',Z)
 assert out['balanced']==out['single_degree']==out['single_linear']==0 and out['minimal']!=0 and out['oriented']!=0
 return Y,Hs,out

def scalar_kernel(l,r,g):
 # First-order LR insertion; exact resummation in LL/RR mixing; all masses squared.
 return quad(lambda t:t/((t+g)*(t+l)*(t+r)),0,np.inf,epsabs=3e-13,epsrel=3e-13)[0]

def response(Y,L,R,g):
 a,U=np.linalg.eigh(L);b,V=np.linalg.eigh(R)
 K=np.array([[scalar_kernel(x,y,g)for y in b]for x in a])
 return U@(K*(U.conj().T@Y@V.conj()))@V.T

def num(A):return np.array(A,dtype=complex)
def rows(A):return [[str(x)for x in A.row(i)]for i in range(A.rows)]
def cprank(U,D):
 H=U@U.conj().T;K=D@D.conj().T
 a,A=np.linalg.eigh(H);b,B=np.linalg.eigh(K);V=A.conj().T@B
 J=(V[0,0]*V[1,1]*V[0,1].conj()*V[1,0].conj()).imag
 return float(np.trace((H@K-K@H)@ (H@K-K@H) @ (H@K-K@H)).imag),float(J)

def run():
 Y,H,mixed=generate()
 # Positive spectrum mass squares I+eH. Normalize all modes by a single integer norm bound.
 norm=100
 U=num(Y);D=np.array([[1,0,1],[1,2,0],[2,2,1]],complex)
 assert np.linalg.matrix_rank(D)==2
 R=[]
 for k in ('balanced','minimal','oriented'):
  L0=num(H[k][2])/norm;R0=num(H[k][1])/norm;F0=num(H[k][0])/norm
  for e in [.1,.03,.01,.003]:
   L=np.eye(3)+e*L0;Q=np.eye(3)+e*R0;B=np.eye(3)+e*F0
   A=response(U,L,Q,1.);d=response(D,L,B,1.)
   u=U+.1*A;v=D+.1*d
   cp,J=cprank(u,v)
   R.append(dict(channel=k,epsilon=e,det_response=[float(np.linalg.det(u).real),float(np.linalg.det(u).imag)],up_smallest=float(np.linalg.svd(u,compute_uv=False)[-1]),down_smallest=float(np.linalg.svd(v,compute_uv=False)[-1]),cp_trace=cp,J=J,heavy_squared_spectrum=np.linalg.eigvalsh(L).tolist()))
 print('controls',R)
 assert max(x['up_smallest']for x in R if x['channel']=='balanced')<1e-12
 assert min(x['up_smallest']for x in R if x['channel']=='minimal')>1e-12
 # Same L and real tree D0; complex geometry channel may produce CP without random draws.
 assert abs(next(x['J']for x in R if x['channel']=='oriented' and x['epsilon']==.1))>1e-12
 # Exact coefficient for determinant with both sides and fixed prefactor lambda.
 lam=s.symbols('lambda',positive=True); eps=s.symbols('eps',real=True)
 Dsym=s.Matrix([[1,0,1],[1,2,0],[2,2,1]])
 cert={}
 for key in ('balanced','minimal','oriented'):
  A=H[key][2]/norm; B=H[key][1]/norm; C=H[key][0]/norm
  def terms(Y,A,B):
   return [(1+lam/2)*Y,-lam*(A*Y+Y*B.T)/6,
      lam*(A*A*Y+A*Y*B.T+Y*(B.T)**2)/12]
  ys=terms(Y,A,B); ds=terms(Dsym,A,C)
  # determinant order 2 by row multilinearity
  det2=sum(s.Matrix.vstack(*[ys[k][i,:] for i,k in enumerate(kk)]).det()for kk in it.product(range(3),repeat=3)if sum(kk)==2)
  det2=s.factor(det2)
  ddet2=s.factor(sum(s.Matrix.vstack(*[ds[k][i,:] for i,k in enumerate(kk)]).det()for kk in it.product(range(3),repeat=3)if sum(kk)==2))
  # Weak-basis CP derivative, exact coefficient
  U0,U1,_=ys; D0,D1,_=ds
  A0=U0*U0.H; A1=U1*U0.H+U0*U1.H
  B0=D0*D0.H; B1=D1*D0.H+D0*D1.H
  C0=A0*B0-B0*A0
  C1=A1*B0+A0*B1-B1*A0-B0*A1
  cp1=s.factor(3*s.trace(C0*C0*C1)/s.I)
  cert[key]=dict(det_epsilon2=str(det2),down_control_det_epsilon2=str(ddet2),CP_commutator_trace_epsilon_over_i=str(cp1))
 assert cert['balanced']['det_epsilon2']=='0'
 assert cert['minimal']['CP_commutator_trace_epsilon_over_i']=='0'
 assert cert['oriented']['CP_commutator_trace_epsilon_over_i']!='0'
 print('exact',cert)
 # strict total positivity for rank-one test at unrelated eigenvalues
 gram=np.array([[scalar_kernel(x,y,1.)for y in (1.5,3.,6.)]for x in (1.,2.,4.)])
 minors=[np.linalg.det(gram[np.ix_(a,b)])for k in (1,2,3)for a in it.combinations(range(3),k)for b in it.combinations(range(3),k)]
 assert min(minors)>0
 # Price using Pass13208's stated historical kaon comparator (not current limits).
 # a*b=MD/(L*tanbeta), independent of up target; L=alpha_s/(4pi)*8/9*r*mu.
 from math import pi,sqrt
 price=[]
 for r0,mu,tb in [(0.01,3,5),(.1,3,5),(.3,10,5),(.3,10,20)]:
  AS=.065; MU=7e-6; MD=9e-4
  ll=AS/(4*pi)*8/9*r0*mu
  aa=sqrt(MU*tb/ll);bb=MD/(ll*tb*aa)
  scale_real=sqrt(AS**2*aa*bb/(9*3.6e-15))
  scale_imag=sqrt(AS**2*aa*bb/(9*1.1e-17))
  price.append(dict(gluino_ratio=r0,mu_ratio=mu,tanbeta=tb,delta10=aa,delta5=bb,minimum_scalar_GeV_real=scale_real,minimum_scalar_GeV_order_one_CP=scale_imag,allowed_mixing=aa<=1 and bb<=1))
 return dict(scope='rational fat-tear chart coordinates, supplied local Euclidean Hermitian metric, one same-character coherent degree-mixed channel, positive heavy loop comparator; not derived global HYM soft masses',up=rows(Y),channels={k:{str(c):rows(h)for c,h in v.items()}for k,v in H.items()},mixed_moment={k:str(v)for k,v in mixed.items()},loop_kernel_minimum_minor=min(minors),down_control=rows(s.Matrix(D.real.astype(int).tolist())),controls=R,exact_series=cert,historical_price_comparator=price)
if __name__=='__main__':
 out=run();Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
