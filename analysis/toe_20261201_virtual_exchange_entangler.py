"""Two-block virtual exchange entangler in the full 462-dimensional SU3 singlet sector."""
import os
os.environ['OPENBLAS_NUM_THREADS']='4'
os.environ['OMP_NUM_THREADS']='4'
from pathlib import Path
import numpy as np,json
from scipy.linalg import eigh
R=Path(__file__).resolve().parent.parent
f=R/'analysis'/'toe_20261201_native_vm_compiler.py'
exec(compile(f.read_text().split('out=[]\nfor n in [6,9,12,15]')[0],str(f),'exec'))
S=Sector((4,4,4));B=Sector((2,2,2));n=len(S.ts);assert n==462
ix=np.array([S.idx[a+b] for a in B.ts for b in B.ts]);assert len(set(ix))==25
I=np.eye(n);sw=[]
for j in range(11):sw.append(S.d[j,:,None]*I+S.o[j,:,None]*I[S.p[j]])
def trans(i,j):
    W=I
    for k in list(range(i,j))+list(reversed(range(i,j-1))):
        W=S.d[k,:,None]*W+S.o[k,:,None]*W[S.p[k]]
    return W
A=trans(0,1)[np.ix_(ix,ix)];D=trans(6,7)[np.ix_(ix,ix)];P=I[:,ix];V=trans(0,6)+trans(1,7)
assert np.max(abs(P.T@V@P-2*np.eye(25)/3))<1e-12
# total singlet enforces conjugate block irreps; energy 2 Casimir / 3, hence adjoint pair costs 2.
H0=[]
for t in S.ts:
    a,b,c=[t[:6].count(k) for k in range(3)];p=a-b;q=b-c
    H0.append(2*(p*p+q*q+p*q+3*p+3*q)/9)
H0=np.array(H0);assert sum(H0==0)==25
W=V@P-P@(P.T@V@P);assert np.linalg.norm(W[abs(H0-2)>1e-10])<1e-12
r=np.divide(1,H0,out=np.zeros(n),where=H0>0)
eff=-W.T@(r[:,None]*W)
formula=-8*np.eye(25)/9-(A-np.eye(25)/3)@(D-np.eye(25)/3)/8
err=float(np.max(abs(eff-formula)));assert err<1e-12
e,U=eigh(eff);rows=[]
for h in [.1,.05,.025,.01]:
    Q=np.diag(H0)-h*V
    vals,U=eigh(Q);low=vals[:25];compare=np.sort(-2*h/3+h*h*e)
    # remove scalar phase -2h/3 for comparison with entangling propagator over t~1/h².
    t=2*np.pi/h**2
    actual=(P.T@U*np.exp(-1j*(vals+2*h/3)*t))@(U.T@P)
    target=(np.eye(25,dtype=complex))
    z,B0=eigh(eff);target=(B0*np.exp(-1j*z*h*h*t))@B0.T
    row=dict(h=h,energy_error_over_h2=float(max(abs(low-compare))/h**2),leakage=float(np.linalg.norm(np.eye(25)-actual.conj().T@actual,2)),gate_error=float(np.linalg.norm(actual-target,2)),time=t)
    rows.append(row);print(json.dumps(row),flush=True)
out=dict(full_total_singlet=n,block_code_dimension=25,second_order_error=err,internal_swap_eigenvalues=np.linalg.eigvalsh(A).tolist(),rows=rows,scope='Two physical cross-block exchanges plus collective Casimir penalty produce nontrivial second-order entangler. On separate singlet blocks projection of first-order cross exchange is scalar. Exact full global singlet numerical dynamics, not native spatial routing, fault tolerance, SUM pulse sequence or energy benchmark.')
(R/'data'/'toe_20261201_virtual_exchange_entangler.json').write_text(json.dumps(out,indent=2)+'\n')
