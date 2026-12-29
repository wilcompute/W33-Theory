#!/usr/bin/env python3
"""GT causal rod metric/action angles and fixed-metric nonabelian curvature."""
import numpy as np, sympy as sy, json, itertools
from scipy.linalg import expm,polar
rng=np.random.default_rng(13140); d=3
I=np.eye(3)
def mx(x):return float(np.max(np.abs(x)))
def herm(a):return (a+a.conj().T)/2
def root(a):
 w,u=np.linalg.eigh(herm(a));assert min(w)>0
 return (u*np.sqrt(w))@u.conj().T
def gt(Q):
 return np.concatenate([np.linalg.eigvalsh(Q[:k,:k])[::-1] for k in range(1,4)])
def reconstruct(a):
 n=a[0];mu=a[1:3];la=a[3:6]
 assert 1>la[0]>mu[0]>la[1]>mu[1]>la[2]>0 and mu[0]>n>mu[1]
 R2=np.array([[n,np.sqrt((mu[0]-n)*(n-mu[1]))],[np.sqrt((mu[0]-n)*(n-mu[1])),mu.sum()-n]])
 # unique eigenvectors with first component positive, order descending
 _,U=np.linalg.eigh(R2);U=U[:,::-1];U*=np.sign(U[0,:])
 xi=np.array([np.sqrt(-np.prod(x-la)/(x-mu[1-j])) for j,x in enumerate(mu)])
 v=U@xi
 R=np.block([[R2,v[:,None]],[v[None,:],np.array([[la.sum()-mu.sum()]])]])
 assert mx(gt(R)-a)<1e-12
 return R
idx=[(k,j) for k in range(1,4) for j in range(k)]
def projs(q):
 es=[]
 for k in range(1,4):
  _,u=np.linalg.eigh(herm(q[:k,:k]));u=u[:,::-1]
  for j in range(k):
   a=np.zeros((3,3),complex);a[:k,:k]=np.outer(u[:,j],u[:,j].conj())
   es.append(a)
 return np.array(es)
def flow(z,index,t):
 q=I-z.conj().T@z;e=projs(q)[index]
 return z@(I+(np.exp(1j*t)-1)*e)
def torus(a,t,order=range(6)):
 z=root(I-reconstruct(a)).astype(complex)
 for j in order:z=flow(z,j,t[j])
 return z
def frame(z):
 return np.vstack([root(I-z.conj().T@z),z])
def metricvec(R):return np.array([R[i,j]*(1 if i==j else np.sqrt(2)) for i,j in [(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]])
def jac(a,f,eps=2e-6):
 n=len(a);return np.array([(f(a+eps*np.eye(n)[j])-f(a-eps*np.eye(n)[j]))/(2*eps) for j in range(n)])
def pure_derivs(a,t,eps=1e-6):
 r=np.r_[a,t]
 return jac(r,lambda x:frame(torus(x[:6],x[6:])),eps)
def Fmat(dv):return -2*np.imag(np.einsum('aij,bij->ab',dv.conj(),dv))/3
def link(v,w):return polar(v.conj().T@w)[0]
def wilson(vs):
 p=np.eye(3,dtype=complex)
 for i,v in enumerate(vs):p=p@link(v,vs[(i+1)%len(vs)])
 return p
chart=[]
for trial in range(24):
 a0=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
 q=a0.conj().T@a0;q=.1*I+.72*q/np.linalg.norm(q,2)
 a=gt(q);r=reconstruct(a);z0=torus(a,np.zeros(6))
 t=rng.uniform(-1,1,6);z=torus(a,t)
 order=rng.permutation(6)
 assert mx(torus(a,t,order)-z)<2e-12 and mx(gt(I-z.conj().T@z)-a)<2e-12
 assert mx(torus(a,t+2*np.pi*np.eye(6)[trial%6])-z)<2e-12
 # 6 real rod Gram entries, canonical moment via inverse transpose Jacobian
 J=jac(a,lambda x:metricvec(reconstruct(x))).T
 assert np.linalg.matrix_rank(J)==6
 # F in lambda,theta coordinates
 dv=pure_derivs(a,t);fm=Fmat(dv)
 target=np.block([[np.zeros((6,6)),I6:=np.eye(6)/3],[-I6,np.zeros((6,6))]])
 ferr=mx(fm-target);assert ferr<3e-7
 # Berry A angular and radial direct
 v=frame(z);A=-np.imag(np.einsum('ij,aij->a',v.conj(),dv))/3
 ar=mx(A[:6]);ath=mx(A[6:]-(a-1)/3);assert max(ar,ath)<2e-7
 # actual induced metric coordinates g and momenta p : A differs from sum p·dg by exact differential
 p=-np.linalg.solve(J.T,t)/3
 # chain derivative verify transformed canonical F via numerical derivative of (g,p)
 def gp(x):
  aa,tt=x[:6],x[6:]
  jj=jac(aa,lambda y:metricvec(reconstruct(y))).T
  return np.r_[metricvec(reconstruct(aa)),-np.linalg.solve(jj.T,tt)/3]
 DD=jac(np.r_[a,t],gp,1e-5).T
 can=np.block([[np.zeros((6,6)),-np.eye(6)],[np.eye(6),np.zeros((6,6))]])
 perr=mx(DD.T@can@DD-fm)
 assert perr<2e-4
 # concrete tetrahedron of three branch rods, six squared distances invert Gram exactly
 Rr=root(r)
 lengths=np.array([np.dot(Rr[:,i],Rr[:,i]).real for i in range(3)]+[np.linalg.norm(Rr[:,i]-Rr[:,j])**2 for i,j in [(0,1),(0,2),(1,2)]])
 gram=np.diag(lengths[:3])
 for k,(i,j) in enumerate([(0,1),(0,2),(1,2)]):gram[i,j]=gram[j,i]=(lengths[i]+lengths[j]-lengths[k+3])/2
 assert mx(gram-r)<1e-12
 chart.append(dict(a=a.tolist(),jacdet=float(np.linalg.det(J)),minR=float(np.linalg.eigvalsh(r).min()),Ferr=ferr,A_radial=ar,A_angular=ath,canonical_metric_pullback=perr,tetra_volume=float(np.sqrt(np.linalg.det(r))/6),rod_Gram_error=mx(gram-r)))
# rational nonabelian curvature witness for commuting trace-power flow generators.
# choose rational real B, and rational complex B, S,Z by Cayley construction.
def rational_f(B):
 I=sy.eye(3);B2=(B**2).applyfunc(sy.expand);inv=(I+B2).inv(method='DM').applyfunc(sy.expand);S=((I-B2)*inv).applyfunc(sy.expand);Z=(2*B*inv).applyfunc(sy.expand);Q=(S**2).applyfunc(sy.expand);M=I-Q
 assert (S*S+Z*Z-I).applyfunc(sy.simplify)==sy.zeros(3)
 grads=[]
 for k in range(1,4):
  for l in range(1,k+1):
   g=sy.zeros(3);g[:k,:k]=(l*Q[:k,:k]**(l-1)).applyfunc(sy.expand);grads.append(g)
 return S,Z,Q,M,grads
B=sy.Matrix([[1,2,0],[2,3,1],[0,1,2]])/16
S,Z,Q,M,E=rational_f(B)
K=(S*(E[0]*M*E[2]-E[2]*M*E[0])*S).applyfunc(sy.simplify)
assert K.trace()==0 and K!=sy.zeros(3)
# seek exact complex determinant nonzero for mixed commuting trace gradients
Bc=sy.Matrix([[1,2+sy.I,sy.I],[2-sy.I,3,1+sy.I],[-sy.I,1-sy.I,2]])/16
Sc,Zc,Qc,Mc,Ec=rational_f(Bc)
coeffA=[1,1,0,0,1,0];coeffB=[0,1,1,1,0,1]
A=sum((x*e for x,e in zip(coeffA,Ec)),sy.zeros(3));B2=sum((x*e for x,e in zip(coeffB,Ec)),sy.zeros(3))
K2=(Sc*(A*Mc*B2-B2*Mc*A).applyfunc(sy.expand)*Sc).applyfunc(sy.expand)
tr=sy.simplify(K2.trace());det=sy.expand(K2.det(method='domain-ge'));assert tr==0 and det!=0 and sy.re(det)==0
print_stderr=False
# actual finite quadrilateral holonomies from same-action torus, both real and complex base.
# Choose directions as combinations of eigenvalue gradients, converting trace-power gradient at base.
def coeffs_for_powers(q,cs):
 out=[]
 z=0
 for k in range(1,4):
  es=np.linalg.eigvalsh(q[:k,:k])[::-1]
  for val in es:out.append(sum(cs[z+l-1]*l*val**(l-1) for l in range(1,k+1)))
  z+=k
 return np.array(out)
outloops=[]
def matrix(a):return np.array(a.evalf()).astype(complex)
for case,S0,Z0,Q0,MM,c1,c2,An,Bn,F_exact in [
 ('real',S,Z,Q,M,[1,0,0,0,0,0],[0,0,1,0,0,0],E[0],E[2],K),
 ('complex',Sc,Zc,Qc,Mc,coeffA,coeffB,A,B2,K2)]:
 z=matrix(Z0);q=matrix(Q0);a=gt(q)
 u=coeffs_for_powers(q,c1);v=coeffs_for_powers(q,c2)
 def f(x):
  zz=z.copy()
  for j in range(6):zz=flow(zz,j,x[j])
  return frame(zz)
 Fex=matrix(F_exact);actual=np.linalg.norm(Fex)
 for eps in [.1,.05,.02,.01,.005]:
  vs=[f(x) for x in [0*u,eps*u,eps*(u+v),eps*v]]
  err=max(mx(gt(w[:3]@w[:3].conj().T)-a) for w in vs);assert err<1e-12
  W=wilson(vs);scaled=(W-W.conj().T)/(2*eps**2)
  errF=min(mx(scaled-Fex),mx(scaled+Fex))
  # phase comparison via direct determinant overlaps, and hidden local frame gauge
  detprod=np.prod([np.linalg.det(vs[j].conj().T@vs[(j+1)%4]) for j in range(4)])
  assert abs(detprod/abs(detprod)-np.linalg.det(W))<1e-12
  # Direct overlap (not polar) composition is a contraction through the intermediate projector.
  x,y,zv=vs[:3];P=y@y.conj().T
  diff=(x.conj().T@y)@(y.conj().T@zv)-x.conj().T@zv
  assert mx(diff+x.conj().T@(np.eye(6)-P)@zv)<1e-12
  assert np.linalg.norm(diff,2)<=np.linalg.norm((np.eye(6)-P)@x,2)*np.linalg.norm((np.eye(6)-P)@zv,2)+1e-12
  gs=[np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0] for _ in vs]
  Wg=wilson([a0@g for a0,g in zip(vs,gs)])
  assert mx(Wg-gs[0].conj().T@W@gs[0])<1e-12
  # exact compatible Hermitian gluing using reconstructed Gram R (same at all vertices)
  R0=reconstruct(a);sr=root(R0);L=sr@W@np.linalg.inv(sr)
  assert mx(L@R0@L.conj().T-R0)<1e-12
  # trace of determinant-normalized loop; if nonreal, not SO3 in any basis
  detnorm=W*np.exp(-1j*np.angle(np.linalg.det(W))/3)
  outloops.append(dict(case=case,eps=eps,metric_Spectrum_error=err,frame_curvature_norm=actual,scaled_error=errF,det_phase=float(np.angle(np.linalg.det(W))),normalized_trace_imag=float(np.trace(detnorm).imag),scaled_trace_imag=float(np.trace(detnorm).imag/eps**6),loop_deviation=float(np.linalg.norm(W-I)),wilson_eigs=np.linalg.eigvals(W).tolist() if False else np.angle(np.linalg.eigvals(W)).tolist()))
# Loop along one angle: Berry Bargmann phase on actual Choi record.
phase=[]
a=gt(matrix(Q));z0=torus(a,np.zeros(6))
for j in range(6):
 for n in [64,256,1024]:
  vs=[frame(flow(z0,j,2*np.pi*k/n)) for k in range(n)]
  overlaps=[np.trace(v.conj().T@vs[(k+1)%n])/3 for k,v in enumerate(vs)]
  detover=[np.linalg.det(v.conj().T@vs[(k+1)%n]) for k,v in enumerate(vs)]
  theta=-sum(np.angle(overlaps));dettheta=-sum(np.angle(detover))
  exact=2*np.pi*(a[j]-1)/3
  assert abs(theta-exact)<.02 and abs(dettheta-3*exact)<.05
  phase.append(dict(j=j,n=n,phase=theta,exact=exact,det_phase=dettheta))

# Eight real inverse spectral section choices; for generic ordered 3-rod data,
# diagonal axis sign flips identify only four, yielding two residual sign orbits.
sign_cases=[]
for t in range(20):
 x=rng.normal(size=(3,3));q=x.T@x;q=.1*I+.8*q/np.linalg.norm(q,2);a=gt(q)
 n=a[0];mu=a[1:3];la=a[3:]
 mats=[]
 for s12,s1,s2 in itertools.product([-1,1],repeat=3):
  off=s12*np.sqrt((mu[0]-n)*(n-mu[1]))
  r2=np.array([[n,off],[off,mu.sum()-n]])
  _,u=np.linalg.eigh(r2);u=u[:,::-1];u*=np.sign(u[0])
  xi=np.array([s*np.sqrt(-np.prod(m-la)/(m-mu[1-j])) for j,(m,s) in enumerate(zip(mu,[s1,s2]))])
  v=u@xi;R=np.block([[r2,v[:,None]],[v[None,:],np.array([[la.sum()-mu.sum()]])]])
  assert mx(gt(R)-a)<1e-12
  mats.append(R)
 assert min(mx(a-b) for i,a in enumerate(mats) for b in mats[i+1:])>1e-8
 unexplored=set(range(8));orbits=[]
 for i in range(8):
  if i not in unexplored:continue
  orb=set()
  for sign in itertools.product([-1,1],repeat=3):
   D=np.diag(sign);r=D@mats[i]@D
   k=min(range(8),key=lambda j:mx(mats[j]-r));assert mx(mats[k]-r)<1e-12;orb.add(k)
  unexplored-=orb;orbits.append(sorted(orb))
 assert sorted(map(len,orbits))==[4,4]
 # two representatives differ in squared edge lengths not merely sign gauge; both positive
 sign_cases.append(dict(orbits=orbits,real_representatives=8))

print(json.dumps(dict(sign_gauge=sign_cases,chart=chart,real_exact_curvature=str(K),real_nonzero_entry=str(K[0,1]),complex_exact_trace=str(tr),complex_exact_det=str(det),complex_numeric_det=[float(complex(det).real),float(complex(det).imag)],loops=outloops,phase=phase),indent=2))
