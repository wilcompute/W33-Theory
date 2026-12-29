"""Verify actual 81x81 bus evolution and rigorous outer coherent-fault bound."""
import numpy as np,json,pathlib,math
from scipy.linalg import expm
P=pathlib.Path(__file__).parent
X9=np.roll(np.eye(9,dtype=complex),1,axis=0);Z3=np.diag(np.exp(2j*np.pi*np.arange(3)/3))
X=np.kron(np.eye(3),X9);Z=np.kron(Z3,np.eye(9));I=np.eye(27)
A=np.vstack([I+X,I+Z]);Hpair=X+X.conj().T+Z+Z.conj().T
zero=np.zeros((27,27));zero2=np.zeros((54,54));Hx=np.block([[zero,A.conj().T],[A,zero2]])
Hy=np.block([[zero,-1j*A.conj().T],[1j*A,zero2]])
B=np.zeros((9,3),complex)
for a in range(3):
 for k in range(3):B[a+3*k,a]=1/np.sqrt(3)
V=np.kron(np.eye(3),B);E=np.vstack([V,np.zeros((54,9))]);K=V.conj().T@Hpair@V
Utarget=expm(-1j*4*np.pi/9*(K+2*np.eye(9)))
target=E@Utarget
seq=json.loads((P/'composite_sequences.json').read_text());out={}
for name,t in seq.items():
 mats=[Hx,Hy]
 # spectral factorization once per axis, actual physical time evolution
 evec=[np.linalg.eigh(H) for H in mats]
 vals=[]
 for eps in [0,.001,.01]:
  F=E.copy()
  for j,x in enumerate(t):
   es,vs=evec[j%2];F=vs@(np.exp(-1j*es*x*(1+eps))[:,None]*(vs.conj().T@F))
  err=float(np.linalg.norm(F-target,2))
  aux=float(np.linalg.norm(F[27:],2)**2)
  # Correctable weight <=1 expansion after ideal local gate and decoding; remainder norm
  tail=sum(math.comb(9,k)*err**k for k in range(2,10))
  vals.append({'eps':eps,'actual_operator_error':err,'worst_aux_leakage':aux,'outer_entanglement_infidelity_upper_bound':min(1,tail**2)})
 assert vals[0]['actual_operator_error']<1e-10
 out[name]=vals
(P/'physical_composite.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
