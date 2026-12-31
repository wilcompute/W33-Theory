import numpy as np, sympy as s, json,itertools as it
a=s.Matrix([[1,0,0],[0,1,0],[0,0,1],[1,-1,0],[1,0,-1],[0,1,-1]])
g0=s.eye(3)-s.ones(3)/4
assert a.T*a/4==g0
# Exact direct ambient tangent no-go witness, quarter-turn spacing h=pi/2.
def tangent(x):
 E=s.zeros(12,3)
 for j in range(6):
  ang=s.pi/2*sum(a[j,k]*x[k] for k in range(3))
  for k in range(3):
   E[2*j,k]=-s.sin(ang)*a[j,k];E[2*j+1,k]=s.cos(ang)*a[j,k]
 return E
E0=tangent((0,0,0));neighbor_ranks=[]
for i in range(3):
 y=tuple(1 if j==i else 0 for j in range(3));E1=tangent(y)
 rank=E0.row_join(E1).rank()
 assert rank>4
 neighbor_ranks.append(rank)
# Exact polar chart canonical transform theta = A y + B chi; first three theta fix y.
P=a.row_join(s.zeros(6,3))
P[3:,3:]=s.eye(3)
assert P.det()==1
# Metric map from squared radii; six independent pointwise metric coordinates.
symidx=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
B=s.Matrix([[a[j,u]*a[j,v] for j in range(6)] for u,v in symidx])
assert B.det()==-1
r=s.symbols('r0:6',positive=True)
G=a.T*s.diag(*[x*x for x in r])*a
h=s.Matrix([G[i,j] for i,j in symidx])
Jac=h.jacobian(r)
assert s.factor(Jac.det())==-64*s.prod(r)
# On chi=pchi=0 second-class surface radial symplectic form remains exactly standard.
J=s.zeros(18);J[:9,9:]=s.eye(9);J[9:,:9]=-s.eye(9)
inds=[6,7,8,15,16,17];other=[i for i in range(18) if i not in inds]
C=J.extract(inds,inds);cross=J.extract(other,inds)
Jdirac=J.extract(other,other)-cross*C.inv()*J.extract(inds,other)
J6=s.zeros(12);J6[:6,6:]=s.eye(6);J6[6:,:6]=-s.eye(6)
assert Jdirac==J6
# Canonical metric-variable momentum transformation preserves pairings.
pi=s.Matrix(s.symbols('p0:6'))
pmetric=Jac.T.inv()*pi
def pb(f,g):
 return sum(s.diff(f,r[i])*s.diff(g,pi[i])-s.diff(f,pi[i])*s.diff(g,r[i]) for i in range(6))
assert s.Matrix(6,6,lambda i,j:s.cancel(pb(h[i],pmetric[j])))==s.eye(6)
assert all(s.simplify(pb(pmetric[i],pmetric[j]))==0 for i,j in it.combinations(range(6),2))
# Material coordinates plus independent physical polar variables: measured chord metric fit.
an=np.array(a,float);gn0=np.array(g0,float)
ed=np.array([e for e in it.product(range(2),repeat=3) if any(e)],int)
Lfit=np.array([[e[0]**2,e[1]**2,e[2]**2,2*e[0]*e[1],2*e[0]*e[2],2*e[1]*e[2]] for e in ed],float)
Linv=np.linalg.pinv(Lfit)
def tr(F,e):return np.roll(F,tuple(-int(i) for i in e),axis=(0,1,2))
def D(F,h):return np.stack([(np.roll(F,-1,axis=i)-np.roll(F,1,axis=i))/(2*h) for i in range(3)],axis=-1)
def gram_coords(v):
 G=np.zeros(v.shape[:-1]+(3,3))
 for i,(u,w) in enumerate(symidx):G[...,u,w]=G[...,w,u]=v[...,i]
 return G
def geometry(T,y,R,chi,h,base):
 # y is periodic coordinate displacement; global affine phase base=(x,y,z)
 yy=y+base
 theta=np.einsum('...i,ji->...j',yy,an)
 theta[...,3:]+=chi
 X=np.stack([R*np.cos(theta),R*np.sin(theta)],axis=-1).reshape(T.shape+(12,))
 q=np.stack([np.sum((tr(X,e)-X)**2,axis=-1)/h**2 for e in ed],axis=-1)
 qavg=(q+np.stack([tr(q[...,i],-e) for i,e in enumerate(ed)],axis=-1))/2
 hfit=np.einsum('ie,...e->...i',Linv,qavg)
 G=gram_coords(hfit)
 assert np.min(np.linalg.eigvalsh(G))>0
 opt=qavg-np.einsum('ei,...i->...e',Lfit,hfit)
 Dy=D(y,h)+np.eye(3)
 assert np.min(abs(np.linalg.det(Dy)))>.2
 E=np.concatenate([D(T,h)[...,None,:],Dy],axis=-2)
 iJ=np.linalg.inv(Dy)
 Geff=np.einsum('...ki,...kl,...lj->...ij',iJ,G,iJ)
 eta=np.zeros(T.shape+(4,4));eta[...,0,0]=-1;eta[...,1:,1:]=Geff
 g=np.einsum('...Ai,...AB,...Bj->...ij',E,eta,E)
 assert np.min(np.linalg.eigvalsh(g))>0
 vel=np.linalg.solve(np.swapaxes(Dy,-1,-2),D(T,h)[...,None])[...,0]
 b=np.linalg.solve(Geff,vel[...,None])[...,0]
 n=np.concatenate([np.ones(T.shape+(1,)),b],axis=-1)
 n=n/np.sqrt(1-np.einsum('...i,...ij,...j->...',b,Geff,b))[...,None]
 return E,n,g,G,opt,eta
def vec(forward,N,xi):
 E,n,*_=forward
 return N[...,None]*n+np.einsum('...Ai,...i->...A',E,xi)
def bracket(T,y,R,chi,h,base,N,xi,M,zeta):
 F=geometry(T,y,R,chi,h,base);E,n,g,G,opt,eta=F
 V=vec(F,N,xi);U=vec(F,M,zeta)
 # Only material embedding variables transformed, radial and relative phases physical.
 eps=1e-5
 def displaced(W,eps):return geometry(T+eps*W[...,0],y+eps*W[...,1:],R,chi,h,base)
 B=(vec(displaced(U,eps),N,xi)-vec(displaced(U,-eps),N,xi)-vec(displaced(V,eps),M,zeta)+vec(displaced(V,-eps),M,zeta))/(2*eps)
 HC=-np.einsum('...A,...AB,...B->...',n,eta,B)
 DC=np.linalg.solve(g,np.einsum('...Ai,...AB,...B->...i',E,eta,B)[...,None])[...,0]
 rec=np.max(abs(B-vec(F,HC,DC)))
 return HC,DC,float(rec),G,opt
def trial(L,curved):
 h=2*np.pi/L;base=np.moveaxis(np.indices([L]*3)*h,0,-1);x,y,z=np.moveaxis(base,-1,0)
 T=curved*(.045*np.sin(x+y)+.025*np.cos(z+x))
 yp=np.stack([.018*np.sin(y+z),.012*np.cos(x+z),.017*np.sin(x-y)],axis=-1)
 radius=h/(4*np.sin(h/2))
 R=radius*(1+.04*np.stack([np.sin(x),np.cos(y),np.sin(z),np.cos(x+y),np.sin(y+z),np.cos(x+z)],axis=-1))
 chi=.01*np.stack([np.sin(y),np.cos(z),np.sin(x+z)],axis=-1)
 N=.8+.3*np.sin(x+z);M=.5+.2*np.cos(x-y)+.1*np.sin(z)
 z0=np.zeros_like(yp)
 HC,DC,rec,G,opt=bracket(T,yp,R,chi,h,base,N,z0,M,z0)
 want=np.linalg.solve(G,(N[...,None]*D(M,h)-M[...,None]*D(N,h))[...,None])[...,0]
 err=float(np.max(abs(DC-want)));hpart=float(np.max(abs(HC)))
 if not curved:assert err<5e-9 and hpart<5e-9
 assert rec<1e-12
 # Finite homogeneous radial metric exact reconstruction with radius to calibrate chord lengths.
 yh=np.zeros_like(yp);zh=np.zeros_like(chi)
 rh=np.ones_like(R)*radius*np.array([.94,1.03,1.05,.97,1.02,1.01])
 stat=geometry(np.zeros_like(T),yh,rh,zh,h,base)
 gh_expected=an.T@np.diag([.94**2/4,1.03**2/4,1.05**2/4,.97**2/4,1.02**2/4,1.01**2/4])@an
 homo=float(np.max(abs(stat[3]-gh_expected)));assert homo<1e-12
 # Distinct radial configurations produce distinct exact structure coefficients.
 R2=R*1.15
 hc2,dc2,rec2,G2,opt2=bracket(T*0,yp,R2,chi,h,base,N,z0,M,z0)
 hc1,dc1,rec1,G1,opt1=bracket(T*0,yp,R,chi,h,base,N,z0,M,z0)
 scaling=float(np.max(abs(dc2*1.15**2-dc1)));assert scaling<1e-9
 return dict(L=L,curved=bool(curved),NN_normal_component=hpart,NN_shift_drift_from_static_metric=err,
 decomposition_error=rec,minimum_physical_metric_eigenvalue=float(np.min(np.linalg.eigvalsh(G))),
 chord_fit_optical_residual=float(np.max(abs(opt))),homogeneous_radial_chord_metric_residual=homo,
 scaling_of_structure_coefficient_residual=scaling)

# Explicit inverse metric chart and exact supplied continuum DeWitt pullback at flat point.
u=s.symbols('g11 g22 g33 g12 g13 g23',real=True)
invB=s.Matrix([u[0]+u[3]+u[4],u[1]+u[3]+u[5],u[2]+u[4]+u[5],-u[3],-u[4],-u[5]])
assert B*invB==s.Matrix(u)
def Hb(i):
 m=s.zeros(3);j,k=symidx[i];m[j,k]=m[k,j]=1
 return m
gn=g0.inv()
Bmetric=s.Matrix(6,6,lambda i,j:s.trace(gn*Hb(i)*gn*Hb(j))-s.trace(gn*Hb(i))*s.trace(gn*Hb(j)))
Mmetric=4*Bmetric.inv()
Mr=B.inv()*Mmetric*B.T.inv()
assert B*Mr*B.T==Mmetric
assert sum(v<0 for v in np.linalg.eigvalsh(np.array(Mr,float)))==1

if __name__=='__main__':
 rows=[trial(L,c) for L in [4,8,12] for c in [0,1]]
 print(json.dumps(dict(neighbor_tangent_union_ranks=neighbor_ranks,polar_transform_determinant=1,
   radial_metric_jacobian_determinant=str(s.factor(Jac.det())),relative_phase_dirac_radial_form="six exact canonical pairs",
   metric_momentum_canonical_bracket="exact 36 delta entries and all 15 momentum brackets",inverse_metric_radius_squared=list(map(str,invB)),supplied_DeWitt_radial_kinetic_signature=[5,1],material_rebase=rows,all_assertions_passed=True),indent=2))
