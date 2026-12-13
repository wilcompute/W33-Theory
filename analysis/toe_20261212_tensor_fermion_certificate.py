"""Rational root and global-potential certificates for the 8v+35v comparator."""
from pathlib import Path
# Reuse exact contractions, scalar beta tensor and invariant basis.
exec(Path(__file__).with_name('toe_20261212_tensor_fermion_comparator.py').read_text(encoding='utf-8').split('rng=np.random.default_rng(1122)')[0])
from scipy.optimize import minimize
from math import isqrt
def inner(A,B):return sum(int(x)*int(y) for x,y in zip(A.ravel(),B.ravel()))
def invs(T):return [int(np.einsum(e,T,T,T,T,optimize=True)) for e in subs]
def source(T):
 t=np.einsum('iik->k',T);U=np.einsum('ij,k->ijk',eye,t)+np.einsum('ik,j->ijk',eye,t)+np.einsum('jk,i->ijk',eye,t)
 A0=sum(3*int(z)*B0 for z,B0 in zip(t,vv));B0=(10*T-U).reshape(8,64)
 X=A0@A0.T;Y=B0@B0.T;C=A0@B0.T+B0@A0.T
 dx=16**2*800;dy=100*160;dc=25600;assert dx*dy==5*dc**2
 return [F(-48*inner(X,X),dx**2),F(-48*inner(Y,Y),dy**2),F(-48*(2*inner(X,Y)+inner(C,C)),dx*dy),
  F(-96*inner(X,C),dx*dc),F(-96*inner(Y,C),dy*dc)]
rng=np.random.default_rng(188);Z=[];S0=[];tests=[]
for k in range(50):
 T=np.zeros((8,8,8),int)
 for _ in range(int(rng.integers(8,35))):
  p=tuple(rng.integers(0,8,3));v=int(rng.integers(-2,3))
  for q in set(it.permutations(p)):T[q]+=v
 for i in range(8):T[i,i,i]+=int(rng.integers(-4,5))
 z,ss=invs(T),source(T)
 if len(Z)<8 and sp.Matrix(Z+[z]).rank()>len(Z):Z.append(z);S0.append(ss)
 else:tests.append((z,ss))
 if len(Z)==8 and len(tests)>=16:break
Csrc=sp.Matrix(Z).inv()*sp.Matrix(S0)
for z,ss in tests:assert sp.Matrix([z])*Csrc==sp.Matrix([ss])
cert=json.loads((data/'toe_20261212_exact_gauge_quartic_certificate.json').read_text())
D8=sp.Matrix(cert['D8']).applyfunc(sp.Rational);DH=4*sp.eye(8)-D8;gsrc=sp.Matrix([sp.Rational(r[0]) for r in cert['source_coefficients']])
Gm=sp.Matrix(json.loads((data/'toe_20261212_rg_gradient_certificate.json').read_text())['metric']).applyfunc(sp.Rational)
B0=[list(map(sp.Rational,r)) for r in j['beta_structure_constants']]
Ls=[sp.Matrix(8,8,lambda k,l:B0[8*i+l][k]) for i in range(8)]
def bil(a,b):return sum((a[i]*Ls[i]*b for i in range(8)),sp.zeros(8,1))
def sqrtup(q):
 assert q>=0
 scale=10**36
 return sp.Rational(isqrt(int(q.p)*scale**2//int(q.q))+1,scale)
def normup(x):return sqrtup((x.T*Gm*x)[0])
R=sp.Rational
change=sp.Matrix([['1','0','2/5','11/50','0','0','14/125','11/125'],
 ['3/10','1','4/25','31/500','3/10','9/100','71/2500','93/5000'],
 ['0','0','1','3/5','0','0','11/25','9/25'],['0','0','0','1','0','0','4/5','6/5'],
 ['0','0','0','1/10','1','3/5','1/25','3/50'],['0','0','0','0','0','1','0','0'],
 ['0','0','0','0','0','0','1','0'],['0','0','0','0','0','0','0','1']]).applyfunc(R)
rows=json.loads((data/'toe_20261212_tensor_fermion_comparator.json').read_text())['quartic_continuation'];out=[]
for n in [16,18,20,25,30,40,60,100,300,1000]:
 row=next(q for q in rows if q['n']==n);assert row['root_found']
 x=sp.Matrix([R(str(c)) for c in row['coefficients']]);a=R(3,44*n-77);u,v=AA.subs(N,n).inv()*sp.ones(2,1)*(R(1,2)+R(69,2)*a)
 L=(R(35,4)*n*u-R(21,2)*a)*D8+(2*n*v-R(81,2)*a)*DH-sp.eye(8)
 src0=a*a*gsrc+Csrc*sp.Matrix([n*u*u,n*v*v,n*u*v,0,0])
 src1=Csrc*sp.Matrix([0,0,0,n*u,n*v]);t=sqrtup(u*v/5)
 src=src0+t*src1;srcerr=R(1,10**36)*normup(src1)
 residual=normup(L*x+bil(x,x)+src)+srcerr
 J=L+2*sum((x[i]*Ls[i] for i in range(8)),sp.zeros(8));assert Gm*J==J.T*Gm
 mu=R(int(row['min_quartic_stability']*100)/2)/100
 mu=R(max(1,int(row['min_quartic_stability']*100)//2),100)
 Q=Gm*(J-mu*sp.eye(8));assert all(Q[:i,:i].det()>0 for i in range(1,9))
 rad=R(1,10**8);assert (residual+3*rad**2)/mu<rad and 6*rad<mu
 h=change*x;simplex=25600*(h[5]+h[6]/8+3*h[7]/28)
 result=dict(n=n,residual_upper=float(residual),root_radius=float(rad),stability_lower=float(mu-6*rad),simplex_value=float(simplex),simplex_negative=bool(simplex+rad<0))
 # Norm bound (full Weyl mass has rank at most 16).
 lower=R(24,16)*n*min(R(35,4)*u,2*v)**2-36*a*a*R(27,2)**2-normup(x+src)-srcerr-rad
 # If h7 is positive use the harmonic projection of sym(H_i H_j):
 # ||K_4^0||² = ||B||²/9 + 2*tetra/3 + b²/90.
 k=-h[7]
 rank4=R(0)
 if k<0:
  rank4=-3*k/2;k=R(0)
 if k>=0:
  h[6]-=2*k/3+rank4/9;h[5]-=k/42+rank4/90
  hf=np.array(h,float).ravel()*1e6
  def mats(p,q,c):
   return np.array([[hf[6],hf[3]/2,p],[hf[3]/2,hf[2]-2*p+c,hf[0]/2],[p,hf[0]/2,q]]),np.array([[hf[5]+hf[6]/8,(hf[4]+p/4-.8*c)/2],[(hf[4]+p/4-.8*c)/2,hf[1]-7*q/8]])
  def con(z):
   p,q,c,m=z;U,V=mats(p,q,c);return np.r_[np.linalg.eigvalsh(U)-m,np.linalg.eigvalsh(V)-m,c]
  sol=minimize(lambda z:-z[3],[0,.1,.1,0],constraints=[{'type':'ineq','fun':con}],method='SLSQP',options={'maxiter':500,'ftol':1e-11})
  result['numerical_SOS_margin']=float(sol.x[3]*1e-6)
  if sol.x[3]>1e-5:
   p,q,c=[R(round(float(v)*10**9),10**15) for v in sol.x[:3]]
   margin=R(int(sol.x[3]*1e9/2),10**15)
   M=sp.Matrix([[h[6],h[3]/2,p],[h[3]/2,h[2]-2*p+c,h[0]/2],[p,h[0]/2,q]])
   V=sp.Matrix([[h[5]+h[6]/8,(h[4]+p/4-R(4,5)*c)/2],[(h[4]+p/4-R(4,5)*c)/2,h[1]-7*q/8]])
   if c>=0 and margin>0 and all(all((Q-margin*sp.eye(Q.rows))[:i,:i].det()>0 for i in range(1,Q.rows+1)) for Q in [M,V]):
    lower=max(lower,margin/(R(1,160)**2+R(9,800)**2)-rad)
    result['SOS']={'M':[[str(v) for v in M.row(i)] for i in range(3)],'S':[[str(v) for v in V.row(i)] for i in range(2)],'Weyl_coefficient':str(k),'harmonic_rank4_coefficient':str(rank4),'sharp_Cauchy_coefficient':str(c),'margin':str(margin)}
 result.update(global_lower=float(lower),globally_certified=bool(lower>0))
 out.append(result);print('TENSOR CERT',n,{k:v for k,v in result.items() if k!='SOS'},flush=True)
(data/'toe_20261212_tensor_fermion_certificate.json').write_text(json.dumps(dict(exact_interpolation_checks=len(tests),source_coefficients=[[str(v) for v in Csrc.row(i)] for i in range(8)],root_certificates=out,scope='exact root balls and positivity only where explicitly certified; flavor symmetric one-loop 4-epsilon'),indent=2),encoding='utf-8')
