"""Two mobile identical fermions, H27 quantum links and energy-exchange comparator."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_H27_quantum_links_metric.py').read_text().split('# Gauge-fixed state:')[0])
# Two noncoplanar BCC plaquettes sharing an edge. Two mobile fundamentals
# plus a static fundamental have trivial net Z3 center.
pos=np.vstack([np.zeros(3,int),b[:3],b[0]+b[1:3]])
tree=[(0,1),(0,2),(0,3),(1,4),(1,5)];chords=[(2,4),(3,5)]
assert np.linalg.matrix_rank(pos)==3
assert all(np.all(abs(pos[i]-pos[j])==1) for i,j in tree+chords)
n=18;shape=(2,27,27,3,n,n)
psi=np.zeros(shape,complex)
for a,c,e in it.permutations(range(3)):
 sign=(-1)**sum([a,c,e][i]>[a,c,e][j] for i in range(3) for j in range(i+1,3))
 psi[:,0,0,e,a,c]=sign/np.sqrt(12)
assert abs(np.vdot(psi,psi)-1)<1e-12
from math import comb
# Noncentral rho trace zero; static fundamental ensures only central terms
# contribute and center acts trivially on wedge²(mobile) tensor static.
dim=2*comb(n,2)*3*27**2//9
assert dim==74358
links=tree+chords
def mat(j):
 if j<5:return np.eye(3)
 return R.reshape((27,1,1,3,3) if j==5 else (1,27,1,3,3))
def rowgate(s,j,t):
 u,v=links[j];u=slice(3*u,3*u+3);v=slice(3*v,3*v+3)
 a=s[...,u,:].copy();b=s[...,v,:].copy();M=mat(j);Md=M.conj().swapaxes(-1,-2)
 s[...,u,:]=np.cos(t)*a-1j*np.sin(t)*(Md@b)
 s[...,v,:]=np.cos(t)*b-1j*np.sin(t)*(M@a)
def hop(s,j,t):
 rowgate(s,j,t);rowgate(s.swapaxes(-1,-2),j,t)
mag=1-np.trace(R,axis1=1,axis2=2).real/3
same=(np.arange(n)[:,None]//3==np.arange(n)[None,:]//3)
coeff=[(.22,.29,.4,.3),(.37,.17,.63,.48)]
kappa=.31
def term(s,j,dt,z):
 alpha,beta,t,U=coeff[z]
 if j<2:s+=(np.exp(-1j*alpha*dt)-1)*s.mean(axis=j,keepdims=True)
 elif j<4:s*=np.exp(-1j*beta*dt*mag).reshape((27,1,1,1,1) if j==2 else (1,27,1,1,1))
 elif j==4:s*=np.exp(-1j*U*dt*same)
 else:hop(s,j-5,t*dt)
def metric(p,dt):
 a=p[0].copy();b=p[1].copy()
 p[0]=np.cos(kappa*dt)*a-1j*np.sin(kappa*dt)*b
 p[1]=np.cos(kappa*dt)*b-1j*np.sin(kappa*dt)*a
def step(p,dt):
 metric(p,dt/2)
 for z in range(2):
  for j in range(12):term(p[z],j,dt/2,z)
  for j in reversed(range(12)):term(p[z],j,dt/2,z)
 metric(p,dt/2)
def energy(p):
 a=float(2*kappa*np.vdot(p[0],p[1]).real);b=0.;c=0.
 for z,s in enumerate(p):
  al,be,t,U=coeff[z]
  for j in range(2):
   b+=al*27*np.sum(abs(s.mean(axis=j))**2)
   sh=(27,1,1,1,1) if j==0 else (1,27,1,1,1)
   b+=be*np.sum(abs(s)**2*mag.reshape(sh))
  c+=U*np.sum(abs(s)**2*same)
  for j,(u,v) in enumerate(links):
   aa=s[...,3*u:3*u+3,:];bb=s[...,3*v:3*v+3,:]
   c+=4*t*np.vdot(bb,mat(j)@aa).real
 return np.array([a,b,c],float)
def gauge_error(p):
 errs=[]
 for h in [(0,1,0),(0,0,1)]:
  j=idx[h];perm=conj[idx[inv(h)]];U=np.kron(np.eye(6),R[j])
  v=p[:,perm][:,:,perm];v=U@v@U.T
  v=np.einsum('ab,xyzbij->xyzaij',R[j],v)
  errs.append(float(np.linalg.norm(v-p)))
 return max(errs)
assert gauge_error(psi)<1e-12
E0=energy(psi);rows=[]
for dt in [.1,.05]:
 p=psi.copy()
 for _ in range(round(.4/dt)):step(p,dt)
 E=energy(p);norm=float(np.vdot(p,p).real);gauge=gauge_error(p)
 anti=float(np.linalg.norm(p+p.swapaxes(-1,-2)))
 assert abs(norm-1)<1e-10 and gauge<1e-10 and anti<1e-10
 flat=p.reshape(2,-1);ev=eigh(flat@flat.conj().T,eigvals_only=True)
 ent=float(-sum(x*np.log2(x) for x in ev if x>0))
 row=dict(dt=dt,energy_initial=E0.tolist(),energy_final=E.tolist(),total_energy_drift=float(abs(sum(E-E0))),metric_energy_change=float(E[0]-E0[0]),gauge_residual=gauge,antisymmetry_residual=anti,normalization=norm,metric_environment_entropy_bits=ent)
 rows.append(row);print(row,flush=True)
assert rows[1]['total_energy_drift']<rows[0]['total_energy_drift']/2
# Recovery of genuinely entangled metric with prior four-carrier singlet code.
src=Path(__file__).with_name('toe_20261213_H27_quantum_links_metric.py').read_text()
exec(src.split('# Native exact single-erasure recovery')[1].split('rows=[]')[0].split('\n',1)[1])
rec=[recovery(p,i) for i in range(4)];assert max(rec)<1e-12
# Two-carrier loss can expose a whole logical bit: first two carriers
# reduced states have orthogonal support Q1 versus Q8.
e=enc.reshape(64,64,2);r0=e[:,:,0]@e[:,:,0].conj().T;r1=e[:,:,1]@e[:,:,1].conj().T
trace_distance=float(sum(abs(eigh(r0-r1,eigvals_only=True)))/2)
assert abs(trace_distance-1)<1e-12
out=dict(sites=pos.tolist(),mobile_fermions=2,static_fundamental_sources=1,physical_dimension=dim,gauge_fixed_amplitudes=int(np.prod(shape)),energy_rows=rows,metric_recovery_residuals=rec,two_carrier_environment_trace_distance=trace_distance,
 scope='Supplied finite H27 gauge model on two noncoplanar BCC plaquettes; exact antisymmetry, residual Gauss symmetry, second-order Trotter energy convergence, coherent metric energy exchange, ideal flagged recovery. Static fundamental source, finite group, not chiral SU3 or Einstein dynamics. Two-erasure counterexample for first two carriers. No physical fault-tolerant gate synthesis.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_H27_two_fermion_energy.json').write_text(json.dumps(out,indent=2))
