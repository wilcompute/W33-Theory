"""Exact rational reconstruction of the coupled quartic beta and local root certificates."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_triality_gauge_yukawa.py').read_text(encoding='utf-8').split('rng=np.random.default_rng(183)')[0])
from math import isqrt
def inner(A,B):return sum(int(x)*int(y) for x,y in zip(A.ravel(),B.ravel()))
def invs(T):return [int(np.einsum(e,T,T,T,T,optimize=True)) for e in subs]
def sample(T):
 t=np.einsum('iik->k',T);I=np.eye(8,dtype=int)
 U=np.einsum('ij,k->ijk',I,t)+np.einsum('ik,j->ijk',I,t)+np.einsum('jk,i->ijk',I,t)
 der=[F(sum(int(np.einsum(e,*[U if i==h else T for i in range(4)],optimize=True)) for h in range(4)),10) for e in subs]
 A0=sum(3*int(z)*B for z,B in zip(t,V));B0=mat(10*T-U)
 X=A0.T@A0;Y=B0.T@B0;C=A0.T@B0+B0.T@A0
 dx=640**2*8;dy=640**2*160;dc=640**2*16
 assert dx*dy==5*dc**2
 R=[]
 for i,j in it.combinations(range(8),2):
  D=np.zeros((8,8),int);D[i,j]=1;D[j,i]=-1
  R.append(np.einsum('ia,ajk->ijk',D,T)+np.einsum('ja,iak->ijk',D,T)+np.einsum('ka,ija->ijk',D,T))
 W=[[6*inner(A,B)+9*inner(np.einsum('iik->k',A),np.einsum('iik->k',B)) for B in R] for A in R]
 src=[F(36*sum(a*a for r in W for a in r),1920**2),F(-48*inner(X,X),dx**2),F(-48*inner(Y,Y),dy**2),
      F(-48*(2*inner(X,Y)+inner(C,C)),dx*dy),F(-96*inner(X,C),dx*dc),F(-96*inner(Y,C),dy*dc)]
 return invs(T),der,src
rng=np.random.default_rng(65);Z=[];D=[];S=[];tests=[]
for k in range(40):
 T=np.zeros((8,8,8),dtype=int)
 for _ in range(int(rng.integers(4,28))):
  p=tuple(rng.integers(0,8,3));v=int(rng.integers(-2,3))
  for q in set(it.permutations(p)):T[q]+=v
 for i in range(8):T[i,i,i]+=int(rng.integers(-4,5))
 z,d,s=sample(T)
 if len(Z)<8 and sp.Matrix(Z+[z]).rank()>len(Z):Z.append(z);D.append(d);S.append(s)
 else:tests.append((z,d,s))
 if len(Z)==8 and len(tests)>=12:break
assert len(Z)==8
Zi=sp.Matrix(Z).inv();D8=Zi*sp.Matrix(D);DH=4*sp.eye(8)-D8;Csrc=Zi*sp.Matrix(S)
for z,d,s in tests:
 assert sp.Matrix([z])*D8==sp.Matrix([d]) and sp.Matrix([z])*Csrc==sp.Matrix([s])
print('exact interpolation checks',len(tests),flush=True)
Gm=sp.Matrix(json.loads((data/'toe_20261212_rg_gradient_certificate.json').read_text())['metric']).applyfunc(sp.Rational)
B0=[list(map(sp.Rational,r)) for r in j['beta_structure_constants']]
Ls=[sp.Matrix(8,8,lambda k,l:B0[8*i+l][k]) for i in range(8)]
assert Gm*D8==D8.T*Gm
def bil(a,b):return sum((a[i]*Ls[i]*b for i in range(8)),sp.zeros(8,1))
def couplings(n):
 A=sp.Matrix([[105*n-sp.Rational(13,4),-sp.Rational(48,5)],[-sp.Rational(9,2),16*n+sp.Rational(72,5)]])
 a=sp.Rational(3,120*n-77);u,v=A.inv()*sp.ones(2,1)*(sp.Rational(1,2)+45*a)
 return a,u,v
def sqrtup(q):
 assert q>=0
 scale=10**36
 return sp.Rational(isqrt(int(q.p)*scale**2//int(q.q))+1,scale)
def normup(x):return sqrtup((x.T*Gm*x)[0])
scans=json.loads((data/'toe_20261212_large_flavor_fixed_point.json').read_text())['numerical_continuation']
# Exact trace/harmonic change of invariant basis, checked on integer tensors.
Rchange=sp.Matrix([['1','0','2/5','11/50','0','0','14/125','11/125'],
 ['3/10','1','4/25','31/500','3/10','9/100','71/2500','93/5000'],
 ['0','0','1','3/5','0','0','11/25','9/25'],['0','0','0','1','0','0','4/5','6/5'],
 ['0','0','0','1/10','1','3/5','1/25','3/50'],['0','0','0','0','0','1','0','0'],
 ['0','0','0','0','0','0','1','0'],['0','0','0','0','0','0','0','1']]).applyfunc(sp.Rational)
for _ in range(12):
 T=np.zeros((8,8,8),int)
 for _ in range(30):
  p=tuple(rng.integers(0,8,3));v=int(rng.integers(-2,3))
  for q in set(it.permutations(p)):T[q]+=v
 t=np.einsum('iik->k',T);I=np.eye(8,dtype=int)
 HH=10*T-np.einsum('ij,k->ijk',I,t)-np.einsum('ik,j->ijk',I,t)-np.einsum('jk,i->ijk',I,t)
 b=inner(HH,HH);s=inner(t,t);BB=np.einsum('iab,jab->ij',HH,HH);CC=np.einsum('iab,i->ab',HH,t)
 z=[int(t@CC@t),s*s,inner(CC,CC),inner(BB,CC),s*b,b*b,inner(BB,BB),int(np.einsum('abc,ade,bdf,cef->',HH,HH,HH,HH,optimize=True))]
 zh=sp.Matrix([[sp.Rational(v,10**k) for v,k in zip(z,[1,0,2,3,2,4,4,4])]])
 assert zh*Rchange==sp.Matrix([invs(T)])
# A regular 9-vertex simplex cubic in the 8D sum-zero hyperplane.
dot=lambda i,j:72 if i==j else -9
ss=sum(dot(i,j)**3 for i,j in it.product(range(9),repeat=2))
tet=sum(prod0 for prod0 in (dot(i,j)*dot(i,k)*dot(i,l)*dot(j,k)*dot(j,l)*dot(k,l) for i,j,k,l in it.product(range(9),repeat=4)))
bb=sum(dot(i,j)**2*dot(k,l)**2*dot(i,k)*dot(j,l) for i,j,k,l in it.product(range(9),repeat=4))
assert sp.Rational(tet,ss**2)==sp.Rational(3,28) and sp.Rational(bb,ss**2)==sp.Rational(1,8)
out=[]
for n in [4,5,6,8,10,100,1000,10000]:
 row=next(r for r in scans if r['n']==n);assert row['root_found']
 x=sp.Matrix([sp.Rational(str(c)) for c in row['coefficients']]);a,u,v=couplings(n)
 gamma8=105*n*u-sp.Rational(21,2)*a;gammaH=16*n*v-sp.Rational(81,2)*a
 L=gamma8*D8+gammaH*DH-sp.eye(8)
 src0=Csrc*sp.Matrix([a*a,n*u*u,n*v*v,n*u*v,0,0]);src1=Csrc*sp.Matrix([0,0,0,0,n*u,n*v])
 r=u*v/5;t=sqrtup(r);errt=sp.Rational(1,10**36);src=src0+t*src1;srcerr=errt*normup(src1)
 residual=normup(L*x+bil(x,x)+src)+srcerr
 J=L+2*sum((x[i]*Ls[i] for i in range(8)),sp.zeros(8))
 assert Gm*J==J.T*Gm
 mu=sp.Rational(1,5) if n==4 else sp.Rational(1,2) if n in (5,6) else sp.Rational(4,5) if n in (8,10) else sp.Rational(9,10)
 cert=Gm*(J-mu*sp.eye(8));assert all(cert[:i,:i].det()>0 for i in range(1,9))
 rad=sp.Rational(1,10**8)
 assert (residual+3*rad**2)/mu<rad and 6*rad<mu
 # root near x by Newton contraction, stability in G norm.
 source_lower=sp.Rational(24,112)*n*min(105*u,16*v)**2-36*a*a*sp.Rational(27,2)**2
 lower=source_lower-normup(x+src)-srcerr-rad
 # Evaluate pure harmonic axial and a traceless diagonal harmonic, plus linear.
 directions=[]
 for typ in range(4):
  T=np.zeros((8,8,8),int)
  if typ==0:
   T[0,0,0]=10
   for i in range(8):T[i,i,0]-=1;T[i,0,i]-=1;T[0,i,i]-=1
  elif typ==1:
   for i in range(8):T[i,i,0]+=1;T[i,0,i]+=1;T[0,i,i]+=1
  elif typ==2:
   T[0,0,0]=1
   for q in set(it.permutations((0,1,1))):T[q]=-1
  else:
   for q in set(it.permutations((0,1,2))):T[q]=1
  nm=F(6*inner(T,T)+9*inner(np.einsum('iik->k',T),np.einsum('iik->k',T)),960)
  val0=(sp.Matrix([invs(T)])*x)[0]/(nm*nm)
  directions.append([typ,float(val0)])
 # Exact adversarial simplex test and SOS certificate in harmonic coordinates.
 h=Rchange*x
 simplex=25600*(h[5]+h[6]/8+3*h[7]/28)
 sos=None
 if n==10:
  k=-h[7];assert k>0
  h[6]-=2*k/3;h[5]-=k/42;h[7]+=k
  m13=sp.Rational(-426,10**9);m33=sp.Rational(525,10**9);mu0=sp.Rational(776,10**9)
  M=sp.Matrix([[h[6],h[3]/2,m13],[h[3]/2,h[2]-2*m13+mu0,h[0]/2],[m13,h[0]/2,m33]])
  S2=sp.Matrix([[h[5]+h[6]/8,(h[4]+m13/4-mu0)/2],[(h[4]+m13/4-mu0)/2,h[1]-7*m33/8]])
  margin=sp.Rational(1,20000000)
  for Q in [M,S2]:
   Q=Q-margin*sp.eye(Q.rows);assert all(Q[:i,:i].det()>0 for i in range(1,Q.rows+1))
  # On Haar unit sphere, b/160+9*t²/800=1.
  lower_sos=margin/(sp.Rational(1,160)**2+sp.Rational(9,800)**2)-rad
  assert lower_sos>0
  sos=dict(M=[[str(v) for v in M.row(i)] for i in range(3)],S=[[str(v) for v in S2.row(i)] for i in range(2)],
           curvature_coefficient=str(k),Cauchy_coefficient=str(mu0),positive_margin=float(lower_sos),exact_margin=str(lower_sos))
  lower=max(lower,lower_sos)
 out.append(dict(simplex_direction=float(simplex),simplex_unbounded_certified=bool(simplex+rad<0),SOS=sos,n=n,residual_upper=float(residual),root_ball_radius=float(rad),stability_lower=float(mu-6*rad),
                 potential_lower_bound=float(lower),potential_certified_positive=bool(lower>0),test_direction_values=directions,
                 exact_center=list(map(str,x)),exact_residual_upper=str(residual),exact_potential_lower=str(lower)))
 print('CERT',n,{k:v for k,v in out[-1].items() if not k.startswith('exact')},flush=True)
# Weight-space proof of uniqueness of the two Yukawa intertwiners.
from collections import Counter
v0=Counter({tuple(2*s if j==i else 0 for j in range(4)):1 for i in range(4) for s in [-1,1]})
s0=Counter({x:1 for x in it.product([-1,1],repeat=4) if x.count(-1)%2==0})
c0=Counter({x:1 for x in it.product([-1,1],repeat=4) if x.count(-1)%2==1})
def tens(a,b):
 r=Counter()
 for x,m in a.items():
  for y,n in b.items():r[tuple(i+j for i,j in zip(x,y))]+=m*n
 return r
char=tens(tens(v0,s0)-c0,tens(v0,c0)-s0);rho=(6,4,2,0);mult=[]
for lam in [(2,0,0,0),(6,0,0,0)]:
 m=0
 for p in it.permutations(range(4)):
  sg=(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
  for ss in it.product([-1,1],repeat=4):
   if ss.count(-1)%2:continue
   m+=sg*char[tuple(lam[i]+rho[i]-ss[i]*rho[p[i]] for i in range(4))]
 mult.append(m)
assert mult==[1,1]
(data/'toe_20261212_exact_gauge_quartic_certificate.json').write_text(json.dumps(dict(interpolation_validation_count=len(tests),
 D8=[[str(x) for x in D8.row(i)] for i in range(8)],source_coefficients=[[str(x) for x in Csrc.row(i)] for i in range(8)],
 source_radical='sqrt(u*v/5) times n*u,n*v',root_certificates=out,Yukawa_intertwiner_multiplicities=mult,
 scope='exact rational contraction and local root certificates for the flavor-symmetric one-loop ansatz; positivity only where rigorous lower bound positive'),indent=2),encoding='utf-8')
