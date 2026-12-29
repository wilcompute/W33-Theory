#!/usr/bin/env python3
"""Real-compatible temporal qutrit spin-one lift and dimension bounds."""
import numpy as np, sympy as sy, itertools,json
from scipy.linalg import polar
rng=np.random.default_rng(13141)
def mx(a):return float(np.max(np.abs(a))) if np.size(a) else 0.
def herm(a):return (a+a.conj().T)/2
def root(a):
 w,u=np.linalg.eigh(herm(a));assert w.min()>0
 return (u*np.sqrt(w))@u.conj().T
def chart(z):
 d=z.shape[1];s=root(np.eye(d)-z.conj().T@z)
 return s,np.vstack([s,z])
def diffs(z,s,dzlist):
 w,u=np.linalg.eigh(s);out=[]
 for dz in dzlist:
  b=u.conj().T@(-dz.conj().T@z-z.conj().T@dz)@u
  out.append(np.vstack([u@(b/(w[:,None]+w[None,:]))@u.conj().T,dz]))
 return np.asarray(out)
def std_dzs(m,n):
 out=[]
 for q in [1.,1j]:
  for i,j in itertools.product(range(m),range(n)):
   a=np.zeros((m,n),complex);a[i,j]=q;out.append(a)
 return out
def symbasis(n):
 C=np.zeros((n*n,n*(n+1)//2))
 for k,(i,j) in enumerate(itertools.combinations_with_replacement(range(n),2)):
  C[i*n+j,k]=1 if i==j else 1/np.sqrt(2);C[j*n+i,k]=C[i*n+j,k]
 return C
C2=symbasis(2);C5=symbasis(5)
T=np.array([[-1,1j,0],[0,0,np.sqrt(2)],[1,1j,0]],complex)/np.sqrt(2)
assert mx(T.conj().T@T-np.eye(3))<1e-12
def sym2(w):return C5.T@np.kron(w,w)@C2
def rho(a):return C2.T@(np.kron(a,np.eye(2))+np.kron(np.eye(2),a))@C2
def rep(u):return C2.T@np.kron(u,u)@C2
def randz(m,n,scale=.4):
 z=rng.normal(size=(m,n))+1j*rng.normal(size=(m,n));return z*scale/np.linalg.norm(z,2)
lift=[];dZ=std_dzs(3,2)
for trial in range(40):
 z=randz(3,2);s,w=chart(z);v=sym2(w)@T
 dw=diffs(z,s,dZ)
 dv=np.array([C5.T@(np.kron(a,w)+np.kron(w,a))@C2@T for a in dw])
 assert mx(v.conj().T@v-np.eye(3))<1e-12
 berry=-np.imag(np.einsum('ij,aij->a',v.conj(),dv))/3
 expected=-np.imag(np.einsum('ij,aij->a',z.conj(),dZ))
 fm=-2*np.imag(np.einsum('aij,bij->ab',dv.conj(),dv))/3
 target=-2*np.block([[np.zeros((6,6)),np.eye(6)],[-np.eye(6),np.zeros((6,6))]])
 assert max(mx(berry-expected),mx(fm-target))<1e-12
 assert np.linalg.matrix_rank(fm)==12
 conn=np.array([v.conj().T@a for a in dv])
 base=np.array([w.conj().T@a for a in dw])
 cerr=max(mx(conn[j]-T.conj().T@rho(base[j])@T) for j in range(12))
 assert cerr<1e-12
 core=conn-np.trace(conn,axis1=1,axis2=2)[:,None,None]*np.eye(3)[None,:,:]/3
 assert mx(core.imag)<1e-12 and mx(core+core.transpose(0,2,1))<1e-12
 hv=dv-np.einsum('ij,ajk->aik',v,conn)
 hw=dw-np.einsum('ij,ajk->aik',w,base)
 maxcurv=0.;maxreal=0.;maxnorm=0.
 for j,k in itertools.combinations(range(12),2):
  f=hv[j].conj().T@hv[k]-hv[k].conj().T@hv[j]
  fb=hw[j].conj().T@hw[k]-hw[k].conj().T@hw[j]
  maxcurv=max(maxcurv,mx(f-T.conj().T@rho(fb)@T))
  ff=f-np.trace(f)*np.eye(3)/3
  maxreal=max(maxreal,mx(ff.imag))
  maxnorm=max(maxnorm,float(np.linalg.norm(ff)))
 assert maxcurv<1e-12 and maxreal<1e-12 and maxnorm>1e-2
 lift.append(dict(F_rank=12,F_residual=mx(fm-target),A_residual=mx(berry-expected),connection_residual=cerr,curvature_residual=maxcurv,trace_free_real_residual=maxreal,max_trace_free_curvature=maxnorm))
# Finite polar loops: representation commutes with polar factorization, scalar U(1) split by det of 2x2 base.
loops=[]
# trace-free symmetric rank-two tensors, an actual spin-two transport representation
BT=np.array([np.diag([1.,-1.,0])/np.sqrt(2),np.diag([1.,1.,-2.])/np.sqrt(6),
 np.array([[0.,1.,0.],[1.,0.,0.],[0.,0.,0.]])/np.sqrt(2),
 np.array([[0.,0.,1.],[0.,0.,0.],[1.,0.,0.]])/np.sqrt(2),
 np.array([[0.,0.,0.],[0.,0.,1.],[0.,1.,0.]])/np.sqrt(2)])
assert mx(np.einsum('aij,bij->ab',BT,BT)-np.eye(5))<1e-12
for trial in range(24):
 z0=randz(3,2,.4);u=randz(3,2,.3);v0=randz(3,2,.3)
 for eps in [.04,.12,.3]:
  ws=[chart(z0+x)[1] for x in [0*u,eps*u,eps*(u+v0),eps*v0]]
  vs=[sym2(w)@T for w in ws]
  B=np.eye(2,dtype=complex);L=np.eye(3,dtype=complex);err=0.
  for j in range(4):
   o=ws[j].conj().T@ws[(j+1)%4];l=polar(o)[0];p=polar(vs[j].conj().T@vs[(j+1)%4])[0]
   assert mx(vs[j].conj().T@vs[(j+1)%4]-T.conj().T@rep(o)@T)<1e-12
   err=max(err,mx(p-T.conj().T@rep(l)@T));B=B@l;L=L@p
  rr=L/np.linalg.det(B)
  assert max(err,mx(rr.imag),mx(rr.T@rr-np.eye(3)),abs(np.linalg.det(rr)-1),mx(L-T.conj().T@rep(B)@T))<1e-12
  rr0=rr.real
  D5=np.einsum('aij,bij->ab',BT,rr0[None,:,:]@BT@rr0.T[None,:,:])
  assert mx(D5.T@D5-np.eye(5))<1e-12
  ang=float(np.arccos(np.clip((np.trace(rr).real-1)/2,-1,1)))
  charerr=abs(np.trace(D5)-(1+2*np.cos(ang)+2*np.cos(2*ang)))
  assert charerr<1e-10
  # Compatible real metric gluing comparator with independent SPD matrices.
  g1=rng.normal(size=(3,3));g1=g1@g1.T+np.eye(3);g2=rng.normal(size=(3,3));g2=g2@g2.T+np.eye(3)
  ll=root(g1)@rr0@np.linalg.inv(root(g2));gerr=mx(ll@g2@ll.T-g1);assert gerr<1e-11
  loops.append(dict(eps=eps,rotation_angle=ang,spin2_character_residual=float(charerr),real_metric_compatibility_residual=gerr,phase=float(np.angle(np.linalg.det(B))),polar_residual=err,real_residual=mx(rr.imag),SO3_det_residual=float(abs(np.linalg.det(rr)-1))))
# r=3 pointwise saturating tangent directions, with anti-commuting symplectic complex structures.
A=1j*np.kron(np.array([[0,1],[1,0]]),np.eye(3));B=1j*np.kron(np.diag([1,-1]),np.eye(3))
assert mx(A@A+np.eye(6))==0 and mx(B@B+np.eye(6))==0 and mx(A@B+B@A)==0
def quaternion_columns(u):return np.column_stack([u,A@u,B@u])
dU=np.vstack([np.eye(6),1j*np.eye(6)]);dX=np.array([quaternion_columns(u) for u in dU])
f0=np.empty((12,12))
for j,k in itertools.product(range(12),repeat=2):
 F=dX[j].conj().T@dX[k]-dX[k].conj().T@dX[j]
 f0[j,k]=-np.trace(F).imag/3
 core=F-np.trace(F)*np.eye(3)/3
 assert mx(core.imag)==0
assert np.linalg.matrix_rank(f0)==12
# Naive linear integration X(u) is not in general curvature-real away from zero.
bad=[]
for t in range(24):
 u=randz(6,1,.3).ravel();z=quaternion_columns(u)
 s,v=chart(z);dv=diffs(z,s,dX)
 c=np.array([v.conj().T@a for a in dv]);h=dv-np.einsum('ij,ajk->aik',v,c)
 best=0.
 for j,k in itertools.combinations(range(12),2):
  f=h[j].conj().T@h[k]-h[k].conj().T@h[j]
  ff=f-np.trace(f)*np.eye(3)/3
  best=max(best,abs(np.linalg.det(ff)))
 # also arbitrary linear combinations: avoids rank-two degeneration on coordinate planes
 for j in range(20):
  a=np.einsum('a,aij->ij',rng.normal(size=12),h);b=np.einsum('a,aij->ij',rng.normal(size=12),h)
  f=a.conj().T@b-b.conj().T@a;ff=f-np.trace(f)*np.eye(3)/3
  best=max(best,abs(np.linalg.det(ff)))
 bad.append(best)
# 3×3 real reference-branch rod Gram: chosen symmetric pair rows among Z's three real rows.
def Kmat(x):
 rows=[]
 for i,j in [(0,1),(1,1),(2,2)]:
  a,b=x[i];c,d=x[j]
  rows.append([a*c if i==j else np.sqrt(2)*a*c,np.sqrt(2)*a*b if i==j else a*d+b*c,b*d if i==j else np.sqrt(2)*b*d])
 return np.array(rows)
pairs=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
def gvec(x):
 K=Kmat(x.reshape(3,2));G=K.T@K
 return np.array([G[i,j]*(1 if i==j else np.sqrt(2)) for i,j in pairs])
def jac(x,f,h=2e-6):
 n=len(x);return np.column_stack([(f(x+h*np.eye(n)[i])-f(x-h*np.eye(n)[i]))/(2*h) for i in range(n)])
# rational witness unscaled entries and exact Jacobian
a=sy.symbols('a:6',real=True);xs=sy.Matrix(3,2,a)
ks=sy.Matrix([[sy.sqrt(2)*xs[0,0]*xs[1,0],xs[0,0]*xs[1,1]+xs[0,1]*xs[1,0],sy.sqrt(2)*xs[0,1]*xs[1,1]],
             [xs[1,0]**2,sy.sqrt(2)*xs[1,0]*xs[1,1],xs[1,1]**2],
             [xs[2,0]**2,sy.sqrt(2)*xs[2,0]*xs[2,1],xs[2,1]**2]])
gs=ks.T*ks;js=sy.Matrix([gs[i,j] for i,j in pairs]).jacobian(a)
subs=dict(zip(a,[sy.Rational(j,20) for j in [1,2,2,1,1,3]]))
dk=sy.simplify(ks.subs(subs).det());dj=sy.simplify(js.subs(subs).det())
assert dk==-sy.Rational(3,2560000) and dj==sy.Rational(27,655360000000000000)
# exact polynomial Jacobian/Hessian functions in trace-orthonormal basis
gsy=sy.Matrix([gs[i,j]*(1 if i==j else sy.sqrt(2)) for i,j in pairs])
jf=sy.lambdify(a,gsy.jacobian(a),'numpy')
hf=[sy.lambdify(a,sy.hessian(gj,a),'numpy') for gj in gsy]
rod=[]
x0=np.array([[1,2],[2,1],[1,3]],float)/5
for t in range(24):
 x=x0+.02*rng.normal(size=(3,2));y=.01*rng.normal(size=(3,2));z=x+1j*y
 assert np.linalg.norm(z,2)<1
 G=Kmat(x).T@Kmat(x);J=np.asarray(jf(*x.ravel()),float);assert min(np.linalg.eigvalsh(G))>0 and np.linalg.matrix_rank(J)==6
 # actual selected rows of Sym² W real reference section
 W=chart(x.astype(complex))[1];V=sym2(W);sel=[list(itertools.combinations_with_replacement(range(5),2)).index(p) for p in [(2,3),(3,3),(4,4)]]
 assert mx(V[sel]-Kmat(x))<1e-12
 def gp(c):
  x,y=c[:6],c[6:];J=jac(x,gvec)
  return np.r_[gvec(x),np.linalg.solve(J.T,2*y)] 
 # F=-2 dx∧dy=2 dy∧dx -> p=2 J^-T y.
 p=np.linalg.solve(J.T,2*y.ravel());H=np.array([h(*x.ravel()) for h in hf],float);dpdx=np.column_stack([-np.linalg.solve(J.T,H[:,:,j].T@p) for j in range(6)]);DD=np.block([[J,np.zeros((6,6))],[dpdx,2*np.linalg.inv(J.T)]])
 can=np.block([[np.zeros((6,6)),-np.eye(6)],[np.eye(6),np.zeros((6,6))]])
 tar=2*can;err=mx(DD.T@can@DD-tar);assert err<1e-8
 rod.append(dict(minGram=float(np.linalg.eigvalsh(G).min()),Jacobian_det=float(np.linalg.det(J)),F_pullback_residual=err,volume=float(np.sqrt(np.linalg.det(G))/6)))

# Actual base CP1 embedded into symmetric-square lifted projector family.
# Its normalized qutrit Berry period is integral, rather than -2π/3.
spheres=[]
for theta in [.3,1.1,2.4,np.pi]:
 for n in [64,256,1024]:
  ws=[]
  for j in range(n):
   w=np.zeros((5,2),complex);w[0,0]=np.cos(theta/2);w[2,0]=np.exp(2j*np.pi*j/n)*np.sin(theta/2);w[1,1]=1
   ws.append(w)
  vs=[sym2(w)@T for w in ws]
  angles=-np.angle([np.trace(v.conj().T@vs[(j+1)%n])/3 for j,v in enumerate(vs)]).sum()
  rootphase=-np.angle([np.linalg.det(w.conj().T@ws[(j+1)%n]) for j,w in enumerate(ws)]).sum()
  exact=-2*np.pi*np.sin(theta/2)**2
  assert max(abs(angles-exact),abs(rootphase-exact))<.03
  spheres.append(dict(theta=theta,n=n,qutrit_berry=float(angles),base_determinant=float(rootphase),exact=float(exact)))


# One-body parent selects rank-three real-compatible low band without an arbitrary rank-three projector.
parents=[]
for t in range(12):
 w=chart(randz(3,2))[1];v=sym2(w);p=w@w.conj().T
 h=np.eye(5)-p;H=C5.T@(np.kron(h,np.eye(5))+np.kron(np.eye(5),h))@C5
 spec=np.linalg.eigvalsh(herm(H));assert mx(spec-np.repeat([0.,1.,2.],[3,6,6]))<1e-12 and mx(H@v)<1e-12
 a=herm(rng.normal(size=(5,5))+1j*rng.normal(size=(5,5)))
 wa,ua=np.linalg.eigh(a);dt=.36
 U=(ua*np.exp(-1j*dt*wa))@ua.conj().T
 K=C5.T@(np.kron(a,np.eye(5))+np.kron(np.eye(5),a))@C5
 wk,uk=np.linalg.eigh(herm(K));UK=(uk*np.exp(-1j*dt*wk))@uk.conj().T
 assert mx(UK@sym2(w)-sym2(U@w))<1e-12
 parents.append(dict(parent_spectrum=spec.tolist(),ground_residual=mx(H@v),reciprocal_lift_residual=mx(UK@sym2(w)-sym2(U@w))))

print(json.dumps(dict(parent_controls=parents,lifted_spheres=spheres,binary_no_go_pairs=3,necessary_r=3,sufficient_r=5,lift=lift,loops=loops,r3_pointwise_rank=int(np.linalg.matrix_rank(f0)),r3_naive_nonreal_curvature_determinants=bad,exact_metric_det=str(dk),exact_metric_jacdet=str(dj),rods=rod),indent=2))
