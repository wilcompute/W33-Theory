import numpy as np,json
def experiment(n,order):
 x=np.arange(n)*2*np.pi/n;h=2*np.pi/n
 if order=='spectral':
  k=np.fft.fftfreq(n,1/n);D=np.fft.ifft(1j*k[:,None]*np.fft.fft(np.eye(n),axis=0),axis=0).real
 else:
  I=np.eye(n);D=(np.roll(I,-1,axis=0)-np.roll(I,1,axis=0))/(2*h)
  if order==4:D=(8*(np.roll(I,-1,axis=0)-np.roll(I,1,axis=0))-(np.roll(I,-2,axis=0)-np.roll(I,2,axis=0)))/(12*h)
 q=np.array([.19*np.sin(x)+.06*np.cos(2*x),-.13*np.cos(x)+.07*np.sin(2*x)])
 a=np.array([1,-1])[:,None]+q@D.T
 gam=1/np.sqrt(-a[0]*a[1]);assert np.min(-a[0]*a[1])>0
 psi=np.array([(.8+.17*np.sin(2*x))*np.exp(1j*(x+.12*np.cos(x))),(.9+.13*np.cos(x))*np.exp(-1j*(2*x-.2*np.sin(x)))])
 j=np.imag(np.conj(psi)*(psi@D.T))
 N=.7+np.cos(x)+.3*np.sin(2*x);M=.4+.3*np.sin(x)-.5*np.cos(3*x);V=.2+.7*np.cos(2*x);W=.3+.2*np.sin(3*x)
 def control(P):
  C=P*a-j
  def fun(kind,f):
   w=np.tile(f,(2,1)) if kind=='D' else np.array([f*gam,-f*gam])
   dA=w*P
   if kind=='H': dA=dA-(f*gam*(C[0]-C[1]))[None,:]/(2*a)
   gq=-dA@D.T;gp=w*a
   gz=.5j*(w*(psi@D.T)+(w*psi)@D.T)
   return h*np.sum(w*C),gq,gp,gz
  def pb(f,g):
   _,q,p,z=f;_,r,s,w=g
   return h*(np.sum(q*s-p*r)+2*np.imag(np.vdot(z,w)))
  F=[(fun('H',N),fun('H',M),fun('D',gam**2*(N*(D@M)-M*(D@N)))),(fun('D',V),fun('H',N),fun('H',V*(D@N))),(fun('D',V),fun('D',W),fun('D',V*(D@W)-W*(D@V)))]
  vals=[(float(pb(f,g)),float(t[0]),float(pb(f,g)-t[0])) for f,g,t in F]
  return vals
 P=np.array([.3*np.sin(2*x)+.2,.4*np.cos(x)-.5])
 return dict(n=n,method=order,min_h=float(np.min(-a[0]*a[1])),off_shell=control(P),on_shell=control(j/a))
out=[experiment(n,ord) for ord in (2,4,'spectral') for n in (27,81,243)]
from scipy.linalg import polar
def exact_transport(n):
 x=np.arange(n)*2*np.pi/n;k=np.arange(-n//2+1,n//2+1);f=np.fft.fftfreq(n,1/n);D=np.fft.ifft(1j*f[:,None]*np.fft.fft(np.eye(n),axis=0),axis=0).real
 def frame(q):
  a=1+D@q;assert np.min(a)>0
  return polar(np.sqrt(a)[:,None]*np.exp(1j*(x+q)[:,None]*k)/np.sqrt(n))[0]
 q=.05*np.sin(x);u=.07*np.cos(2*x);v=.09*np.sin(3*x)
 U0=frame(q);U1=frame(q+u);U2=frame(q+u+v);U3=frame(q+v)
 loop=(U0@U3.conj().T)@(U3@U2.conj().T)@(U2@U1.conj().T)@(U1@U0.conj().T)
 assert np.linalg.norm(loop-np.eye(n))<1e-12
 # Directional derivative flat Maurer-Cartan check, central differences on two independent coordinate changes.
 h=1e-4
 def A(q,u):
  return 1j*(frame(q+h*u)-frame(q-h*u))@frame(q).conj().T/(2*h)
 Au,Av=A(q,u),A(q,v);curv=-(A(q+h*u,v)-A(q-h*u,v))/(2*h)+(A(q+h*v,u)-A(q-h*v,u))/(2*h)-1j*(Au@Av-Av@Au)
 # Smooth vector can be mapped using exact frame vs unorthogonalized continuum pullback. 
 c=np.zeros(n,complex);c[n//2+1]=.8;c[n//2-2]=.6
 raw=np.sqrt(1+D@q)*np.exp(1j*(x+q))*.8/np.sqrt(n)+np.sqrt(1+D@q)*np.exp(-2j*(x+q))*.6/np.sqrt(n)
 return dict(n=n,loop_error=float(np.linalg.norm(loop-np.eye(n))),curvature_error=float(np.linalg.norm(curv)),smooth_pullback_error=float(np.linalg.norm(U0@c-raw)))
print(json.dumps(dict(local=out,exact_transport=[exact_transport(n) for n in (9,27,81)]),indent=2))
