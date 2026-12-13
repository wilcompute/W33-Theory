"""Loss-transparent encoded gauge geometry: causal path orders and reduced memory."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_distributed_metric_energy_current.py').read_text().split('# Energy currents')[0])
# All H terms move at most one mobile fermion by one graph edge.
# Start both at site0, both opposite at site2 needs four elementary hops.
s2=slice(6,9)
def oppone(v):return float(np.linalg.norm(v[...,s2,:]))
def opptwo(v):return float(np.linalg.norm(v[...,s2,s2]))
rows=[];z=p.copy()
for k in range(5):
 rows.append(dict(order=k,one_opposite_norm=oppone(z),both_opposite_norm=opptwo(z)))
 z=ham(z)
assert all(r['one_opposite_norm']<1e-13 for r in rows[:2])
assert all(r['both_opposite_norm']<1e-13 for r in rows[:4])
assert rows[2]['one_opposite_norm']>0 and rows[4]['both_opposite_norm']>0
# Exact continuous-time evolution, distance-dependent short-time arrival.
ts=[]
for t in [.025,.05,.1,.2]:
 psi=expm_multiply(t*LO,p.ravel(),traceA=0).reshape(shape)
 a=oppone(psi)**2;b=opptwo(psi)**2
 ts.append(dict(t=t,one_opposite_probability=a,both_opposite_probability=b,one_over_t4=a/t**4,both_over_t8=b/t**8,gauge_residual=gauge(psi)))
# Boundary elimination retaining both particles on opposite sites 0,2.
mask=np.isin(np.arange(n)//3,[0,2]);mask=mask[:,None]&mask[None,:]
def Q(v):return v*(~mask)
q0=Q(ham(p));norm0=np.linalg.norm(q0);assert norm0>0
basis=[q0/norm0];defects=[]
for j in range(17):
 z=Q(ham(basis[-1]))
 for _ in range(2):
  for b in basis:z-=np.vdot(b,z)*b
 nz=np.linalg.norm(z);defects.append(float(nz))
 if nz<1e-10:break
 basis.append(z/nz)
Wk=np.column_stack([z.ravel() for z in basis])
assert np.linalg.norm(Wk.conj().T@Wk-np.eye(len(basis)))<1e-10
Ck=np.column_stack([Q(ham(z)).ravel() for z in basis]);T=Wk.conj().T@Ck
assert np.linalg.norm(T-T.conj().T)<1e-10
from scipy.linalg import expm
# scalar projected memory kernel <q0|e^{-i QHQ t}|q0>
def qmv(v):return (-1j*Q(ham(Q(np.asarray(v,complex).reshape(shape))))).ravel()
QLO=LinearOperator((dim,dim),matvec=qmv,rmatvec=lambda v:-qmv(v),dtype=np.complex128)
mem=[]
for t in [.1,.5,1.,2.]:
 exact=np.vdot(q0,expm_multiply(t*QLO,q0.ravel(),traceA=0).reshape(shape))
 small=norm0**2*expm(-1j*t*T)[0,0]
 mem.append(dict(t=t,absolute_error=float(abs(exact-small)),kernel_magnitude=float(abs(exact))))
# Native metric erasure isometry, compare actual logical state Schmidt
# references after evolution with all 16 single-loss pairs.
src=Path(__file__).with_name('toe_20261213_H27_quantum_links_metric.py').read_text()
exec(src.split('# Native exact single-erasure recovery')[1].split('rows=[]')[0].split('\n',1)[1])
# p reshaped metric basis m=bit0+2bit1; Schmidt reference rank<=4.
p1=expm_multiply(.35*LO,p.ravel(),traceA=0).reshape(shape)
fl=p1.reshape(4,-1);rho=fl@fl.conj().T;ev,V0=eigh(rho);amp=(V0*np.sqrt(np.maximum(ev,0)))@V0.conj().T
# Actual post-loss state in surviving compressed isometry coordinates:
# erasure labels form maximally mixed 8x8 syndrome, logical state intact.
# Verify branch intertwiners on both blocks for all 4 choices, and
# use their tensor products to verify coupled metric ZZ on actual reference.
W0=[];maxerr=0
for i in range(4):
 A=np.moveaxis(enc,i,0).reshape(8,512,2);D=A.transpose(1,2,0).reshape(512,16)*np.sqrt(8)
 for O in [np.array([[0,1],[1,0]]),np.diag([1,-1])]:
  L=D@np.kron(O,np.eye(8))@D.T
  maxerr=max(maxerr,max(np.linalg.norm(L@a-a@O) for a in A))
 W0.append(D)
Z=np.diag([1,-1]);Z2=np.kron(Z,Z)
ref0=np.trace(amp.conj().T@Z2@amp).real
err=0.
for i,j in it.product(range(4),repeat=2):
 # compress actual surviving operators independently, tensor products act
 # on logical pair and maximally mixed syndrome in decoded coordinates.
 O0=W0[i].T@(W0[i]@np.kron(Z,np.eye(8))@W0[i].T)@W0[i]
 O1=W0[j].T@(W0[j]@np.kron(Z,np.eye(8))@W0[j].T)@W0[j]
 z0=np.einsum('iaja->ij',O0.reshape(2,8,2,8))/8
 z1=np.einsum('iaja->ij',O1.reshape(2,8,2,8))/8
 err=max(err,abs(np.trace(amp.conj().T@np.kron(z0,z1)@amp).real-ref0))
assert maxerr<1e-12 and err<1e-12
out=dict(path_order_rows=rows,arrival_rows=ts,numerical_memory_Krylov_dimension=len(basis),Arnoldi_residuals=defects,memory_kernel_rows=mem,all_single_loss_pairs=16,max_logical_intertwiner_residual=float(maxerr),metric_ZZ_expectation_residual=float(err),
 scope='Actual prior H27 two-fermion two-metric Hamiltonian; graph-local Taylor path orders, numerical reduced scalar memory kernel via Krylov, actual evolved metric reference with ideal flagged loss-transparent X/Z and ZZ supports. Not full physical gate synthesis, autonomous error correction, exact finite memory rank or relativistic light cone.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_protected_causal_memory.json').write_text(json.dumps(out,indent=2))
