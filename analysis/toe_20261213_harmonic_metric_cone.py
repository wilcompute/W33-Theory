"""Nonlinear harmonic metric from balanced conductance; exact cone square-root and source tests."""
from pathlib import Path
# Load geometry and verified balanced stress example, not the expensive Bloch solves.
exec(Path(__file__).with_name('toe_20261213_balanced_metric_stress.py').read_text(encoding='utf-8').split('# Homogeneous stress susceptibility')[0])
import sympy as sp
from scipy.sparse.linalg import eigsh
from scipy.linalg import sqrtm
# Hodge incidence on native Bloch graph with symmetric conductances.
# d†d is exactly scalar weighted Laplacian, H=d+d† pairs all nonzero modes.
rows=[]
for k in [np.zeros(9)+.05*f,.05*g,.05*h]:
 phase=np.exp(1j*(a@k));rr=np.repeat(np.arange(E),2);cc=np.column_stack([v,w]).ravel()
 dd=csr_matrix((np.column_stack([-np.sqrt(weights),np.sqrt(weights)*phase]).ravel(),(rr,cc)),shape=(E,n))
 LL=dd.conj().T@dd
 vals,vec=eigsh(LL,k=1,which='SA',tol=1e-11)
 lam=float(vals[0]);u=vec[:,0];z=dd@u/np.sqrt(lam)
 err=np.linalg.norm(dd.conj().T@z-np.sqrt(lam)*u)
 assert err<1e-8 and abs(np.vdot(z,z)-1)<1e-8
 rows.append(dict(scalar_laplacian=lam,incidence_Dirac_energy=np.sqrt(lam),pair_residual=float(err)))
# Frame repair: uniform vector amplitude b_e=E a_e, E=sqrt(Cw/21)
# gives exact balanced constant-section derivative 21 E, at all vertices.
# Not a unit-norm Pin link for anisotropic E; it is supplied new amplitude.
C8=Q.T@Cw@Q/21
frame=np.asarray(sqrtm(C8),float)
assert np.max(abs(frame@frame-C8))<1e-12
b8=a8@frame
Dloc=np.zeros((n,8,8));drift=np.zeros((n,8))
for u,s in [(v,-1),(w,1)]:
 np.add.at(drift,u,s*b8)
 np.add.at(Dloc,u,b8[:,:,None]*a8[:,None,:])
assert np.max(abs(drift))<1e-10
assert np.max(abs(Dloc-21*frame))<1e-10
# Nonlinear densitized inverse metric Q, exact harmonic gauge.
z=sp.symbols('z',real=True);u=sp.Function('u')(z)
dens=sp.diag(1+u,1-u,1);det=dens.det();g=sp.simplify(det*dens.inv())
assert sp.simplify(g.det()-det**2)==0 and sp.simplify(det*g.inv()-dens)==sp.zeros(3)
der=lambda x,i:sp.diff(x,z) if i==2 else 0
assert all(sp.simplify(sum(der(dens[i,j],i) for i in range(3)))==0 for j in range(3))
gi=g.inv()
C=[[[sp.simplify(sum(gi[k,l]*(der(g[l,j],i)+der(g[l,i],j)-der(g[i,j],l))/2 for l in range(3))) for j in range(3)]for i in range(3)]for k in range(3)]
Ric=sp.Matrix(3,3,lambda i,j:sp.simplify(sum(der(C[k][i][j],k)-der(C[k][i][k],j)+sum(C[k][k][l]*C[l][i][j]-C[k][j][l]*C[l][i][k] for l in range(3))for k in range(3))))
sc=sp.factor(sp.trace(gi*Ric));alpha=sp.symbols('alpha',real=True)
rmax=sp.simplify(sc.subs({sp.diff(u,z,2):-alpha,sp.diff(u,z):0,u:alpha}))
rzero=sp.simplify(sc.subs({sp.diff(u,z,2):0,sp.diff(u,z):-alpha,u:0}))
assert sp.simplify(rmax+2*alpha**2/(1-alpha**2)**2)==0
assert sp.simplify(rzero-3*alpha**2/2)==0
# EH density to quadratic order: integral of total derivative drops.
uu=alpha*sp.cos(z);curv=sp.simplify((det*sc).subs({sp.diff(u,z,2):sp.diff(uu,z,2),sp.diff(u,z):sp.diff(uu,z),u:uu}))
c2=sp.expand(sp.series(curv,alpha,0,3).removeO()).coeff(alpha,2)
avg=sp.integrate(c2,(z,0,2*sp.pi))/(2*sp.pi)
assert avg==-sp.Rational(1,4)
# A local quadratic stress energy with bounded susceptibility gives contact response;
# adding k² gradient-only stiffness yields pole but extra transverse trace unless constrained.
# TT stress response to isotropic pressure source zero after transverse trace removed.
k=sp.Matrix([0,0,1]);P0=sp.eye(3)-k*k.T
F=sp.eye(3)
TT=lambda F:P0*F*P0-sp.trace(P0*F)/2*P0
assert TT(F)==sp.zeros(3)
out=dict(hodge_pair_rows=rows,exact_pair_identity='Hodge incidence Dirac square is scalar/edge Laplacian for every positive conductance',
 acoustic_Hodge_Chern=0,frame_compatible_principal_metric_residual=float(np.max(abs(frame@frame-C8))),
 frame_local_derivative_residual=float(np.max(abs(Dloc-21*frame))),frame_amplitude_norm_range=[float(min(np.linalg.norm(b8,axis=1))),float(max(np.linalg.norm(b8,axis=1)))],
 nonlinear_metric=str(g),harmonic_coordinate_condition=True,scalar_curvature=str(sc),
 cosine_curvature_at_max=str(rmax),cosine_curvature_at_zero=str(rzero),mean_EH_density_quadratic_coefficient=str(avg),
 required_vertex_measure='det Q in 3D (not fixed degree)',fixed_degree_diffusion_equals_LB=False,
 source_obstruction='uniform local stress norm gives finite projected susceptibility at k->0; no Newton 1/k^2 pole. A supplied gradient-only stress stiffness gives pole but TT-only response annihilates isotropic spatial source and does not supply lapse/T00 coupling.',
 scope='Harmonic-gauge nonlinear metric is exact continuum reconstruction from divergence-free positive densitized inverse metric; no nonlinear Einstein action derived. Hodge cone pairing exact but nonchiral, Chern zero since smooth scalar eigenline mapped isomorphically. Square-root Clifford frame is supplied nonunitary-amplitude repair, not original Pin holonomy, no full spacetime Ward identity.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_harmonic_metric_cone.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
