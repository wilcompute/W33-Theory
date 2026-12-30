import numpy as np,json
EPS=np.zeros((3,3,3))
for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:EPS[i,j,k]=1;EPS[i,k,j]=-1
def J(q):return np.array([-q[1],q[0]])
def dot(a,b):return np.sum(a*b,axis=0)
def grid(n):
 x=2*np.pi*np.arange(n)/n
 return np.meshgrid(x,x,x,indexing='ij')
def derivative(n):
 k=np.fft.fftfreq(n,d=1/n);k[n//2]=0
 def D(a,i):
  shape=[1]*a.ndim;shape[a.ndim-3+i]=n
  axis=a.ndim-3+i
  return np.fft.ifft(1j*k.reshape(shape)*np.fft.fft(a,axis=axis),axis=axis).real
 return D
def grad(f,D):return np.array([D(f,i) for i in range(3)])
def div(V,D):return sum(D(V[i],i) for i in range(3))
def maxabs(x):return float(np.max(np.abs(x)))
def state(n,onshell=False,e=.8,sa=1.,sb=1.,ea=1.,eb=1.):
 x,y,z=grid(n);o=np.zeros_like(x)
 if not onshell:
  l=.13*np.sin(x)+.1*np.cos(y)+.08*np.sin(z+x)
  P=np.zeros((3,3)+x.shape)
  P[0,0]=.8+.1*np.cos(2*x);P[1,1]=.5+.2*np.sin(y);P[2,2]=.6+.1*np.cos(z)
  P[0,1]=P[1,0]=.1*np.sin(x+y);P[0,2]=P[2,0]=.08*np.cos(x-z);P[1,2]=P[2,1]=.12*np.sin(y+z)
  q=np.array([.3*np.sin(x)+.2*np.cos(y),.2*np.cos(x)+.1*np.sin(z)])
  p=np.array([.2*np.cos(2*x)+.1*np.cos(z),.1*np.sin(2*x)+.1*np.sin(y)])
  A=np.array([.1*np.cos(y),.4*np.sin(x)+.1*np.sin(z),.2*np.sin(y)])
  E=np.array([.1*np.sin(x),.15*np.cos(3*x)+.1*np.sin(z),.2*np.cos(y)])
 else:
  l=o;q=np.array([.3*np.sin(x),.2*np.cos(x)])
  p=np.array([.2*np.cos(2*x),.1*np.sin(2*x)])
  A=np.array([o,.4*np.sin(x),o])
  Ex=e*(.005*np.sin(x)+.035*np.sin(3*x)/3)
  E=np.array([Ex,.15*np.cos(3*x),o])
  # D_s,x=.02cos x+.04cos3x; D_EM,x=.03cos2x+.03cos4x; Gauss gives D_y=−(Ex Ay)'.
  Pxx=1+.01*np.sin(x)+.02*np.sin(3*x)/3+.015*np.sin(2*x)/2+.015*np.sin(4*x)/4
  T=-Ex*A[1]/2
  d=derivative(n)
  U,F,h_s,h_e=fields(l,q,p,A,E,d,e,sa,sb,ea,eb)
  Q=(Pxx**2/2+2*T*T+h_s+h_e)/(2*Pxx)
  P=np.zeros((3,3)+x.shape);P[0,0]=Pxx;P[0,1]=P[1,0]=T;P[1,1]=P[2,2]=Q
 return l,P,q,p,A,E
def fields(l,q,p,A,E,D,e,sa,sb,ea,eb):
 r=np.exp(l);U=grad(q,D)+e*A[:,None]*J(q)[None]
 F=grad(A,D);F=F-np.swapaxes(F,0,1)
 W=.35*dot(q,q)+.05*dot(q,q)**2
 h_s=.5*(sa*dot(p,p)/r**3+sb*r*np.sum(U*U,axis=(0,1)))+r**3*W
 h_e=.5*ea*dot(E,E)/r+.25*eb*np.sum(F*F,axis=(0,1))/r
 return U,F,h_s,h_e
def calc(n,st,N,M,e=.8,sa=1.,sb=1.,ea=1.,eb=1.):
 D=derivative(n);l,P,q,p,A,E=st
 r=np.exp(l);inv=r**-2;vol=r**3
 dl=grad(l,D);dN=grad(N,D);dM=grad(M,D)
 f=N*dM-M*dN;v=inv*f
 U,F,hs,he=fields(l,q,p,A,E,D,e,sa,sb,ea,eb)
 tr=np.einsum('ii...->...',P)*r**2
 # Divergence of weight-one P^{ij}, conformal Christoffel term Γ^k_ij P^{ij}
 dp=np.array([sum(D(P[j,k],j) for j in range(3)) for k in range(3)])
 connection=2*np.einsum('kj...,j...->k...',P,dl)-np.einsum('ii...->...',P)*dl
 dg=-2*r*r*(dp+connection)
 ds=np.einsum('a...,ia...->i...',p,U)
 de=np.einsum('j...,ij...->i...',E,F)
 charge=e*dot(p,J(q));gauss=-div(E,D)-charge
 # Gravitational normal derivative terms (all local N-terms cancel in antisymmetrization).
 def grav(N,dN):
  hess=grad(dN,D)-dl[:,None]*dN[None,:]-dN[:,None]*dl[None,:]
  S=dot(dl,dN)
  for i in range(3):hess[i,i]+=S
  lap=np.einsum('ii...->...',hess)
  g=-r**-1*hess
  for i in range(3):g[i,i]+=r**-1*lap
  pgrad=2*N/vol*(r**4*P)
  for i in range(3):pgrad[i,i]-=N/vol*tr*r*r
  return g,pgrad
 # Full scalar variations including potential (with gauge adjoint), and Maxwell variations.
 def scalar(N):
  Y=N*sb*r*U
  dg=-sum(D(Y[i],i)+e*A[i]*J(Y[i]) for i in range(3))
  dg+=N*vol*(.7+.2*dot(q,q))*q
  dp=N*sa*p/vol
  return dg,dp
 def gauge(N):
  Y=N*eb/r*F
  dg=-np.array([sum(D(Y[i,j],i) for i in range(3)) for j in range(3)])
  dp=N*ea*E/r
  return dg,dp
 measure=(2*np.pi/n)**3
 I=lambda z:float(measure*np.sum(z))
 def br(func):
  a,b=func(N,dN) if func==grav else func(N);c,d=func(M,dM) if func==grav else func(M)
  return I(a*d-b*c)
 bg=br(grav);bs=br(scalar);be=br(gauge)
 pg=I(dot(v,dg));ps=I(dot(v,ds));pe=I(dot(v,de))
 # Independent Lie shift from metric and gauge/scalar canonical transport.
 dv=grad(v,D);lie_g=I(r*r*(2*dot(v,dl)*np.einsum('ii...->...',P)+2*np.einsum('ij...,ij...->...',P,dv)))
 lie_s=I(np.einsum('a...,i...,ia...->...',p,v,grad(q,D)))
 LieA=np.einsum('i...,ij...->j...',v,grad(A,D))+np.einsum('i...,ji...->j...',A,dv)
 lie_e=I(dot(E,LieA));G=I(dot(v,A)*gauss)
 # Hamiltonian constraint density for conformally flat metric
 R=r**-2*(-4*div(dl,D)-2*dot(dl,dl))
 hg=(r**4*np.sum(P*P,axis=(0,1))-.5*tr*tr)/vol-vol*R
 H=hg+hs+he;Dtotal=dg+ds+de
 return dict(normal=[bg,bs,be],expected=[pg,sa*sb*ps,ea*eb*pe],
   sector_errors=[abs(bg-pg),abs(bs-sa*sb*ps),abs(be-ea*eb*pe)],
   combined=bg+bs+be,standard=pg+ps+pe,combined_defect=(bg+bs+be)-(pg+ps+pe),
   gauge_shift_error=abs(lie_g+lie_s+lie_e-(pg+ps+pe+G)),
   constraint_H=maxabs(H),constraint_D_cov=maxabs(Dtotal),constraint_G=maxabs(gauss))
def constitutive():
 import sympy as S
 R=S.Rational; E0=S.eye(3)
 def cross(u,v):return u.cross(v)
 checks=0;bad=[]
 Ls=[S.Matrix([[1,1,0],[0,2,1],[1,0,1]]),S.Matrix([[2,0,1],[1,1,0],[0,1,2]]),S.diag(1,2,3)]
 vecs=[E0[:,i] for i in range(3)]+[E0[:,i]+E0[:,j] for i in range(3) for j in range(i+1,3)]+[S.zeros(3,1)]
 for L in Ls:
  g=L.T*L;C0=g/abs(L.det());gI=g.inv()
  for alpha in [R(1,2),R(3,2),R(4,3)]:
   for t in [0,R(1,3),R(-2,5)]:
    C=alpha*C0;T=t*C;D=(1/alpha+t*t*alpha)*C0
    for e in vecs:
     for b in vecs:
      assert cross(C*e+T*b,T.T*e+D*b)==gI*cross(e,b);checks+=1
    # positive determinant diagonal check, Schur complement of C
    assert D-T.T*C.inv()*T==C0/alpha
  C=C0;D=C0+S.diag(1,0,0)
  witness=next((e,b,cross(C*e,D*b)-gI*cross(e,b)) for e in vecs for b in vecs if cross(C*e,D*b)!=gI*cross(e,b))
  bad.append(dict(g=[[str(x) for x in row] for row in g.tolist()],witness=[[str(x) for x in w] for w in witness]))
 # Exact rational Born-Infeld numerator identity; h_E×h_b denominator cancels.
 rng=np.random.default_rng(919);bi=0
 for k in range(400):
  e=S.Matrix([int(x) for x in rng.integers(-5,6,3)]);b=S.Matrix([int(x) for x in rng.integers(-5,6,3)])
  R0=1+e.dot(e)+b.dot(b)+cross(e,b).dot(cross(e,b))
  u=(1+b.dot(b))*e-e.dot(b)*b;v=(1+e.dot(e))*b-e.dot(b)*e
  assert cross(u,v)==R0*cross(e,b);bi+=1
 return dict(exact_constraints=checks,anisotropic_witnesses=bad,born_infeld_exact=bi,
    born_infeld_background=[dict(B=B,v_perp2=1/(1+B*B),v_parallel2=1.) for B in [0.,.5,1.,2.,4.]])
def mass_test(n,e=.8,m1=.7,m2=1.1):
 x,y,z=grid(n);N=np.ones_like(x);chi=np.sin(2*x);D=derivative(n)
 l,P,q,p,A,E=state(n,True,e=e)
 dW=.5*((m1-.7)*q[0]**2+(m2-.7)*q[1]**2)
 P[1,1]+=dW/(2*P[0,0]);P[2,2]+=dW/(2*P[0,0])
 U,F,hs,he=fields(l,q,p,A,E,D,e,1.,1.,1.,1.)
 H=np.sum(P*P,axis=(0,1))-.5*np.einsum('ii...->...',P)**2+hs+he+dW
 Dcov=np.einsum('a...,ia...->i...',p,U)+np.einsum('j...,ij...->i...',E,F)-2*np.array([sum(D(P[j,k],j) for j in range(3)) for k in range(3)])
 G=-div(E,D)-e*dot(p,J(q))
 def gauged(t):
  c=np.cos(e*chi*t);s=np.sin(e*chi*t)
  def rotate(u):return np.array([c*u[0]+s*u[1],c*u[1]-s*u[0]])
  Q=rotate(q);Pr=rotate(p);Ar=A+t*grad(chi,D)
  _,_,h,k=fields(l,Q,Pr,Ar,E,D,e,1.,1.,1.,1.)
  dm=.5*((m1-.7)*Q[0]**2+(m2-.7)*Q[1]**2)
  return (2*np.pi/n**3)*float(np.sum(h+k+dm))
 eps=1e-5
 bracket=-(gauged(eps)-gauged(-eps))/(2*eps)
 expected=e*(m2-m1)*.03*np.pi
 assert abs(bracket-expected)<1e-8 and max(maxabs(H),maxabs(Dcov),maxabs(G))<1e-8
 return dict(n=n,m1sq=m1,m2sq=m2,e=e,Gauss_normal_bracket_per_area=bracket,analytic=expected,H=maxabs(H),D=maxabs(Dcov),G=maxabs(G))
def tests():
 out=[];shell=[]
 for n in [12,24,36]:
  x,y,z=grid(n);N=.9+.2*np.sin(x)+.1*np.cos(y);M=.8+.3*np.cos(x+y)+.2*np.sin(z)
  for sa,sb,ea,eb in [(1.,1.,1.,1.),(.7,1/.7,.4,2.5),(1.,.5,1.,.8)]:
   t=calc(n,state(n),N,M,sa=sa,sb=sb,ea=ea,eb=eb);t.update(n=n,sa=sa,sb=sb,ea=ea,eb=eb);out.append(t)
 for n in [16,32]:
  x,y,z=grid(n);N=np.ones_like(x)
  for sb,eb in [(1.,1.),(.45,1.),(1.,.7),(.45,.7)]:
   st=state(n,True,sb=sb,eb=eb)
   for harmonic in [1,2]:
    t=calc(n,st,N,np.sin(harmonic*x),sb=sb,eb=eb)
    # Divide integrated bracket by transverse torus area.
    t['bracket_per_area']=t['combined']/(2*np.pi)**2
    t['analytic_per_area']=(sb-1)*.02*np.pi if harmonic==1 else (eb-1)*.06*np.pi
    t.update(n=n,sb=sb,eb=eb,harmonic=harmonic)
    assert max(t['constraint_H'],t['constraint_D_cov'],t['constraint_G'])<1e-9
    assert abs(t['bracket_per_area']-t['analytic_per_area'])<1e-9
    shell.append(t)
 for t in out:
  if t['n']>=24: assert max(t['sector_errors']+[t['gauge_shift_error']])<1e-8
 mass=[mass_test(n,m2=m) for n in [32,48] for m in [.7,1.1]]
 print(json.dumps(dict(mass=mass,constitutive=constitutive(),curved=out,on_shell=shell),indent=2))
if __name__=='__main__':tests()

