"""Exact dressed-band paired cosine phase from two exchange channels."""
import numpy as np, json,pathlib, math
from scipy.linalg import expm
P=pathlib.Path(__file__).parent
X9=np.roll(np.eye(9,dtype=complex),1,axis=0); Z3=np.diag(np.exp(2j*np.pi*np.arange(3)/3))
X=np.kron(np.eye(3),X9); Z=np.kron(Z3,np.eye(9)); I=np.eye(27)
C=[I+X,I+Z]; A=np.vstack(C)
H_pair=X+X.conj().T+Z+Z.conj().T
assert np.max(abs(A.conj().T@A-(4*I+H_pair)))<1e-12
d2=12561;g2=2990;D=np.sqrt(d2);g=np.sqrt(g2)
H=np.block([[np.zeros((27,27)),-g*A.conj().T],[-g*A,D*np.eye(54)]])
B=np.zeros((9,3),complex)
for a in range(3):
 for k in range(3):B[a+3*k,a]=1/np.sqrt(3)
V=np.kron(np.eye(3),B); h=V.conj().T@H_pair@V; e,U=np.linalg.eigh(h)
# common spectra -2,1,4 and lambda=2,5,8. dressed vector = cos phi |0,u> + sin phi |bright(Au)>
F=[]; Energies=[]
for j,x in enumerate(e):
 v=V@U[:,j]; w=A@v; lam=float(np.vdot(w,w).real)
 E=(D-np.sqrt(D*D+4*g*g*lam))/2
 ratio=-E/(g*np.sqrt(lam)); vec=np.concatenate([v,ratio*w/np.sqrt(lam)])/np.sqrt(1+ratio*ratio)
 F.append(vec);Energies.append(E)
F=np.array(F).T
assert np.max(abs(F.conj().T@F-np.eye(9)))<1e-12
assert np.max(abs(H@F-F@np.diag(Energies)))<1e-11
assert [math.isqrt(d2+4*g2*l) for l in [2,5,8]]==[191,269,329]
assert all(math.isqrt(d2+4*g2*l)**2==d2+4*g2*l for l in [2,5,8])
# exact dwell: ground energies decrease by 39 and 30
T=2*np.pi/9
Uphys=expm(-1j*T*H);actual=U@F.conj().T@Uphys@F@U.conj().T
target=expm(-1j*4*np.pi/9*h);phase=np.trace(target.conj().T@actual)/9
assert abs(abs(phase)-1)<1e-10
err=np.max(abs(actual-phase*target));assert err<1e-10
# undressed bare mediator does not work: exact return requires all sin gaps vanish, giving only signs as relative phases.
B0=np.vstack([V,np.zeros((54,9))]);bare_survival=np.linalg.norm(B0.conj().T@Uphys@B0,'fro')**2/9
out={'g_squared':g2,'Delta_squared':d2,'ground_splittings':[191,269,329],'dwell':T,'exact_target_residual':err,'dressed_leakage':np.linalg.norm(Uphys@F-F@(F.conj().T@Uphys@F)),'bare_ancilla_survival':bare_survival,'exact_phase_gap_units':[39,30]}
(P/'mediator.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
