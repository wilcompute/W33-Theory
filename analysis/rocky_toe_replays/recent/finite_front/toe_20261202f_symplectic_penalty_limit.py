import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json
from scipy.linalg import eigvals
# TT basis for two prepotentials, each two polarizations.
# Real mode pair for Fourier Cotton represented by Hermitian helicity diagonal, symplectic skew.
J=np.array([[0.,1.],[-1.,0.]])
D=np.diag([1.,-1.])
O=np.kron(J,D)
rows=[]
for lam in [1.,100.,10000.]:
 for q in [.0001,.001,.01,.1,1.,2.]:
  Om=q**3*O;K=q**4*np.eye(4)
  # H=lam/2 ||p+Om z/2||^2 + 1/2 z^T K z.
  B=np.block([[K+lam*Om.T@Om/4,lam*Om.T/2],[lam*Om/2,lam*np.eye(4)]])
  Jc=np.block([[np.zeros((4,4)),np.eye(4)],[-np.eye(4),np.zeros((4,4))]])
  ev=eigvals(Jc@B)
  pos=np.sort(ev.imag[ev.imag>0])
  # numerically stable low branch formula.
  hi=np.sqrt(lam*q**4+(lam*q**3/2)**2)+lam*q**3/2
  lo=lam*q**4/hi
  ref=np.array([lo,lo,hi,hi])
  assert np.max(abs(pos-ref)/ref)<1e-5
  rows.append(dict(lam=lam,q=q,low=float(lo),high=float(hi),low_over_q=float(lo/q),high_over_q=float(hi/q),relative_numeric_res=float(np.max(abs(pos-ref)/ref))))
# Nonlocal 1/q^2 scaling gives two linear branches with finite speed ratio.
nonlocal_rows=[]
for L in [1.,100.,10000.]:
 for q in [.0001,.01,1.]:
  lam=L/q**2;hi=np.sqrt(lam*q**4+(lam*q**3/2)**2)+lam*q**3/2;lo=lam*q**4/hi
  nonlocal_rows.append(dict(L=L,q=q,low_speed=lo/q,high_speed=hi/q))
print('RESULT '+json.dumps(dict(rows=rows,nonlocal_rows=nonlocal_rows,scope='Positive canonical penalty embedding of supplied TT prepotential model. Fixed finite local penalty has four positive modes, all quadratic as q->0; constraint limit nonuniform. Momentum-dependent 1/q^2 penalty is nonlocal and not microscopic solution.')),flush=True)

