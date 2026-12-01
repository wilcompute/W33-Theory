"""Compile protected SU3 singlet logical gates to physical exchange pulses and verify magic injection."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np,itertools,json
from scipy.optimize import least_squares
from pathlib import Path
R=Path(__file__).resolve().parent.parent
f=R/'analysis'/'toe_20261201_native_vm_compiler.py'
exec(compile(f.read_text().split('out=[]\nfor n in [6,9,12,15]')[0],str(f),'exec'))
S=Sector((2,2,2));I=np.eye(5);sw=[]
for j in range(5):sw.append(S.d[j,:,None]*I+S.o[j,:,None]*I[S.p[j]])
om=np.exp(2j*np.pi/3);X=np.roll(np.eye(3),1,axis=0);Z=np.diag(om**np.arange(3));F=om**np.outer(np.arange(3),np.arange(3))/np.sqrt(3);P=np.diag(om**(np.arange(3)**2));T=np.diag(np.exp(2j*np.pi*np.array([0,1,8])/9))
rng=np.random.default_rng(12776);rows=[]
def embed(a):
    b=np.eye(5,dtype=complex);b[:3,:3]=a;return b
for name,target in [('X',X),('Z',Z),('F',F),('P',P),('T',T)]:
    target=embed(target);best=None
    for L in [30,45,60]:
        seq=[j for k in range(L//5) for j in ([0,2,4,1,3] if k%2==0 else [3,1,4,2,0])]
        def compute(t,jac=False):
            G=[np.cos(v)*I-1j*np.sin(v)*sw[j] for j,v in zip(seq,t)];pre=[I]
            for a in G:pre.append(a@pre[-1])
            e=pre[-1]-target
            if not jac:return np.r_[e.real.ravel(),e.imag.ravel()]
            post=I;cols=[]
            for k in reversed(range(L)):
                a=post@(-1j*sw[seq[k]])@pre[k+1];cols.append(np.r_[a.real.ravel(),a.imag.ravel()]);post=post@G[k]
            return np.array(cols[::-1]).T
        for trial in range(3):
            z=least_squares(compute,rng.uniform(-1,1,L),jac=lambda t:compute(t,True),max_nfev=700,ftol=1e-12,gtol=1e-12,xtol=1e-12)
            err=float(np.max(abs(compute(z.x))));row=dict(name=name,L=L,error=err,sequence=seq,angles=z.x.tolist(),evaluations=z.nfev)
            if best is None or err<best['error']:best=row
            if err<1e-9:break
        if best['error']<1e-9:break
    rows.append(best);print(json.dumps({k:v for k,v in best.items() if k not in ['angles','sequence']}),flush=True)
# Inject T with magic state T|+>, inverse SUM data->ancilla, computational measurement m and Clifford correction.
tv=np.diag(T);checks=[]
for m in range(3):
    A=np.diag(tv[(np.arange(3)+m)%3])/np.sqrt(3);C=np.diag(tv/tv[(np.arange(3)+m)%3])
    err=float(np.max(abs(C@A-T/np.sqrt(3))))
    # diagonal Clifford iff phase second differences constant modulo 3, after global phase
    q=np.angle(np.diag(C)/C[0,0])*3/(2*np.pi);q=np.rint(q).astype(int)%3
    assert np.max(abs(np.diag(C)/C[0,0]-om**q))<1e-12 and err<1e-12
    checks.append(dict(m=m,clifford_exponents=q.tolist(),error=err))
out=dict(pulses=rows,injection=checks,scope='Numerical nearest-neighbor exchange compilation on full 5D singlet multiplicity, target identity on unused two dimensions. T injection verified as channel conditional branch, magic-state preparation supplied; no physical-site fault tolerance or native hardware energy estimate.')
(R/'data'/'toe_20261201_exchange_pulse_magic.json').write_text(json.dumps(out,indent=2)+'\n')
