"""Analytic derivative Monte Carlo period-pairing WP estimate for explicit Tian-Yau CICY.
Random line x, random plane y (Crofton measure omega_x^2 omega_y).
Closed pullback variation of residue form, not assumed harmonic KS norm.
Finite sample estimator, not precision physical prediction.
"""
import numpy as np,itertools as it
from toe_20261211_tianyau_cayley_residue import B,C
from collections import Counter
rng=np.random.default_rng(12879);M=np.array([[1,0,0,0],[0,2,0,0],[0,0,0,3],[0,0,4,0]])
def rnd(n,m):return np.linalg.qr(rng.normal(size=(n,m))+1j*rng.normal(size=(n,m)))[0]
def roots(L):
 a,b=L.T
 co=[sum(a**3),3*sum(a*a*b),3*sum(a*b*b),sum(b**3)]
 return [L@np.array([1,t]) for t in np.roots(co[::-1])]
def samples(n):
 for _ in range(n):
  for x in roots(rnd(4,2)):
   plane=rnd(4,3);row=x@M@plane
   _,_,vh=np.linalg.svd(row[None,:]);line=plane@vh[1:].conj().T
   for y in roots(line):
    assert abs(x@M@y)<1e-7*np.linalg.norm(x)*np.linalg.norm(y)
    yield x,y
modes=B[0]
def point(x,y,eps=2e-5,scale=1):
 px,py=np.argmax(abs(x)),np.argmax(abs(y));ix=[i for i in range(4) if i!=px];iy=[i for i in range(4) if i!=py]
 x=x/x[px];y=y/y[py];z=np.r_[x[ix],y[iy]]
 def unpack(z):
  x=np.ones(4,complex);y=x.copy();x[ix]=z[:3];y[iy]=z[3:];return x,y
 def data(z):
  x,y=unpack(z)
  J=np.zeros((3,6),complex);J[0,:3]=3*x[ix]**2;J[1,3:]=3*y[iy]**2;J[2,:3]=(M@y)[ix];J[2,3:]=(x@M)[iy]
  P=np.zeros((3,10),complex);PJ=np.zeros((3,6,10),complex)
  for j,m in enumerate(modes):
   ex=np.array(m[:8]);r=np.argmax(m[8:]);xy=np.r_[x,y]
   P[r,j]=np.prod(xy**ex)
   for a,k in enumerate(ix+[4+i for i in iy]):
    if ex[k]:
     e=ex.copy();e[k]-=1;PJ[r,a,j]=ex[k]*np.prod(xy**e)
  # Trivial coordinate rescaling x0: variation of all P by x0 partial_x0.
  P[:,9]=[3*x[0]**3,0,x[0]*y[0]]
  if 0 in ix:PJ[0,ix.index(0),9]=9*x[0]**2;PJ[2,ix.index(0),9]=y[0]
  if 0 in iy:PJ[2,3+iy.index(0),9]=x[0]
  return J,P,PJ
 def metric(z):
  G=np.zeros((6,6),complex)
  for a in [0,3]:
   w=z[a:a+3];h=1+np.vdot(w,w).real
   G[a:a+3,a:a+3]=np.eye(3)/h-np.outer(w,w.conj())/h**2
  return G
 J,P,PJ=data(z);G=metric(z)
 piv=max(it.combinations(range(6),3),key=lambda a:abs(np.linalg.det(J[:,a])));free=[i for i in range(6) if i not in piv]
 Jp=J[:,piv];N=np.zeros((6,3),complex);N[free]=np.eye(3);N[list(piv)]=-np.linalg.solve(Jp,J[:,free])
 Gx=N[:3].conj().T@G[:3,:3]@N[:3];Gy=N[3:].conj().T@G[3:,3:]@N[3:]
 mixed=((np.linalg.det(Gx+Gy)+np.linalg.det(Gy-Gx))/2-np.linalg.det(Gy)).real
 assert mixed>0
 weight=1/(abs(np.linalg.det(Jp))**2*mixed)
 # Analytic Hessian of three polynomials.
 H=np.zeros((3,6,6),complex);H[0,:3,:3]=np.diag(6*x[ix]);H[1,3:,3:]=np.diag(6*y[iy])
 H[2,:3,3:]=M[np.ix_(ix,iy)];H[2,3:,:3]=H[2,:3,3:].T
 Gi=np.zeros((6,6),complex)
 for a0 in [0,3]:
  w=z[a0:a0+3];hh=1+np.vdot(w,w).real
  Gi[a0:a0+3,a0:a0+3]=hh*(np.eye(3)+np.outer(w,w.conj()))
 assert np.allclose(Gi@G,np.eye(6))
 Gi[:3,:3]*=scale
 L=Gi@J.conj().T;C0=J@L;Cinv=np.linalg.inv(C0);yy=Cinv@P;v=-L@yy
 K=np.zeros((10,3,3),complex);a=np.zeros(10,complex)
 for j in range(3):
  w=N[:,j];dGi=np.zeros((6,6),complex)
  for a0 in [0,3]:
   zz=z[a0:a0+3];u=w[a0:a0+3];hh=1+np.vdot(zz,zz).real
   dGi[a0:a0+3,a0:a0+3]=np.vdot(zz,u)*(np.eye(3)+np.outer(zz,zz.conj()))+hh*np.outer(u,zz.conj())
  dGi[:3,:3]*=scale
  dJ=np.einsum('ijk,k->ij',H,w);dP=np.einsum('ijk,j->ik',PJ,w)
  dL=dGi@J.conj().T;dC=dJ@L+J@dL
  dz=-dL@yy-L@Cinv@(dP-dC@yy)
  dL=dGi.conj().T@J.conj().T+Gi@dJ.conj().T;dC=J@dL
  db=-dL@yy+L@Cinv@dC@yy
  K[:,:,j]=db[free].T;a+=dz[free[j]]
 dJ=np.einsum('ijk,ka->ija',H,v)+PJ
 a-=np.einsum('ij,jia->a',np.linalg.inv(Jp),dJ[:,piv,:])
 # Independent exact holomorphic lift for trivial coordinate rescaling.
 # x coordinates transform x_i -> exp(-t delta_i0) x_i, then rechart.
 v0=np.zeros(6,complex);v0[:3]=[(int(px==0)-int(i==0))*x[i] for i in ix]
 assert np.allclose(J@v0,-P[:,9])
 dv=np.array([int(px==0)-int(i==0) for i in ix]+[0]*3)
 # In affine chart rehomogenizing the equations multiplies them by
 # exp(3t if px=0), exp(t if px=0); account for defining-section factors.
 j0=np.einsum('ijk,k->ij',H,v0)+PJ[:,:,9]
 a0=sum(dv[free])-np.trace(np.linalg.solve(Jp,j0[:,piv]))
 assert abs(a0+1)<1e-7
 # wedge pairing chi_i with conjugate chi_j in residue coordinates.
 q=np.einsum('aij,bji->ab',K,K.conj())
 return weight,a,q
def calc(rows):
 w=np.array([a[0] for a in rows]);w/=w.sum();a=np.array([a[1] for a in rows]);q=np.array([a[2] for a in rows])
 avg=w@a;G=np.einsum('a,aij->ij',w,q)-np.einsum('a,ai,aj->ij',w,a,a.conj())+np.outer(avg,avg.conj())
 G=(G+G.conj().T)/2
 # Symmetry averaging exact: x phases a,b,c paired y opposite.
 perm=[0,1,3,2];chars=[tuple((m[i]-m[4+perm[i]])%3 for i in range(1,4)) for m in modes]+[(0,0,0)]
 G*=np.array([[a==b for b in chars] for a in chars])
 return G,1/(w@w)
# Cross-fitted control variates from two cohomologous normal lifts.
# Integral means of their a and q-aa* differences vanish by Stokes.
# Use zero-mean trivial deformation norm/cross and mean a9=-1.
# Group by random line (9 correlated roots), train on disjoint groups.
def features(rows):
 w=np.array([t[0] for t in rows]);a=np.array([t[1] for t in rows]);q=np.array([t[2] for t in rows])
 raw=q-a[:,:,None]*a[:,None,:].conj()
 return w,a,raw
A=[];B2=[]
for x,y in samples(3600):
 A.append(point(x,y,scale=1));B2.append(point(x,y,scale=4))
 if len(A)%8100==0:print('paired points',len(A),flush=True)
w,a,raw=features(A);w2,b,raw2=features(B2);assert np.allclose(w,w2)
# Symmetry restricts physical blocks. Use paired difference as zero-mean
# feature, plus known trivial a expectation. Trivial cross controls
# depend on physical mean a; avoid learning those on the evaluation set.
perm=[0,1,3,2];chars=[tuple((m[i]-m[4+perm[i]])%3 for i in range(1,4)) for m in modes]+[(0,0,0)]
mask=np.array([[u==v for v in chars] for u in chars])
def moments(ids,t):
 z=w[ids];z=z/z.sum()
 return np.einsum('a,a...->...',z,t[ids])
for n in [8100,16200,32400]:
 ids=np.arange(n);g=ids//9
 results=[]
 for fold in [0,1]:
  train=ids[g%2!=fold];test=ids[g%2==fold]
  av=moments(train,a)
  # a9=-1 globally; raw99 integral=-1. Cross raw_i9 integral=av_i.
  controls=np.column_stack([(a[:,9]+1).real,(a[:,9]+1).imag,(raw[:,9,9]+1).real,
    (raw[:,8,9]-av[8]).real,(raw[:,8,9]-av[8]).imag,
    (raw[:,4,9]-av[4]).real,(raw[:,2,9]-av[2]).real])
  # paired differences of each target independently; cross controls
  # with estimated means can introduce training noise, so use only
  # exactly known a9, raw99 and paired differences in final estimator.
  controls=controls[:,:3]
  def estimate(target,delta):
   tt=target.reshape(len(w),-1);dd=delta.reshape(len(w),-1);out=[]
   for j in range(tt.shape[1]):
    X=np.column_stack([controls,dd[:,j].real,dd[:,j].imag])
    m=moments(train,X);Y=tt[:,j]-moments(train,tt[:,j]);Xc=X[train]-m
    sw=np.sqrt(w[train]/np.mean(w[train]))
    coef=np.linalg.lstsq(Xc*sw[:,None],Y[train]*sw,rcond=1e-8)[0]
    out.append(moments(test,tt[:,j])-moments(test,X)@coef)
   return np.array(out).reshape(target.shape[1:])
  aa=estimate(a,a-b);rr=estimate(raw,raw-raw2)
  G=(rr+np.outer(aa,aa.conj()))*mask;G=(G+G.conj().T)/2
  results.append(G)
 G=sum(results)/2
 base,_=calc(A[:n]);alt,_=calc(B2[:n])
 print('n',n,'base eig',np.linalg.eigvalsh(base[:9,:9]),'alternate eig',np.linalg.eigvalsh(alt[:9,:9]),flush=True)
 print('crossfit eig',np.linalg.eigvalsh(G[:9,:9]),'fold discrepancy',np.linalg.norm(results[0][:9,:9]-results[1][:9,:9]),'trivial cross base/alt/cv',*[np.linalg.norm(t[:9,9]) for t in [base,alt,G]],flush=True)
print('PASS paired lift and exact trivial holomorphic lift control; no claim of convergence absent fold agreement')
