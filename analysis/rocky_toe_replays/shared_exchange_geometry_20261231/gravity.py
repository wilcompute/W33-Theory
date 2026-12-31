import numpy as np,json
from scipy.linalg import polar,expm
from scipy.spatial.transform import Rotation
from scipy.integrate import solve_ivp
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
rng=np.random.default_rng(13161)
def sm(v):return np.einsum("i,ijk->jk",v,sig)
def su(R):return expm(-.5j*sm(Rotation.from_matrix(R).as_rotvec()))
def pair(S,A,psi):
 R,T=polar(S@A);return T,su(R).conj().T@psi
maxerr=0
for i in range(100):
 X=rng.normal(size=(3,3));S=np.eye(3)+X@X.T
 A,B=[expm(.15*rng.normal(size=(3,3))) for _ in range(2)]
 psi=rng.normal(size=2)+1j*rng.normal(size=2);psi/=np.linalg.norm(psi)
 S1,p1=pair(S,A,psi);S2,p2=pair(S1,B,p1);S3,p3=pair(S,A@B,psi)
 maxerr=max(maxerr,np.linalg.norm(S2-S3),min(np.linalg.norm(p2-p3),np.linalg.norm(p2+p3)))
assert maxerr<1e-12
# exact infinitesimal polar generator via Sylvester and finite check
from scipy.linalg import solve_sylvester
def inf(S,A):
 O=solve_sylvester(S,S,S@A-A.T@S);return S@A-O@S,O
X=rng.normal(size=(3,3));S=X@X.T+np.eye(3);A=rng.normal(size=(3,3));ds,O=inf(S,A)
assert np.linalg.norm(ds-ds.T)<1e-12 and np.linalg.norm(O+O.T)<1e-12
eps=1e-5;R,T=polar(S@expm(eps*A));Rm,Tm=polar(S@expm(-eps*A));inferr=max(np.linalg.norm((T-Tm)/(2*eps)-ds),np.linalg.norm((R-Rm)/(2*eps)-O))
# Gauge-compatible actual canonical flow. spinor psi represented via complex components.
def pack(E,P,x,k,z):return np.r_[E.ravel(),P.ravel(),x,k,z.real,z.imag]
def unpack(y):return y[:9].reshape(3,3),y[9:18].reshape(3,3),y[18:21],y[21:24],y[24:26]+1j*y[26:28]
def bloch(z):return np.array([(z.conj()@a@z).real for a in sig])
def flow(t,y):
 E,P,x,k,z=unpack(y);v=np.linalg.solve(E.T,k);s=bloch(z);b=np.linalg.solve(E,s)
 return pack(P@E.T@E,-E@P.T@P+np.outer(v,b),b,np.zeros(3),-1j*sm(v)@z)
def invariants(y):
 E,P,x,k,z=unpack(y);J=E@P.T
 # D_A coefficients E^T P -? D=Tr(P.T E A) - k.T A x, matrix coefficient P.T E - x k.T.
 D=P.T@E-np.outer(x,k)
 # rotation angular momentum component using explicit basis
 O=np.array([[[0,0,0],[0,0,-1],[0,1,0]],[[0,0,1],[0,0,0],[-1,0,0]],[[0,-1,0],[1,0,0],[0,0,0]]])
 G=np.array([np.sum(P*(a@E)) for a in O])+bloch(z)/2
 H=np.linalg.norm(P@E.T)**2/2+bloch(z)@np.linalg.solve(E.T,k)
 return np.r_[D.ravel(),G,H,np.linalg.norm(z)**2]
E=np.eye(3);z=np.array([1.,0.],complex);P=np.zeros((3,3));P[0,1]=-.25;P[1,0]=.25
# rotation generator G_z = P[1,0]-P[0,1]+.5; flip P sign to make G=0
P=-P+np.diag([.1,-.2,.3]);k=np.array([.4,.2,.7]);x=np.zeros(3);y=pack(E,P,x,k,z)
v0=invariants(y);assert np.linalg.norm(v0[9:12])<1e-12
Y=solve_ivp(flow,[0,.4],y,rtol=1e-11,atol=1e-13).y.T
drift=max(np.linalg.norm(invariants(a)-v0) for a in Y);assert drift<1e-8
# Simultaneously solve all affine and spin gauge constraints, not just conserve arbitrary charges.
xg=np.array([0.,5/7,0]);kg=np.array([.7,0,0]);Pg=np.outer(kg,xg);yg=pack(E,Pg,xg,kg,z)
assert np.linalg.norm(invariants(yg)[:12])<1e-12
YG=solve_ivp(flow,[0,.4],yg,rtol=1e-11,atol=1e-13).y.T
gauge_drift=max(np.linalg.norm(invariants(a)[:12]) for a in YG);assert gauge_drift<1e-8
# stress tomography at shared geometry, spin aligned w/ momentum
directions=np.vstack((np.eye(3),np.array([[1,1,0],[1,0,1],[0,1,1]])/np.sqrt(2)))
def vec(a):return np.r_[np.diag(a),np.sqrt(2)*a[np.triu_indices(3,1)]]
M=np.array([vec(np.outer(n,n)) for n in directions]);assert np.linalg.matrix_rank(M)==6
def Dgen(y,A):
 E,P,x,k,z=unpack(y);return np.sum(P*(E@A))-k@(A@x)
def Ggen(y,w):
 E,P,x,k,z=unpack(y);return np.sum(P*(np.cross(w,E.T).T))+bloch(z)@w/2
def Hgen(y):return invariants(y)[-2]
def pb(f,g,y):
 h=1e-5; basis=np.eye(len(y))
 a=np.array([(f(y+h*e)-f(y-h*e))/(2*h) for e in basis]);b=np.array([(g(y+h*e)-g(y-h*e))/(2*h) for e in basis])
 return a[:9]@b[9:18]-b[:9]@a[9:18]+a[18:21]@b[21:24]-b[18:21]@a[21:24]+(a[24:26]@b[26:28]-b[24:26]@a[26:28])/2
brerr=0
for _ in range(20):
 E0=expm(.3*rng.normal(size=(3,3)));yy=pack(E0,rng.normal(size=(3,3)),rng.normal(size=3),rng.normal(size=3),rng.normal(size=2)+1j*rng.normal(size=2))
 A,B=rng.normal(size=(2,3,3));a,b=rng.normal(size=(2,3))
 f,g=lambda y:Dgen(y,A),lambda y:Dgen(y,B)
 h,j=lambda y:Ggen(y,a),lambda y:Ggen(y,b)
 brerr=max(brerr,abs(pb(f,g,yy)+Dgen(yy,A@B-B@A)),abs(pb(h,j,yy)-Ggen(yy,np.cross(a,b))),abs(pb(f,h,yy)),abs(pb(f,Hgen,yy)),abs(pb(h,Hgen,yy)))
assert brerr<1e-7
stress_error=0
for n in directions:
 _,W=np.linalg.eigh(sm(n));psi=W[:,-1];s=bloch(psi);assert np.linalg.norm(s-n)<1e-12
 for _ in range(8):
  h=rng.normal(size=(3,3));h=(h+h.T)/2;e=1e-5
  d=(s@np.linalg.solve((np.eye(3)+e*h).T,n)-s@np.linalg.solve((np.eye(3)-e*h).T,n))/(2*e)
  stress_error=max(stress_error,abs(d+n@h@n))
assert stress_error<1e-7
print(json.dumps(dict(spin_energy_transfer=float(bloch(unpack(Y[-1])[4])@np.linalg.solve(unpack(Y[-1])[0].T,k)-bloch(z)@k),invariant_energy_change=float(bloch(unpack(YG[-1])[4])@np.linalg.solve(unpack(YG[-1])[0].T,kg)-bloch(z)@kg),both_constraints_drift=gauge_drift,both_constraints_coframe_change=np.linalg.norm(unpack(YG[-1])[0]-E),stress_error=stress_error,bracket_error=brerr,polar_cocycle_error=maxerr,inf_error=inferr,conservation_drift=drift,coframe_change=np.linalg.norm(unpack(Y[-1])[0]-E),initial_G=v0[9:12].tolist(),final_G=invariants(Y[-1])[9:12].tolist(),stress_sv=np.linalg.svd(M,compute_uv=False).tolist()),indent=2))
