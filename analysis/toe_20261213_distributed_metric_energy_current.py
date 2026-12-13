"""Distributed metric qubits with exact energy currents in H27 two-fermion plaquette."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_H27_quantum_links_metric.py').read_text().split('# Gauge-fixed state:')[0])
from scipy.sparse.linalg import LinearOperator,expm_multiply
from math import comb
# BCC four-cycle, 3 tree links and 1 chord. Two metric qubits, two
# identical mobile fundamentals and one static fundamental.
links=[(0,1),(1,2),(2,3),(3,0)];n=12
shape=(4,27,3,n,n);dim=int(np.prod(shape))
p=np.zeros(shape,complex)
for a,c,e in it.permutations(range(3)):
 sign=(-1)**sum([a,c,e][i]>[a,c,e][j] for i in range(3) for j in range(i+1,3))
 p[:,0,e,a,c]=sign/np.sqrt(24)
assert abs(np.vdot(p,p)-1)<1e-12
assert 4*comb(n,2)*3*27//9==2376
M=R[:,None,:,:]
mag=1-np.trace(R,axis1=1,axis2=2).real/3
same=np.arange(n)[:,None]//3==np.arange(n)[None,:]//3
# Each region includes local metric rotation, conditional two edge
# hoppings, one-half electric+magnetic plaquette energy and onsite term.
def hop(s,j):
 u,v=links[j];u=slice(3*u,3*u+3);v=slice(3*v,3*v+3)
 z=np.zeros_like(s);U=M if j==3 else np.eye(3)
 z[...,u,:]=U.conj().swapaxes(-1,-2)@s[...,v,:]
 z[...,v,:]=U@s[...,u,:]
 return z-z.swapaxes(-1,-2) # hW+Wh^T for antisymmetric W
def region(p,k):
 out=.23*p[np.arange(4)^(1<<k)].copy()
 for m in range(4):
  b=(m>>k)&1;s=p[m];a=.18+.12*b;t=.31+.17*b
  out[m]+=.5*a*(s.mean(axis=0,keepdims=True)+mag[:,None,None,None]*s)
  out[m]+=(.2+.12*b)*same*s/2
  for j in [2*k,2*k+1]:out[m]+=t*hop(s,j)
 return out
def linkmetric(p):
 z=np.array([1 if (m&1)==((m>>1)&1) else -1 for m in range(4)])
 return .19*z[:,None,None,None,None]*p
ops=[lambda p:region(p,0),lambda p:region(p,1),linkmetric]
def ham(p):return sum(f(p) for f in ops)
def gauge(p):
 err=[]
 for h in [(0,1,0),(0,0,1)]:
  j=idx[h];pp=conj[idx[inv(h)]];U=np.kron(np.eye(4),R[j])
  v=U@p[:,pp]@U.T;v=np.einsum('ab,xybij->xyaij',R[j],v)
  err.append(float(np.linalg.norm(v-p)))
 return max(err)
assert gauge(p)<1e-12
# Exact Hermitian Hamiltonian on antisymmetric sector. On arbitrary
# amplitudes project input first; gives Hermitian extension P H P.
def mv(v):
 a=np.asarray(v,dtype=complex).reshape(shape);a=(a-a.swapaxes(-1,-2))/2
 return (-1j*ham(a)).ravel()
LO=LinearOperator((dim,dim),matvec=mv,rmatvec=lambda v:-mv(v),dtype=np.complex128)
rng=np.random.default_rng(781)
x=rng.normal(size=dim)+1j*rng.normal(size=dim);y=rng.normal(size=dim)+1j*rng.normal(size=dim)
assert abs(np.vdot(x,mv(y))+np.vdot(mv(x),y))<1e-8
# Energy currents J_ij=i<[H_j,H_i]> = -2 Im <H_j psi,H_i psi>.
def diagnostics(p):
 ps=[f(p) for f in ops];E=np.array([np.vdot(p,q).real for q in ps])
 J=np.array([[-2*np.vdot(q,r).imag for q in ps] for r in ps])
 assert np.max(abs(J+J.T))<1e-12
 # metric qubits and matter entanglement
 F=p.reshape(4,-1);ev=eigh(F@F.conj().T,eigvals_only=True)
 ent=-sum(x*np.log2(x) for x in ev if x>1e-14)
 return E,J,float(ent)
E0,J0,_=diagnostics(p)
t=.35
p1=expm_multiply(t*LO,p.ravel(),traceA=0).reshape(shape)
E,J,ent=diagnostics(p1)
assert abs(E.sum()-E0.sum())<1e-10 and abs(np.vdot(p1,p1)-1)<1e-10
assert gauge(p1)<1e-10 and np.linalg.norm(p1+p1.swapaxes(-1,-2))<1e-10
dt=1e-4
plus=expm_multiply(dt*LO,p1.ravel(),traceA=0).reshape(shape)
minus=expm_multiply(-dt*LO,p1.ravel(),traceA=0).reshape(shape)
der=(diagnostics(plus)[0]-diagnostics(minus)[0])/(2*dt)
err=np.max(abs(der-J.sum(1)));assert err<1e-7
out=dict(physical_dimension=2376,kinematic_amplitudes=dim,metric_qubits=2,initial_energy=E0.tolist(),final_energy=E.tolist(),total_energy_residual=float(abs(E.sum()-E0.sum())),current_matrix=J.tolist(),local_energy_derivative=der.tolist(),continuity_residual=float(err),gauge_residual=gauge(p1),antisymmetry_residual=float(np.linalg.norm(p1+p1.swapaxes(-1,-2))),metric_environment_entropy_bits=ent,scope='Supplied gauge-invariant finite plaquette Hamiltonian and two spatially assigned metric qubits with Ising coupling. Exact Hamiltonian exponential numerical action, energy-current continuity for chosen partition, not gravitational stress tensor, Einstein constraints or continuum dispersion. Static fundamental source, no physical noisy recovery.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_distributed_metric_energy_current.json').write_text(json.dumps(out,indent=2))
