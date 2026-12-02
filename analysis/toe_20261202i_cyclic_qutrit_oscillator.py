import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json
from scipy.linalg import eigh
from scipy.special import eval_hermite,factorial
rows=[]
for d in [9,27,81,243]:
 j=np.arange(-(d//2),d//2+1);a=np.sqrt(2*np.pi/d);x=a*j;F=np.exp(-2j*np.pi*np.outer(j,j)/d)/np.sqrt(d);P=F.conj().T@np.diag(x)@F;Q=np.diag(x)
 for w in [.125,.5,1.5]:
  H=(P@P+w*w*Q@Q)/2;ev,V=eigh(H,subset_by_index=[0,5]);n=np.arange(6);analytic=w*(n+.5)
  B=np.column_stack([eval_hermite(k,np.sqrt(w)*x)*np.exp(-w*x*x/2) for k in range(4)]);B=np.linalg.qr(B)[0]
  comm=np.linalg.norm((Q@P-P@Q-1j*np.eye(d))@B,2)
  # Real fractional phase versus modular inverse-8 Clifford kick, same physical coefficient w=1 for test.
  psi=np.exp(-x*x/2);psi=psi/np.linalg.norm(psi);dt=1/8
  real=np.exp(-1j*dt*x*x/2)*psi
  mod=np.exp(-2j*np.pi*(pow(16,-1,d)*j*j % d)/d)*psi
  fidelity=float(abs(np.vdot(real,mod))**2)
  # Real split propagation ground-state fidelity after one period, against exact oscillator evolution.
  steps=64;s=2*np.pi/(w*steps);u=np.exp(-1j*s*w*w*x*x/4);v=np.exp(-1j*s*x*x/2)
  z=V[:,0].copy()
  for _ in range(steps):z=u*(F.conj().T@(v*(F@(u*z))))
  rows.append(dict(d=d,qutrits=int(round(np.log(d)/np.log(3))),omega=w,max_relative_spectral_error=float(np.max(abs(ev-analytic)/analytic)),low_state_CCR_residual=float(comm),fractional_modular_kick_fidelity=fidelity,split_period_ground_fidelity=float(abs(np.vdot(V[:,0],z))**2)))
print('RESULT '+json.dumps(dict(rows=rows,scope='Cyclic d=3^m oscillator digitization in complex Hilbert space. Low oscillator spectra/CCR, real fractional phases vs modular Clifford phases. No local spatial tensor constraint preservation, no many-body continuum limit.')),flush=True)
