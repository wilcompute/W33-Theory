"""Native CP6 volume response kinetic, ultralocal HDA uniqueness, compact-phase obstruction."""
import itertools as it,json,math
import numpy as np,sympy as s
rng=np.random.default_rng(13159)
# Exact volume Hessian using symbolic expansion determinant at random integer SPD metrics.
def metric_tensor(v):
 return s.Matrix([[v[0],v[3],v[4]],[v[3],v[1],v[5]],[v[4],v[5],v[2]]])
def pi_tensor(p):return metric_tensor([p[0],p[1],p[2],p[3]/2,p[4]/2,p[5]/2])
def tr(M):return s.trace(M)
h=s.Symbol('h',real=True)
volchecks=0
for _ in range(20):
 U=s.Matrix(rng.integers(-3,4,(3,3)).tolist());g=U.T*U+s.eye(3);V=s.sqrt(g.det())
 W=s.Matrix(rng.integers(-3,4,(3,3)).tolist());p=W+W.T
 X=g*p*g/V
 det_poly=s.expand((g+h*X).det())
 D2=s.diff(s.sqrt(det_poly),h,2).subs(h,0)
 K=(tr(g*p*g*p)-tr(g*p)**2/2)/V
 assert s.simplify(-2*D2-K)==0;volchecks+=1
# Gaussian record Fisher metric on covariance g: kinetic inverse direction from Fisher lowering, using factor two.
fisher_checks=0
for _ in range(10):
 U=s.Matrix(rng.integers(-2,3,(3,3)).tolist());g=U.T*U+s.eye(3);V=s.sqrt(g.det())
 W=s.Matrix(rng.integers(-2,3,(3,3)).tolist());p=W+W.T
 D=s.Matrix(rng.integers(-2,3,(3,3)).tolist());D=D+D.T
 X=g*p*g/V
 assert s.simplify(V*tr(g.inv()*X*g.inv()*D)-tr(p*D))==0
 fisher_checks+=1
# At g=I, trace/shear kinetic coefficient ratio -1/2.
g=s.eye(3);p=s.symbols('p0:6');P=pi_tensor(p)
K=tr(P*P)-tr(P)**2/2
Kh=s.hessian(K,p)
assert sum(x for x in Kh.eigenvals().values())==6
eig=Kh.eigenvals()
assert sum(int(v) for k,v in eig.items() if k>0)==5 and sum(int(v) for k,v in eig.items() if k<0)==1
# General ultralocal HDA: at fixed metric, derivative map U forces Hessian of kinetic.
G=s.Matrix([[4,-1,-1],[-1,4,-1],[-1,-1,4]])/8;V=s.sqrt(G.det());Gi=G.inv()
unknown=s.symbols('k0:21');H=s.zeros(6);itc=iter(unknown)
for i,j in it.combinations_with_replacement(range(6),2):
 u=next(itc);H[i,j]=H[j,i]=u
x=s.Matrix(p);Kpoly=(x.T*H*x)[0]/2
T=metric_tensor([s.diff(Kpoly,pv) for pv in p]);Umap=V*(Gi*T*Gi-Gi*tr(Gi*T))
eqs=[s.expand(Umap[i,j]-2*P[i,j]) for i,j in it.combinations_with_replacement(range(3),2)]
eqs=[c for e in eqs for c in s.Poly(e,*p).coeffs()]
sol=s.solve(eqs,unknown,dict=True);assert len(sol)==1 and len(sol[0])==21
target=(tr(G*P*G*P)-tr(G*P)**2/2)/V
assert s.simplify(Kpoly.subs(sol[0])-target)==0
# Exact compact-phase correction: replace canonical phase theta by sin(theta).
A=s.Matrix([[1,0,0],[0,1,0],[0,0,1],[1,-1,0],[1,0,-1],[0,1,-1]])
B=s.Matrix.hstack(*[s.Matrix([aa[0,0],aa[1,1],aa[2,2],aa[0,1],aa[0,2],aa[1,2]]) for aa in [A[i,:].T*A[i,:] for i in range(6)]])
theta=s.Matrix(s.symbols('t0:6',real=True));pg=B.T.inv()*theta;Ptheta=pi_tensor(pg)
Ktheta=(tr(G*Ptheta*G*Ptheta)-tr(G*Ptheta)**2/2)/V
Ksin=Ktheta.subs(dict(zip(theta,[s.sin(t) for t in theta])),simultaneous=True)
# dK/dp = B*dK/dtheta; U is target normal bracket coefficient.
def U_of(Kf):
 T=metric_tensor(B*s.Matrix([s.diff(Kf,t) for t in theta]))
 return V*(Gi*T*Gi-Gi*tr(Gi*T))
assert all(s.simplify(v)==0 for v in U_of(Ktheta)-2*Ptheta)
Ucompact=U_of(Ksin)
# choose theta0 spatially varying in x1, channels canonical at others zero.
t=theta[0];sub={tj:0 for tj in theta[1:]}
residual=s.simplify((Ucompact-2*Ptheta).subs(sub))
anom=s.Matrix([s.diff(residual[0,j],t) for j in range(3)]).applyfunc(s.trigsimp)
assert anom!=s.zeros(3,1)
compact=[]
for frac in [s.Rational(1,24),s.Rational(1,12),s.Rational(1,6),s.Rational(1,4)]:
 val=anom.subs(t,s.pi*frac)
 compact.append(dict(phase=float(s.pi*frac),gradient_bracket_residual=[float(s.N(v)) for v in val]))
# Check compact anomaly vanishes quadratically at theta=0 but not at finite phase.
assert anom.subs(t,0)==s.zeros(3,1)
# volume canonical decomposition in arbitrary diagonal metric (sufficient symbolic algebra for exponent controls).
v=s.Symbol('V',positive=True);u1,u2=s.symbols('u1 u2',positive=True);d1,d2,d3=s.symbols('d1 d2 d3',real=True)
gdiag=s.diag(v**s.Rational(2,3)*u1,v**s.Rational(2,3)*u2,v**s.Rational(2,3)/(u1*u2));pd=s.diag(d1,d2,d3)
tau=tr(gdiag*pd);pV=2*tau/(3*v);ptf=pd-gdiag.inv()*tau/3
assert s.simplify(tr(pd*gdiag.diff(v))-pV)==0
assert s.simplify((tr(gdiag*pd*gdiag*pd)-tau**2/2)/v-(tr(gdiag*ptf*gdiag*ptf)/v-s.Rational(3,8)*v*pV**2))==0
# Derive and check exact Bianchi I vacuum plus homogeneous free scalar hyperbolic volume branch.
# q_i=ln a_i, p_i=2g_ii*pi^{ii}; H=a/(4V)[sum p_i^2−(sum p_i)^2/2]+P_phi^2/(2V).
# N=1, constrained p_i constant, Vdot=−a*sum(p)/4. Exponents k_i=1−2p_i/sum(p).
Kasner=[]
for j in range(10):
 t=s.Rational(j+1,j+2)
 ks=[-t/(1+t+t*t),(1+t)/(1+t+t*t),t*(1+t)/(1+t+t*t)]
 ps=[(1-k)/2 for k in ks];assert sum(ps)==1
 assert s.simplify(sum(p*p for p in ps)-s.Rational(1,2))==0
 assert sum(ks)==sum(k*k for k in ks)==1
 # canonical trajectories q_i=q0+ki log(V), compare equations
 V0=s.Rational(3,2);tt=s.Rational(1,2);Vt=V0+tt/4 # choose expanding sign ps->-ps
 negps=[-p for p in ps];qdot=[(p-sum(negps)/2)/(2*Vt) for p in negps]
 assert all(s.simplify(qdot[i]-ks[i]/(4*Vt))==0 for i in range(3))
 Kasner.append([str(k) for k in ks])
# isotropic free scalar p_i=-1/3 gives shape Kasner k_i=1/3, P_phi^2=1/12 to satisfy H
ps=[-s.Rational(1,3)]*3;phi2=s.Rational(1,12)
assert (sum(p*p for p in ps)-sum(ps)**2/2)/4+phi2/2==0
assert 3*s.Rational(1,3)**2+8*phi2==1
print(json.dumps(dict(volume_hessian_exact_checks=volchecks,fisher_inverse_checks=fisher_checks,de_witt_metric_hessian_eigenvalues={str(k):int(v) for k,v in eig.items()},ultralocal_HDA_solved_coefficients=len(sol[0]),compact_phase_anomaly_symbol=[str(s.simplify(v)) for v in anom],compact_phase_anomaly_controls=compact,canonical_volume_split=True,kasner_controls=Kasner,homogeneous_scalar_constraint_check=True),indent=2))
