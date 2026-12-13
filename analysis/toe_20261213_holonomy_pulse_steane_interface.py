"""Explicit singlet logical pulse compiler, erasure recovery and ideal Steane interface."""
from pathlib import Path
import numpy as np,itertools as it,json,sympy as sp
from scipy.optimize import least_squares
from scipy.linalg import eigh
data=Path(__file__).resolve().parents[1]/'data'
j=json.loads((data/'toe_20261213_equivariant_index_universal_code.json').read_text())
P=9*np.eye(9)-np.ones((9,9));T1=np.einsum('ab,cd->abcd',P,P);T2=T1.transpose(0,2,1,3);T3=T1.transpose(0,2,3,1)
T4=np.einsum('ia,ib,ic,id->abcd',P,P,P,P,optimize=True)
T=np.stack([T1,T2,T3,T4]);C=T.reshape(4,-1).T;G=C.T@C
w,V=eigh(G);Ghalf=(V*np.sqrt(w))@V.T;Gi=(V*(1/np.sqrt(w)))@V.T
Q=C@Gi;assert np.max(abs(Q.T@Q-np.eye(4)))<1e-12
ops=[np.array(sp.Matrix(M).applyfunc(sp.Rational),float) for M in j['logical_Hamiltonians']]
Hs=[Ghalf@M@Gi for M in ops];assert max(np.max(abs(H-H.T)) for H in Hs)<1e-10
# Fix basis so first swap is CZ, ordering the unique -1 eigenvector last.
w,U=eigh(Hs[0]);U=U[:,[1,2,3,0]];Q=Q@U;Hs=[U.T@H@U for H in Hs]
CZ=np.diag([1,1,1,-1]);assert np.max(abs(Hs[0]-CZ))<1e-11
# 4 types (third swap redundant), traceless normalized generators.
ids=[0,1,3,4];gens=[];norms=[]
for k in ids:
 H=Hs[k]-np.trace(Hs[k])*np.eye(4)/4;nm=np.linalg.norm(H,2);norms.append(nm);gens.append(H/nm)
ev=[eigh(H) for H in gens];seq=list(range(4))*9
def calc(x,target,jac=False):
 E=[(v*np.exp(-1j*t*w))@v.T for t,k in zip(x,seq) for w,v in [ev[k]]]
 pre=[np.eye(4,dtype=complex)]
 for e in E:pre.append(e@pre[-1])
 y=pre[-1]-target
 if not jac:return np.r_[y.real.ravel(),y.imag.ravel()]
 suf=np.eye(4,dtype=complex);cols=[]
 for i in range(len(E)-1,-1,-1):
  q=suf@(-1j*gens[seq[i]])@pre[i+1];cols.append(np.r_[q.real.ravel(),q.imag.ravel()]);suf=suf@E[i]
 return np.column_stack(cols[::-1])
H=np.array([[1,1],[1,-1]])/np.sqrt(2);Tg=np.diag([1,np.exp(1j*np.pi/4)])
CNOT=np.eye(4);CNOT[[2,3]]=CNOT[[3,2]]
targets={'H1':np.kron(H,np.eye(2)),'T1':np.kron(Tg,np.eye(2)),'H2':np.kron(np.eye(2),H),'T2':np.kron(np.eye(2),Tg),'CNOT':CNOT}
rng=np.random.default_rng(991);compiled={}
for name,A in targets.items():
 target=A.astype(complex)*np.exp(-1j*np.angle(np.linalg.det(A))/4)
 best=None
 for attempt in range(6):
  sol=least_squares(calc,rng.normal(0,1.5,len(seq)),jac=lambda x,t:calc(x,t,True),args=(target,),max_nfev=180,ftol=1e-12,gtol=1e-12,xtol=1e-12)
  err=np.linalg.norm(sol.fun)
  if best is None or err<best[0]:best=(err,sol.x)
  if err<1e-9:break
 assert best[0]<1e-7,(name,best[0])
 compiled[name]=dict(residual=float(best[0]),pulse_times=best[1].tolist(),raw_generator_times=[float(t/norms[k]) for t,k in zip(best[1],seq)])
 print('GATE',name,best[0],flush=True)
# Explicit known-erasure recovery isometry on remaining three carriers.
# Orthonormal sum-zero coordinates (Helmert).
F=np.zeros((9,8))
for k in range(1,9):
 F[:k,k-1]=1/np.sqrt(k*(k+1));F[k,k-1]=-k/np.sqrt(k*(k+1))
assert np.max(abs(F.T@F-np.eye(8)))<1e-12
V=Q.reshape(9,9,9,9,4);V=np.einsum('ai,bj,ck,dl,abcdm->ijklm',F,F,F,F,V,optimize=True)
max_orth=0;max_recovery=0
for site in range(4):
 # R columns index logical l and erased basis a: 512x32.
 B=np.moveaxis(V,site,0).reshape(8,512,4);R=(np.sqrt(8)*B.transpose(1,2,0)).reshape(512,32)
 max_orth=max(max_orth,float(np.max(abs(R.T@R-np.eye(32)))))
 for _ in range(10):
  psi=rng.normal(size=4)+1j*rng.normal(size=4);psi/=np.linalg.norm(psi)
  a=np.einsum('aib,b->ai',B,psi);decoded=(R.T@a.T).reshape(4,8,8)
  rho=np.einsum('iab,jab->ij',decoded,decoded.conj())
  max_recovery=max(max_recovery,float(np.max(abs(rho-np.outer(psi,psi.conj())))))
assert max_orth<1e-10 and max_recovery<1e-10
# Ideal transfer to two Steane logical qubits through Bell teleportation.
# This is a logical interface, not a noisy gadget implementation.
cols=np.array(list(it.product(range(2),repeat=3))[1:],dtype=int)
E=np.zeros((128,2))
for x in it.product(range(2),repeat=3):
 word=cols@np.array(x)%2;k=sum(int(b)<<i for i,b in enumerate(word))
 E[k,0]=1/np.sqrt(8);E[k^127,1]=1/np.sqrt(8)
assert np.allclose(E.T@E,np.eye(2));EE=np.kron(E,E)
X2=np.array([[0,1],[1,0]]);Z2=np.diag([1,-1])
paulis=[np.linalg.matrix_power(X2,a)@np.linalg.matrix_power(Z2,b) for a,b in it.product(range(2),repeat=2)]
error=0
for P1,P2 in it.product(paulis,repeat=2):
 P0=np.kron(P1,P2)
 # Ideal normalized post-Bell branch is E(P1 x P2) psi; Pauli frame correction.
 # Logical Pauli action is represented by transversal physical X and Z on Steane.
 xx=np.array([i^127 for i in range(128)]);zz=np.array([(-1)**i.bit_count() for i in range(128)])
 def phys(P):
  V0=E.copy()
  for a,b in it.product(range(2),repeat=2):
   if np.array_equal(P,np.linalg.matrix_power(X2,a)@np.linalg.matrix_power(Z2,b)):
    if b:V0=zz[:,None]*V0
    if a:V0=V0[xx]
    return V0
 W=np.kron(phys(P1),phys(P2));error=max(error,float(np.max(abs(W@P0.T-EE))))
assert error<1e-12
out=dict(logical_gate_compilation=compiled,pulse_generator_sequence=[ids[i] for i in seq],native_CZ=True,
 erasure_isometry_max_orthogonality_residual=max_orth,erasure_recovery_max_residual=max_recovery,
 ideal_two_Steane_teleportation_branches=16,ideal_teleportation_max_residual=error,
 scope='numerical pulse synthesis on exact invariant code with continuously controllable two-body Hamiltonians; exact gate Lie algebra established separately. Known erasure recovery and ideal logical teleportation into Steane blocks, not a physical noisy interface or end-to-end fault-tolerant gate.')
print({k:v for k,v in out.items() if k!='logical_gate_compilation'},flush=True)
(data/'toe_20261213_holonomy_pulse_steane_interface.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
