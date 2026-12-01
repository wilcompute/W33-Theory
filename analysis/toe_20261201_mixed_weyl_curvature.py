"""Mixed SU2/U1 native overlap determinant curvature from analytic projector derivatives."""
import os
os.environ['OPENBLAS_NUM_THREADS']='4'
os.environ['OMP_NUM_THREADS']='4'
from pathlib import Path
import numpy as np,json
from scipy.linalg import eigh
from w33_pass11970_native_wilson_dirac import construction
from w33_pass11977_native_overlap import clifford
R=Path(__file__).resolve().parent.parent
ed,volts,J,*_=construction();g,g5=clifford();r=10.;rt=1.;m=1.5
sig=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
def rot(a,k):return np.cos(a)*np.eye(2)+1j*np.sin(a)*sig[k]
rng=np.random.default_rng(12776);angles=rng.normal(size=(240,3));phase=rng.normal(size=240);dphase=rng.normal(size=(2,240));dcolor=rng.normal(size=(2,240,3))
def run(q,dc,eps,kind):
    I=np.eye(dc);N=320*dc
    H=np.kron(np.eye(80),np.kron((40+1-m)*g5,I)).astype(complex);X=np.zeros_like(H);Y=np.zeros_like(H)
    for i in range(240):
        if i<160:
            x,y=ed[i];B=g5@(-r*np.eye(4)+sum(g[k]*J[i,k]/2 for k in range(3)))
        else:x=y=i-160;B=g5@(-rt*np.eye(4)+g[3])/2
        U=np.exp(1j*q*eps*phase[i])* (rot(eps*angles[i,0],0)@rot(eps*angles[i,1],1)@rot(eps*angles[i,2],2) if dc==2 else I)
        for k,A in enumerate([H,X,Y]):
            V=U
            if k:
                D=1j*q*dphase[k-1,i]*I
                if dc==2 and kind=='mixed':D+=1j*sum(c*t for c,t in zip(dcolor[k-1,i],sig))
                V=D@U
            b=np.kron(B,V);a=slice(4*dc*x,4*dc*(x+1));c=slice(4*dc*y,4*dc*(y+1));A[a,c]+=b;A[c,a]+=b.conj().T
    e,V=eigh(H,check_finite=False);gap=float(min(abs(e)));assert gap>1e-5
    P=V[:,e>0];M=V[:,e<0];den=e[e>0][None,:]-e[e<0][:,None]
    dx=(M.conj().T@X@P)/den;dy=(M.conj().T@Y@P)/den
    cur=2*np.imag(np.vdot(dx,dy))
    # uniform gap bound in arbitrary operator-norm balls and sign locality from polynomial approximation
    B=float(np.max(abs(e)));rho=(B-gap)/(B+gap)
    return dict(q=q,dc=dc,eps=eps,kind=kind,curvature=float(cur),gap=gap,norm=B,rank=P.shape[1],chebyshev_rho=rho)
# one left-handed generation, SU3 field set to identity, hypercharge 6Y
reps=[(1,2,3),(-4,1,3),(2,1,3),(-3,2,1),(6,1,1),(0,1,1)]
rows=[]
for eps in [.001,.003,.01,.03]:
    a=[dict(run(q,d,eps,'mixed'),multiplicity=n) for q,d,n in reps]
    total=sum(v['curvature']*v['multiplicity'] for v in a);individual=sum(abs(v['curvature']*v['multiplicity']) for v in a)
    row=dict(eps=eps,reps=a,total=total,absolute_sum=individual,ratio=abs(total)/individual)
    rows.append(row);print(json.dumps({k:v for k,v in row.items() if k!='reps'}),flush=True)
out=dict(rows=rows,anomalies=dict(U1=sum(q*d*n for q,d,n in reps),U1cube=sum(q**3*d*n for q,d,n in reps),SU2SU2U1=sum(q*n for q,d,n in reps if d==2)),scope='Analytic Berry curvature of actual native Weyl eigenspaces on supplied finite one-cell SU2 x U1 backgrounds, color SU3 identity. A nonzero sum at finite cutoff is not a continuum anomaly and needs a measure current; no global measure constructed.')
(R/'data'/'toe_20261201_mixed_weyl_curvature.json').write_text(json.dumps(out,indent=2)+'\n')
