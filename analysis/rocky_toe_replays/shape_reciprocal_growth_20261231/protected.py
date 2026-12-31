"""Rotor-backreacting identity-failure activation and reversible feedback record reset."""
import numpy as np,json,itertools as it,math
from scipy.linalg import expm
from fractions import Fraction
I2=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
# prior compensated rotor, one exactly conserved X-clock sector (s,t)=(+,+),
# finite physical Fourier cutoff; alpha multiplication is truncated.
phi=(1+np.sqrt(5))/2;theta=.2;S=1+phi**2;P=phi
A=np.sqrt((S-np.sqrt(S*S-4*P*P/np.cos(theta)**2))/2)
B=np.sqrt(S-A*A)
ms=np.arange(-2,3);n=len(ms);M=3.
T=np.diag(np.ones(n-1),1);cos=(T+T.T)/2
# prior V(alpha)=cos theta Z+sin theta(cos alpha X+sin alpha Y)
sigp=np.array([[0,1],[0,0]]);sigm=sigp.T
HR=np.kron(np.diag(ms**2/(2*M)),I2)+(A+B*np.cos(theta))*np.kron(np.eye(n),Z)+B*np.sin(theta)*(np.kron(T,sigp)+np.kron(T.T,sigm))
KR0=np.kron(cos,I2);d=HR.shape[0]
t=1.;k=np.pi/2;eps=.2;KR=k*np.eye(d)+eps*KR0
assert np.linalg.norm(HR@KR-KR@HR)>1e-4
Rp=expm(-1j*t*(HR+KR));Rm=expm(-1j*t*(HR-KR))
R0=(Rp+Rm)/2;R1=(Rp-Rm)/2
pmin=9/16*(1-abs(eps)*t*np.linalg.norm(KR0,2))**2
# Delay-controlled 3-flag involution for activation on one-marker sector.
C=np.roll(np.eye(3),1,axis=0);A3=np.eye(3)-2*C-2*C.T;G=A3/3
Q=[np.kron(np.kron(a,b),c) for a,b,c in [(X,I2,I2),(Z,X,I2),(Z,Y,I2),(Z,Z,X),(Z,Z,Y)]]
U=(np.kron(Q[0],A3)+sum(np.kron(q,np.eye(3))*w for q,w in zip(Q[1:],(2,1,1,1))))/4
assert np.max(abs(U@U-np.eye(24)))<1e-12
H=np.kron(HR,np.eye(24))+np.kron(KR,U)
E=expm(-1j*t*H)
fact=np.kron(R0,np.eye(24))+np.kron(R1,U)
full_res=float(np.max(abs(E-fact)));assert full_res<1e-11
# Rotor operators by measured flags. Success flag 4 gives G; remaining three I.
K={0:R0,1:(1+1j)*R1/4,2:(2+1j)*R1/4,4:3*R1/4}
for f in range(8):
 block=E.reshape(d,8,3,d,8,3)[:,f,:,:,0,:].reshape(d*3,d*3)
 expect=np.kron(K.get(f,np.zeros((d,d))),G if f==4 else np.eye(3))
 assert np.max(abs(block-expect))<1e-11
assert np.max(abs(sum(q.conj().T@q for q in K.values())-np.eye(d)))<1e-11
mineig=float(np.linalg.eigvalsh(K[4].conj().T@K[4])[0]);assert mineig>=pmin-1e-11
# Resource factory prior explicit 1760 single-location Pauli cases, 302 accepted-correctable. 
# Here readiness is a supplied coherent oracle with an independent mixture of one-fault/no-fault.
# It represents completed verified preparation/ideal correction, not a replay of noisy 54-qubit circuit.
readiness=1-.01+.01*302/1760
Rfree=expm(-1j*t*HR)
Kready={f:np.sqrt(readiness)*R for f,R in K.items()}
Kready[8]=np.sqrt(1-readiness)*Rfree  # resource rejected, no data action
assert np.max(abs(sum(q.conj().T@q for q in Kready.values())-np.eye(d)))<1e-11
pbound=readiness*pmin
# Coherent record all branch histories; if success, data frozen G and rotor continues free evolution.
# The comparator all-I data branches has the same rotor maps. Stacked isometry W_N.
rows=[];filters=[]
hist={(False,()):np.eye(d,dtype=complex)}
for N in range(1,5):
 h={}
 for (done,rec),R in hist.items():
  if done:h[(True,rec+(9,))]=Rfree@R
  else:
   for f,q in Kready.items():h[(f==4,rec+(f,))]=q@R
 hist=h
 W=np.vstack(list(hist.values()))
 assert np.max(abs(W.conj().T@W-np.eye(d)))<1e-10
 V=np.vstack([np.kron(R,G if done else np.eye(3)) for (done,_),R in hist.items()])
 # Compression after comparator inverse back to initial blank record.
 Kblank=np.kron(np.eye(d),G)
 Kcalc=np.kron(W,np.eye(3)).conj().T@V
 EF=sum(R.conj().T@R for (done,_),R in hist.items() if not done)
 assert np.max(abs(Kcalc-(Kblank+np.kron(EF,np.eye(3)-G))))<1e-10
 err=np.linalg.norm(V-np.kron(W,G),2)
 fprob=float(np.linalg.eigvalsh(EF)[-1]);assert abs(err-2*np.sqrt(fprob))<1e-9
 assert fprob<=(1-pbound)**N+1e-10
 rows.append(dict(rounds=N,record_branches=len(hist),max_failure_probability=fprob,reversible_reset_isometry_error=float(err),uniform_bound=2*(1-pbound)**(N/2)))
 # Aggregate success only, reference inverse and all-blank flag projection:
 # compression equals (I-EF)⊗G. A contractive rotor-only inverse filter restores exactly.
 Wsucc=np.vstack([R if done else np.zeros_like(R) for (done,_),R in hist.items()])
 succ_compress=W.conj().T@Wsucc
 assert np.max(abs(succ_compress-(np.eye(d)-EF)))<1e-10
 c=1-(1-pbound)**N;fil=c*np.linalg.inv(np.eye(d)-EF)
 assert np.linalg.norm(fil,2)<=1+1e-10
 res=np.max(abs(fil@succ_compress-c*np.eye(d)))
 assert res<1e-10
 filters.append(dict(rounds=N,heralded_exact_success_probability=c*c,filter_operator_norm=float(np.linalg.norm(fil,2)),restoration_residual=float(res)))

# Long horizon failure effect recurrence E_N=sum_{fail} R_f† E_(N-1) R_f.
EF=np.eye(d,dtype=complex);long=[]
for N in range(1,65):
 EF=sum(R.conj().T@EF@R for f,R in Kready.items() if f!=4)
 fprob=float(np.linalg.eigvalsh(EF)[-1]);assert fprob<=(1-pbound)**N+1e-10
 if N in (8,16,32,64):long.append(dict(rounds=N,max_failure_probability=fprob,reset_isometry_error=2*np.sqrt(max(0,fprob)),uniform_bound=2*(1-pbound)**(N/2)))
# Retained record dephasing in commuting timing example; success amplitude and identity-failure vector.
a,b=np.pi/2,np.pi/6
over=(9/16)*np.sin(a)*np.sin(b)/(1-np.cos(a)*np.cos(b)-(7/16)*np.sin(a)*np.sin(b))
assert abs(over-9/25)<1e-12
# A scalar information-disturbance witness: probability-perfect distinguishing of retained record
# relative to equal-prior pure timing sectors; overlap c yields optimal visibility c, D=sqrt(1-c²).
# This is independent of whether observer actually reads records.
# Incorporate a two-copy cursor as separate history controller around forward/reference inverse macro.
# V_i on rotor+marker data, arbitrary test 5-stage unitary list (resource proxy, conditional unitary,
# free rotor evolution, phase, inverse) to certify exact history gauge including noncommuting rotor data.
# A physically local cursor carries one supplied macro at a time, not a derivation of elementary locality.
# Use smaller rotor truncation 2 dimensions for explicit Kronecker check.
small=HR[:2,:2];smallK=KR[:2,:2]
Gates=[expm(-1j*.21*np.kron(small,np.eye(3))),expm(-1j*.17*np.kron(smallK,G)),
       np.kron(np.eye(2),C),expm(1j*.17*np.kron(smallK,G))]
Vs=[np.eye(6,dtype=complex)]
for u in Gates:Vs.append(u@Vs[-1])
L=len(Gates);N=L+1;nc=N*N
h=np.zeros((nc,nc));phys=np.zeros((nc*6,nc*6),complex);F=np.zeros_like(phys)
for a,b in it.product(range(N),repeat=2):
 i=a*N+b;h[i,i]=20*(a!=b);phys[i*6:(i+1)*6,i*6:(i+1)*6]=h[i,i]*np.eye(6);F[i*6:(i+1)*6,i*6:(i+1)*6]=Vs[a]
 for x,y,u in [(a+1,b,Gates[a] if a<L else None),(a,b+1,np.eye(6))]:
  if x>=N or y>=N:continue
  j=x*N+y;h[i,j]=h[j,i]=1
  phys[j*6:(j+1)*6,i*6:(i+1)*6]=u;phys[i*6:(i+1)*6,j*6:(j+1)*6]=u.conj().T
assert np.max(abs(F.conj().T@phys@F-np.kron(h,np.eye(6))))<1e-11
endpoint=expm(-1j*31*phys)[-6:,:6];scalar=expm(-1j*31*h)[-1,0]
cursor_res=float(np.max(abs(endpoint-scalar*Vs[-1])));assert cursor_res<1e-11
print(json.dumps(dict(rotor_dimension=d,rotor_noncommuting_coupling_norm=float(np.linalg.norm(HR@KR-KR@HR)),full_operator_factorization_residual=full_res,success_lower_bound_Duhamel=pmin,actual_min_success=mineig,resource_prior_fault_acceptance_fraction="302/1760",supplied_resource_noise_mixture_ready_probability=readiness,combined_success_lower_bound=pbound,explicit_coherent_history_checks=rows,exact_heralded_filter_checks=filters,long_horizon_checks=long,retained_record_overlap="9/25",retained_record_discrimination=float(np.sqrt(1-over**2)),two_copy_cursor_macro_endpoint_residual=cursor_res,all_assertions_passed=True),indent=2))
