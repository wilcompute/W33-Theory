"""Four-dimensional metric-weighted cubical de Rham heat Hessian, TT and fixed-volume conformal modes."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np,json
from pathlib import Path
from scipy.linalg import eigvalsh
root=Path(__file__).resolve().parents[1]
I=np.eye(16);create=[]
for k in range(4):
    a=np.zeros((16,16))
    for m in range(16):
        if not(m>>k&1):a[m|(1<<k),m]=(-1)**((m&((1<<k)-1)).bit_count())
    create.append(a)
C=np.array(create);deg=np.array([m.bit_count() for m in range(16)])
T=[.004,.008,.016,.032]
def adj(x):return x.conj().swapaxes(-1,-2)
def inner(a,b):return np.sum((a.conj()*b).real,axis=(-1,-2))
def calc(N,kind):
    ds=2*N*np.pi*np.arange(N)/(2*np.pi*N) # index only
    z=N*np.expm1(2j*np.pi*np.arange(N)/N)
    pp=np.array(list(np.ndindex(N,N,N)))
    s0=np.zeros(16)
    if kind=='TT':s0=-np.array([(m&1)-((m>>1)&1) for m in range(16)])
    else:s0=2-deg
    K=np.diag(s0/2);K2=K@K;Kc=np.diag(-2*s0) if kind=='conformal' else np.zeros((16,16))
    out=np.zeros(len(T));flat=np.zeros(len(T));cross=0.
    for start in range(0,len(pp),256):
        q=pp[start:start+256];d0=np.einsum('bi,ijk->bjk',z[q],C[[0,1,3]])
        for a in range(N):
            da=d0+z[a]*C[2];Da=da+adj(da);la=(abs(z[q])**2).sum(1)+abs(z[a])**2
            dbs=[d0+z[(a+s)%N]*C[2] for s in [-1,1]]
            b2=2*K2@da+2*da@K2-2*sum(K@db@K for db in dbs)+Kc@da-da@Kc
            D2=b2+adj(b2);traceL2=2*inner(Da,D2)
            for s,db in zip([-1,1],dbs):
                Db=db+adj(db);lb=(abs(z[q])**2).sum(1)+abs(z[(a+s)%N])**2
                ba=K@db-da@K;ab=K@da-db@K;d1=ba+adj(ab)
                traceL2+=2*inner(d1,d1)
                L1=Da@d1+d1@Db;norm=inner(L1,L1)
                for i,t in enumerate(T):
                    diff=la-lb;fac=np.divide(-t*(np.exp(-t*la)-np.exp(-t*lb)),diff,out=t*t*np.exp(-t*la),where=abs(diff)>1e-10)
                    out[i]+=np.sum(fac*norm)
            for i,t in enumerate(T):
                out[i]-=t*np.sum(np.exp(-t*la)*traceL2);flat[i]+=16*np.exp(-t*la).sum()
    # normalized coefficient of epsilon² and then divide t*k²/12, continuum small-t predictions TT +1, conformal -3.
    result=[dict(t=t,flat=float(v),Hessian=float(h),normalized_curvature_ratio=float((4*np.pi*t)**2*h/(32*t*(2*np.pi)**2/12))) for t,v,h in zip(T,flat,out)]
    return dict(N=N,kind=kind,rows=result)
rows=[]
for N in [4,6,8,12,16]:
    for kind in ['TT','conformal']:
        r=calc(N,kind);rows.append(r);print(json.dumps(r),flush=True)
# finite-difference verification of trace Hessian on N=4; all transverse modes and z blocks, no analytic derivative.
N=4;z=N*np.expm1(2j*np.pi*np.arange(N)/N);eps=.002;times=np.array(T)
def trace(e,kind):
    co=np.cos(2*np.pi*np.arange(N)/N);c=np.log(np.exp(4*e*co).mean())/4 if kind=='conformal' else 0
    s0=-np.array([(m&1)-((m>>1)&1) for m in range(16)]) if kind=='TT' else 2-deg
    w=np.exp((e*co-c)[:,None]*s0[None,:]).ravel()
    E=np.zeros(len(T))
    for q in np.ndindex(N,N,N):
        A=np.zeros((N*16,N*16),complex);base=sum(z[i]*C[k] for i,k in zip(q,[0,1,3]))
        for j in range(N):
            a=slice(16*j,16*(j+1));b=slice(16*((j+1)%N),16*((j+1)%N+1))
            A[a,a]=base-N*C[2];A[a,b]+=N*C[2]
        assert np.max(abs(A@A))<1e-10
        B=w[:,None]*A/w[None,:];D=B+adj(B);ev=eigvalsh(D)**2;E+=np.exp(-times[:,None]*ev).sum(1)
    return E
checks=[]
for kind in ['TT','conformal']:
    h=(trace(eps,kind)+trace(-eps,kind)-2*trace(0,kind))/eps**2
    ref=np.array([x['Hessian'] for x in rows if x['N']==4 and x['kind']==kind][0]) if False else np.array([x['Hessian'] for x in next(r['rows'] for r in rows if r['N']==4 and r['kind']==kind)])
    err=float(max(abs(h-ref))/max(abs(ref)));assert err<1e-4
    checks.append(dict(kind=kind,relative_error=err))
out=dict(rows=rows,finite_difference=checks,scope='Actual 4D finite cubical incidence differential with positive diagonal form masses from supplied metric at cell bases; analytic heat-trace second variation under TT and volume-normalized conformal waves. Metric stencil and geometry supplied, not native W33 or interacting gravity. Fixed t finite-volume corrections and finite mesh UV effects; no claim of continuum coefficient at unresolved t.')
print(json.dumps(checks),flush=True)
(root/'data/toe_20261201c_metric_heat_Hessian.json').write_text(json.dumps(out,indent=2)+'\n')
