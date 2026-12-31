import itertools as it, json, math
import numpy as np
import sympy as s
from numpy.linalg import svd,eigvalsh
E=np.array([e for e in it.product(range(2),repeat=3) if any(e)],dtype=int)
A=np.array([[1,0,0],[0,1,0],[0,0,1],[1,-1,0],[1,0,-1],[0,1,-1]],dtype=int)
D=(E@A.T)**2
S=s.Matrix(D); assert S.rank()==6
ker=S.T.nullspace()[0]; assert all(ker)
minors=[int(S[[q for q in range(7) if q!=i],:].det()) for i in range(7)]
assert all(abs(a)==8 for a in minors)
evpolys=[str(s.factor((S[[q for q in range(7) if q!=i],:].T*S[[q for q in range(7) if q!=i],:]).charpoly().as_expr())) for i in range(7)]
assert s.factor((S.T*S).charpoly().as_expr())==(s.Symbol('lambda')-14)*(s.Symbol('lambda')-2)**5
# all two-step translations up to sign
def canonical(u):
 u=tuple(map(int,u));return u if next(t for t in u if t)>0 else tuple(-t for t in u)
dirset=np.vstack([E,-E]); native={tuple(e) for e in E}
extra=sorted({canonical(u+v) for u,v in it.product(dirset,repeat=2) if np.any(u+v)}-native)
assert len(extra)==25
# count upper bound of independent row increments over seven checkerboard wavevectors
rank_native=[]; checker_budget=[]
for b in E:
 keep=(E@b)%2==0; rank_native.append(s.Matrix(D[keep]).rank())
assert rank_native==[3]*7
for d in extra:
 d=np.array(d); even=not(np.any(d%2)); contrib=[]
 for b in E:
  if even:
   assert tuple(d//2) in native
   contrib.append(int((d//2@b)%2==1)) # same row direction as native; effective only if native missing
  else:contrib.append(int(d@b%2==0))
 checker_budget.append(sum(contrib))
assert checker_budget.count(4)==7 and checker_budget.count(3)==18
assert 5*max(checker_budget)<sum(6-r for r in rank_native)
# normalized chord derivative: C_d=|X(x+d)-X(x)|²/(h²) for native, /(4h²) doubled.
# factor alpha=2r(1-cos h)/h² removed, beta=cos²(h/2).
samples=[]
m0=(13-math.sqrt(153))/2
assert m0>0
for N in [4,6,8,12,16]:
 h=2*np.pi/N; beta=np.cos(h/2)**2
 angles=np.array(list(it.product(np.arange(N)*h,repeat=3)))
 z=np.exp(1j*(angles@E.T))
 assert beta>=.5-1e-12
 all_sv=[]
 for omit in range(7):
  ids=[i for i in range(7) if i!=omit]
  J=np.concatenate([(1+z)[:,:,None]*D[None,:,:],beta*(1+z[:,ids]**2)[:,:,None]*D[None,ids,:]],axis=1)
  sig=svd(J,compute_uv=False)
  assert np.min(sig[:,-1])>=math.sqrt(m0)-1e-10
  assert np.max(sig[:,0])<=math.sqrt(112)+1e-10
  # largest coefficient Jacobian & Gram check at singular radius mode
  all_sv.append([float(np.min(sig[:,-1])),float(np.max(sig[:,0]))])
 samples.append(dict(N=N,minmax_singular_values_normalized=all_sv))
# verify direct geometric centered Gram identity from six alternative extra chord translations and native chords
def periodic_shift(X,d):return np.roll(X,tuple(-int(t) for t in d),axis=(0,1,2))
def normsq(X):return np.einsum('...i,...i->...',X,X)
def Xmap(R,angles):
 theta=angles@A.T
 return np.stack([R*np.cos(theta),R*np.sin(theta)],axis=-1).reshape(R.shape[:-1]+(12,))
def chords(R,angles,ets,divs):
 X=Xmap(R,angles)
 return np.stack([normsq(periodic_shift(X,e)-X)/f for e,f in zip(ets,divs)],axis=-1)
def CG_metric(X,h):
 eye=np.eye(3,dtype=int); plus=[periodic_shift(X,e) for e in eye]; minus=[periodic_shift(X,-e) for e in eye]
 dx=np.stack([(p-m)/(2*h) for p,m in zip(plus,minus)],axis=-2)
 actual=dx@np.swapaxes(dx,-1,-2)
 G=np.zeros_like(actual)
 for i in range(3):
  G[...,i,i]=normsq(plus[i]-minus[i])/(4*h*h)
  for j in range(i+1,3):
   G[...,i,j]=G[...,j,i]=(normsq(plus[i]-minus[j])+normsq(minus[i]-plus[j])-normsq(plus[i]-plus[j])-normsq(minus[i]-minus[j]))/(8*h*h)
 return G,actual
rng=np.random.default_rng(148)
real=[]
for N in [4,6,8]:
 h=2*np.pi/N; r=h/(4*np.sin(h/2)); angles=np.stack(np.meshgrid(*([np.arange(N)*h]*3),indexing='ij'),axis=-1)
 delta=1e-4*h*h
 R=r+delta*rng.uniform(-1,1,size=(N,N,N,6))
 U=r+delta*rng.uniform(-1,1,size=R.shape)
 ids=list(range(6)); ds=np.vstack([E,2*E[ids]]); div=np.r_[np.full(7,h*h),np.full(6,4*h*h)]
 F1=chords(R,angles,ds,div);F2=chords(U,angles,ds,div)
 alpha=2*r*(1-np.cos(h))/(h*h); beta=np.cos(h/2)**2
 # exact quadratic midpoint identity, independent derivative formula
 M=(R+U)/2;dr=R-U
 vals=[]
 for d,den in zip(ds,div):
  c=np.cos(h*(A@d));M2=periodic_shift(M,d);dr2=periodic_shift(dr,d)
  vals.append(2*np.sum((M-c*M2)*dr+(M2-c*M)*dr2,axis=-1)/den)
 dF=np.stack(vals,axis=-1)
 resid=float(np.max(abs(F1-F2-dF)));assert resid<1e-12
 ratio=np.linalg.norm(F1-F2)/np.linalg.norm(dr)
 assert ratio>=alpha*np.sqrt(m0)-4*np.sqrt(312)*delta/h**2-1e-12
 G,G0=CG_metric(Xmap(r+0.13*rng.uniform(-1,1,size=R.shape),angles),h)
 gerr=float(np.max(abs(G-G0)));assert gerr<1e-12
 # exact central metric first derivative zero at pi/2 all k (4 divides N)
 if N%4==0:
  rad=np.cos(np.sum(np.indices((N,N,N)),axis=0)*np.pi/2)[...,None]*rng.normal(size=(6,))
  eps=1e-4
  Ga,_=CG_metric(Xmap(r+eps*rad,angles),h);Gb,_=CG_metric(Xmap(r-eps*rad,angles),h)
  cerr=float(np.max(abs(Ga-Gb))/(2*eps));assert cerr<1e-10
 else:cerr=None
 # distinct alternating radial configuration: identical native chords, different extra data
 d=.02*np.sin(h/2); R0=np.sqrt(r*r-d*d/np.tan(h/2)**2)
 alt=np.full_like(R,r);alt[...,0]=R0+d*(-1.)**np.indices((N,N,N))[0]
 hom=np.full_like(R,r)
 fa=chords(alt,angles,ds,div);fb=chords(hom,angles,ds,div)
 ierr=float(np.max(abs(fa[...,:7]-fb[...,:7])));oerr=float(np.max(abs(fa[...,7:]-fb[...,7:])))
 assert ierr<1e-12 and oerr>1e-4
 real.append(dict(N=N,alpha=alpha,midpoint_error=resid,recovery_ratio=ratio,lower_bound=alpha*np.sqrt(m0)-4*np.sqrt(312)*delta/h**2,central_gram_error=gerr,central_checkerboard_derivative_error=cerr,alternating_native_error=ierr,alternating_extra_difference=oerr))
# Different central metric 6 directions fail at b=e1
eye=np.eye(3,dtype=int); central=np.vstack([2*eye,*[eye[i]-eye[j] for i,j in it.combinations(range(3),2)]])
b=eye[0]; budget=sum((d//2@b)%2==1 if not np.any(d%2) else d@b%2==0 for d in central)
assert budget==2
# Neumann local approximate inverse: analytic uniform condition bound, compare spectral amplification
rho=1-m0/112;steps=[4,16,64,256,1024]
locality=[dict(power=p,analytic_residual=rho**p,stencil_radius=2*p) for p in steps]
# Exact mixed cotangent constraints, small symbolic chord model.
R=s.Matrix(s.symbols('r0:2')); p=s.Matrix(s.symbols('p0:2')); q=s.Matrix(s.symbols('q0:3')); Pi=s.Matrix(s.symbols('pi0:3')); cc=s.Symbol('c')
F=s.Matrix([R[0]**2+R[1]**2-2*cc*R[0]*R[1],R[0]**2,R[1]**2]); J=F.jacobian(R)
C=q-F; P=p+J.T*Pi
coords=list(R)+list(q); momenta=list(p)+list(Pi)
def PB(f,g):
 return s.expand(sum(s.diff(f,x)*s.diff(g,y)-s.diff(f,y)*s.diff(g,x) for x,y in zip(coords,momenta)))
pbtests=0
for i,j in it.product(range(3),repeat=2):
 assert PB(C[i],C[j])==0;pbtests+=1
for i,j in it.product(range(3),range(2)):
 assert PB(C[i],P[j])==0;pbtests+=1
for i,j in it.product(range(2),repeat=2):
 assert PB(P[i],P[j])==0 and PB(R[i],P[j])==int(i==j);pbtests+=2
print(json.dumps(dict(native_rank=S.rank(),native_row_minors=minors,dependency=[int(x) for x in ker],checkerboard_native_ranks=rank_native,twohop_candidate_types=len(extra),checkerboard_budget_histogram={str(i):checker_budget.count(i) for i in [3,4]},necessary_extra_types=6,sufficient_doubled_types=6,six_row_gram_characteristics=evpolys,uniform_normalized_singular_bounds=[math.sqrt(m0),math.sqrt(112)],spectral_checks=samples,nonlinear_checks=real,alternative_central_metric_checkerboard_budget=int(budget),local_inverse_neumann=locality,mixed_canonical_bracket_identities=pbtests),indent=2))
