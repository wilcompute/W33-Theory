"""Native W33 overlap mass crossing: isolated five-dimensional Clifford charge."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import json,numpy as np
from pathlib import Path
from scipy.linalg import eigvalsh,svdvals
from w33_pass11977_native_overlap import kernel,clifford
R=Path(__file__).resolve().parent.parent
gamma,g5=clifford()
G=[1j*g5@g for g in gamma]+[-g5]
assert max(np.max(abs(a@b+b@a-2*(i==j)*np.eye(4))) for i,a in enumerate(G) for j,b in enumerate(G))<1e-12
prod=G[0]@G[1]@G[2]@G[3]@G[4]
assert abs(abs(np.trace(prod))-4)<1e-12
P=np.kron(np.eye(4),np.ones((80,1))/np.sqrt(80))
Q,_=kernel([0,0,0],0,m0=0);e=eigvalsh(Q);nz=np.sort(abs(e))
assert max(nz[:4])<1e-10 and nz[4]>1
def Qv(a):
    return kernel(a[:3],a[3],m0=a[4])[0]
h=1e-5;der=[]
for i in range(5):
    p=np.eye(5)[i]*h;D=P.conj().T@(Qv(p)-Qv(-p))@P/(2*h)
    der.append(float(np.max(abs(D-G[i]))))
assert max(der)<1e-7
# Bound near degeneracy via Schur complement in exact constant-spinor subspace.
U,s,_=np.linalg.svd(P,full_matrices=True);V=U[:,4:]
rng=np.random.default_rng(20261201);rows=[]
for rad in [.01,.005,.001]:
    for k in range(6):
        a=rng.normal(size=5);a*=rad/np.linalg.norm(a);Q=Qv(a)
        A=P.conj().T@Q@P;B=P.conj().T@Q@V;C=V.conj().T@Q@V
        eff=A-B@np.linalg.solve(C,B.conj().T);ideal=sum(x*g for x,g in zip(a,G))
        er=float(np.linalg.norm(eff-ideal,2));gap=float(min(svdvals(eff)))
        rows.append(dict(radius=rad,error=er,relative=er/rad,gap=gap))
        assert gap>0 and er<rad
out=dict(heavy_gap=float(nz[4]),clifford_product_trace=[float(np.trace(prod).real),float(np.trace(prod).imag)],derivative_errors=der,rows=rows)
print(json.dumps(out),flush=True)
(R/'data'/'toe_20261201_native_overlap_yang_charge.json').write_text(json.dumps(out,indent=2)+'\n')
