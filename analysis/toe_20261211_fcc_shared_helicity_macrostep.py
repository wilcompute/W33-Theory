"""Bonus: common helicity macrostep via SU2 representations of FCC walk.
Physical constraints momentum dependent; no local canonical interacting
Maxwell/Einstein dynamics or single-species claim."""
import numpy as np,itertools as it
from toe_20261211_fcc_palindromic_qca import U,T,sig
from scipy.linalg import null_space
I=np.eye(3)
S=[]
for i in range(3):
 for j in range(i,3):
  a=np.outer(I[i],I[j]);S.append(a if i==j else (a+a.T)/np.sqrt(2))
S=np.array(S)
def rot(u):return np.array([[np.trace(a@u@b@u.conj().T).real/2 for b in sig] for a in sig])
rng=np.random.default_rng(12882)
for k in rng.uniform(-.3,.3,(50,3)):
 u=U(k);p=np.array([(.5j*np.trace(a@u)).real for a in sig]);th=np.arccos(np.clip(np.trace(u).real/2,-1,1))
 if np.linalg.norm(p)<1e-9:continue
 # spinor evolves with U^4, vector with Ad(U^2), tensor with Ad(U).
 # all share +/-4 theta on transverse or TT components.
 R=rot(u);R2=R@R
 assert np.allclose(R@p,p) and np.allclose(R.T@R,I)
 q=null_space(p[None,:]);v=q.T@R2@q
 C=np.array([[(a@p)[i] for a in S] for i in range(3)]+[[np.trace(a) for a in S]])
 Q=null_space(C);assert Q.shape==(6,2)
 M=np.array([[np.sum(a*(R@b@R.T)) for b in S] for a in S]);W=Q.T@M@Q
 ev=np.sort_complex(np.exp(1j*np.array([-4,4])*th))
 for A in [np.linalg.matrix_power(u,4),v,W]:
  assert np.allclose([np.trace(A),np.linalg.det(A)],[sum(ev),np.prod(ev)])
 assert np.allclose(M@Q,Q@W)
 # scalar second-order recurrence with trace of U^4 as coefficient:
 # roots same, positive conserved energy for |cos4theta|<1.
 c=np.trace(np.linalg.matrix_power(u,4)).real/2;A=np.array([[2*c,-1],[1,0]])
 assert np.allclose(np.sort_complex(np.linalg.eigvals(A)),ev)
 G=np.array([[1,-c],[-c,1]])
 assert np.allclose(A.T@G@A,G)
print('50 momenta: spinor U^4, transverse Ad(U)^2, TT Sym² Ad(U), scalar recurrence share exact +/-4theta phases')
# All parent matrices are Laurent polynomial in U and U*, axis p
# is likewise polynomial. Macrostep 4T. Constraint projector nonlocal;
# p=0 at U=+/-I and scalar energy degenerates at cos4theta=+/-1.
print('PASS common free helicity macrostep with explicit exceptional points; no full QCA physical reduction')
