"""Exact interacting quantum memory on native BCC four-cycle."""
import numpy as np,itertools as it,json,sympy as sp
from scipy.linalg import expm,eigh
from scipy.integrate import solve_ivp
from pathlib import Path
# Two distinguishable spin components in one-up one-down sector of Hubbard model.
A=sp.Matrix([[0,1,0,1],[1,0,1,0],[0,1,0,1],[1,0,1,0]])
H0=-sp.kronecker_product(A,sp.eye(4))-sp.kronecker_product(sp.eye(4),A)
I=[i*4+j for i,j in it.product([0,2],repeat=2)];Q=[i for i in range(16) if i not in I]
U=sp.symbols('U');H=H0+U*sp.diag(*[int(i==j) for i,j in it.product(range(4),repeat=2)])
B=H.extract(Q,I);C=H.extract(Q,Q);P=H.extract(I,I)
# Reachability rank = minimal dimension of exact Hermitian auxiliary realization.
rows=[]
for u in [0,1,3,10]:
 cc=C.subs(U,u);bb=B;pp=P.subs(U,u);hh=H.subs(U,u)
 W=bb
 for k in range(1,12):
  W=W.row_join(cc**k*bb)
 rank=W.rank()
 c=np.array(cc,float);b=np.array(bb,float);p=np.array(pp,float);h=np.array(hh,float)
 e,V=eigh(c);poles=[]
 for a in sorted(set(round(x,9) for x in e)):
  m=abs(e-a)<1e-7;R=(V[:,m].T@b);res=R.T@R
  r=np.linalg.matrix_rank(res,tol=1e-8)
  if r:poles.append(dict(energy=a,residue_rank=int(r),residue_trace=float(np.trace(res))))
 assert sum(r['residue_rank'] for r in poles)==rank
 # Exact reduced generator with memory, via minimal auxiliary Krylov space.
 Y=np.array(sp.Matrix.hstack(*W.columnspace()),float);v,_=np.linalg.qr(Y);v=v[:,:rank]
 assert np.linalg.norm((np.eye(12)-v@v.T)@c@v)<1e-9
 aux=np.block([[p,b.T@v],[v.T@b,v.T@c@v]])
 tvals=np.linspace(0,8,161);init=np.eye(4)[:,0]
 errors=[];surv=[]
 for t in tvals:
  y=expm(-1j*t*h)[np.ix_(I,I)]@init
  z=expm(-1j*t*aux)[:4,:4]@init
  errors.append(float(np.linalg.norm(y-z)));surv.append(float(np.vdot(y,y).real))
 assert max(errors)<1e-8
 # Exact projected amplitude composition fails; eliminated sector stores correlations.
 t=0.6;s0=0.9
 E=lambda t:expm(-1j*t*h)[np.ix_(I,I)]
 defect=float(np.linalg.norm(E(t+s0)-E(t)@E(s0)))
 rows.append(dict(U=u,auxiliary_dimension=rank,poles=poles,max_reconstruction_error=max(errors),projected_semigroup_defect=defect,survival_min=min(surv),survival_max_after_t2=max(np.array(surv)[tvals>2]),survival_series=surv[::10]))
# Compare interacting spectrum's exact pole polynomial; cancel dark roots via reachable dimension.
# Exact theorem for all U, not only sampled points.
W=B.row_join(C*B).row_join(C**2*B).row_join(C**3*B)
V=W[:,[0,1,2,4,8]]
assert sp.factor(V.extract([0,2,3,4,5],range(5)).det())==4*U
L=V.gauss_jordan_solve(C*V)[0]
assert V*L==C*V and V*V.gauss_jordan_solve(B)[0]==B
assert W.subs(U,0).rank()==4
free=W.subs(U,0);V0=sp.Matrix.hstack(*free.columnspace())
assert V0*V0.gauss_jordan_solve(C.subs(U,0)*V0)[0]==C.subs(U,0)*V0
out=dict(exact_auxiliary_rank_all_nonzero_U=5,exact_auxiliary_rank_U_zero=4,reachable_minor=str(4*U),active_characteristic_polynomial=str(sp.factor(L.charpoly().as_expr())),boundary_dimension=4,eliminated_dimension=12,rows=rows,internal_characteristic_polynomial=str(sp.factor(C.charpoly().as_expr())),memory_equation='i dPpsi/dt=P H P psi-i integral_0^t B† exp(-i C(t-s)) B Ppsi(s) ds + B† exp(-iCt) Qpsi(0)',scope='Supplied Hubbard Hamiltonian on BCC four-cycle; exact Feshbach amplitude memory, not a reduced-density CPTP map or gravitational constraints. Minimal Hermitian auxiliary dimension proven by controllability rank; no universal interacting field closure.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_interacting_quantum_memory.json').write_text(json.dumps(out,indent=2))
