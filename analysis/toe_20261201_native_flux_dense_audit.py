"""Direct dense native Wilson inertia check and magnetic holonomy controls."""
import os
os.environ['OPENBLAS_NUM_THREADS']='4'
os.environ['OMP_NUM_THREADS']='4'
from pathlib import Path
R=Path(__file__).resolve().parent.parent
f=R/'analysis'/'toe_20261201_native_realspace_flux_inertia.py'
exec(compile(f.read_text().split('rows=[]\nfor L,T,q,p,m')[0],str(f),'exec'))
def dense(L,T,q,p,m):
    H=np.kron(np.eye(L*T),base-np.kron(np.eye(80),m*g5)).astype(complex)
    for x in range(L):
        for t in range(T):
            a=(x*T+t)*320
            H[a:a+320,a:a+320]+=np.kron(np.eye(80),rt*g5)
            b=(x*T+(t+1)%T)*320
            B=np.kron(np.eye(80),g5@(-rt*np.eye(4)+gamma[3])/2)
            H[a:a+320,b:b+320]+=B;H[b:b+320,a:a+320]+=B.conj().T
            for e,(u,v) in enumerate(ed):
                V=volts[e]
                if not np.any(V):continue
                phase=np.exp(2j*np.pi*(q*x*V[1]/L-p*t*V[2]/T))
                aa=a+4*u;bb=(((x+V[0])%L)*T+t)*320+4*v
                D=phase*g5@(-r*np.eye(4)+sum(gamma[k]*J[e,k]/2 for k in range(3)))
                H[aa:aa+4,bb:bb+4]+=D;H[bb:bb+4,aa:aa+4]+=D.conj().T
    assert np.max(abs(H-H.conj().T))<1e-11
    ev=eigvalsh(H,check_finite=False,overwrite_a=True)
    schur=run(L,T,q,p,m);idx=int(sum(ev<0))-len(ev)//2
    assert idx==schur['index']
    return dict(L=L,T=T,q=q,p=p,m=m,dense_index=idx,dense_gap=float(min(abs(ev))),schur=schur)
rows=[]
for L,T,q,p,m in [(2,3,0,0,.5),(3,3,1,1,1.),(4,4,1,1,1.5)]:
    v=dense(L,T,q,p,m);rows.append(v);print(json.dumps(v),flush=True)
# Exact pullback holonomy: only deck chords carry flux. Each primitive
# x-y and z-t commutator has phase exp(2pi i q/L), exp(2pi i p/T).
# Products over the respective L and T magnetic plaquettes are unity.
(R/'data'/'toe_20261201_native_flux_dense_audit.json').write_text(json.dumps(rows,indent=2)+'\n')
