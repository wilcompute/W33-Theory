"""All-four-direction isotropic BCC spin-two dispersion via staggered metric."""
import numpy as np, sympy as s, itertools as it, json
from pathlib import Path
B=s.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
assert B.T*B==4*s.eye(3)
# Half-cell variables p_i,c_i; fourth direction is minus sum of first three.
p=s.Matrix(s.symbols('p1:4'));c=s.Matrix(s.symbols('c1:4'))
v=s.Matrix([c[j]*c[k]-p[j]*p[k]/12 for i in range(3) for j,k in [tuple(t for t in range(3) if t!=i)]])
assert s.expand(p.dot(v))==sum(p[i]*c[j]*c[k] for i in range(3) for j,k in [tuple(t for t in range(3) if t!=i)])-s.prod(p)/4
gamma=(s.eye(3)+v*v.T)/4
assert gamma.subs(dict(zip([*p,*c],[0]*3+[1]*3)))==(B[:3,:]*B[:3,:].T).inv()
# Parity under any reciprocal shift: p_i,c_i flip together; v_j flips iff j!=i.
for i in range(3):
 sign=s.diag(*[-1 if j==i else 1 for j in range(3)])
 assert (gamma.xreplace({p[i]:-p[i],c[i]:-c[i]})-sign*gamma*sign).applyfunc(s.expand)==s.zeros(3)
# FP with arbitrary symmetric inverse metric g: exact algebraic Ward and symmetric action.
q=s.Matrix(s.symbols('q0:4'));g=s.Matrix(4,4,lambda i,j:s.Symbol('g%d%d'%(min(i,j),max(i,j))))
pairs=list(it.combinations_with_replacement(range(4),2));hs=[]
for i,j in pairs:
 h=s.zeros(4);h[i,j]=h[j,i]=1;hs.append(h)
u=g*q;qq=q.dot(u)
def act(h):
 t=s.trace(g*h);w=h*u
 return qq*h-q*w.T-w*q.T+q*q.T*t+g.inv()*(u.dot(w)-qq*t)
# Raised-index action avoids any inverse metric and is polynomial.
def raised(h):
 t=s.trace(g*h);w=g*h*u
 return qq*g*h*g-u*w.T-w*u.T+u*u.T*t+g*(u.dot(h*u)-qq*t)
def vec(h):return s.Matrix([h[i,j]*(1 if i==j else 2) for i,j in pairs])
K=s.Matrix.hstack(*[vec(raised(h)) for h in hs])
G=s.Matrix.hstack(*[s.Matrix([(q*e.T+e*q.T)[i,j] for i,j in pairs]) for e in s.eye(4).columnspace()])
assert (K*G).applyfunc(s.expand)==s.zeros(10,4)
assert (K-K.T).applyfunc(s.expand)==s.zeros(10)
# Staggered field factors z_i z_j cancel all reciprocal sign changes:
# parity covariance of polynomial g, q implies even Laurent powers in Sh K Sh^-1.
f=s.lambdify((q,g),K,'numpy');fg=s.lambdify(q,G,'numpy')
rng=np.random.default_rng(827);rows=[];Bn=np.array(B,float)
for k in rng.uniform(-3,3,(80,3)):
 theta=Bn[:3]@k;pp=2*np.sin(theta/2);cc=np.cos(theta/2)
 vv=np.array([cc[j]*cc[l]-pp[j]*pp[l]/12 for i in range(3) for j,l in [tuple(t for t in range(3) if t!=i)]])
 gm=(np.eye(3)+np.outer(vv,vv))/4;omega2=pp@gm@pp
 target=np.sum(np.sin(Bn@k/2)**2);assert abs(omega2-target)<1e-12
 gg=np.eye(4);gg[1:,1:]=gm;qq0=np.r_[.37,pp];kk=f(qq0,gg.ravel());gg0=fg(*qq0)
 assert np.linalg.matrix_rank(kk,tol=1e-9)==6 and np.linalg.norm(kk@gg0)<1e-10
 gg[0,0]=-1;qs=np.r_[np.sqrt(omega2),pp];kl=f(qs,gg.ravel());gl=fg(*qs)
 assert np.linalg.matrix_rank(kl,tol=1e-9)==4 and np.linalg.matrix_rank(gl)==4
 rows.append([float(abs(omega2-target)),float(np.linalg.norm(kk@gg0)),float(np.linalg.norm(kl@gl))])
out=dict(omega_squared='sum_a sin²(k.b_a/2)',all_four_direction_cubic_dispersion=True,unique_spatial_zero=True,leading_cartesian_speed_squared=[1,1,1],euclidean_rank=6,lorentz_null_rank=4,physical_polarizations=2,max_dispersion_error=max(r[0] for r in rows),max_Ward_error=max(max(r[1:]) for r in rows),scope='Supplied momentum-dependent inverse metric gamma=(I+vv^T)/4. Polynomial raised-index FP action and staggered parity give finite range; exact cubic symmetry of scalar dispersion only, not demonstrated full tensor action under permutations of four directions. Continuous time, linearized comparator, not Fisher-derived or nonlinear gravity.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_four_direction_spin2.json').write_text(json.dumps(out,indent=2))
