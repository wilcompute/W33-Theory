"""Exact chain-automorphism metric Ward directions and finite-stencil nonlinear closure obstruction."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
import numpy as np,json
from scipy.linalg import expm,eigh,eigvalsh
from pathlib import Path
root=Path(__file__).resolve().parents[1]
C=[]
for k in range(4):
    a=np.zeros((16,16))
    for m in range(16):
        if not(m>>k&1):a[m|(1<<k),m]=(-1)**((m&((1<<k)-1)).bit_count())
    C.append(a)
rows=[];brackets=[]
for N in [4,8,16,32]:
    S=np.roll(np.eye(N),-1,axis=1);D=N*(S-np.eye(N));x=np.arange(N)/N
    f=np.sin(2*np.pi*x);g=np.cos(2*np.pi*x)
    Lf=np.diag(f)@D;Lg=np.diag(g)@D;B=Lf@Lg-Lg@Lf
    # Exact second-neighbor coefficient cannot occur in any vector field fD.
    two=float(max(abs(B[np.arange(N),(np.arange(N)-2)%N])))
    # fit arbitrary coefficients per site to first-order stencil
    coeff=np.sum(B*D,axis=1)/np.sum(D*D,axis=1)
    resid=float(np.linalg.norm(B-coeff[:,None]*D,2))
    # Low-mode continuum bracket convergence with forward derivative orientation negative.
    u=np.exp(2j*np.pi*x);target=-2*np.pi*D@u
    # D approximates -d/dx; f Dg-g Df = +2pi. Hence [fD,gD] approximates +2pi D.
    target=2*np.pi*D@u
    err=float(np.linalg.norm(B@u-target)/np.linalg.norm(target))
    brackets.append(dict(N=N,second_neighbor=two,nearest_fit_residual=resid,low_mode_relative_error=err))
    for k in ([(0,0,0),(1,0,1)] if N<=8 else []):
        z=N*np.expm1(2j*np.pi*np.array(k)/N);d=np.kron(D,C[2])+np.kron(np.eye(N),sum(z[i]*C[a] for i,a in enumerate([0,1,3])))
        assert np.linalg.norm(d@d,ord=np.inf)<1e-9
        H0=d+d.conj().T;E0=eigvalsh(H0)
        for axis in [0,2,3]:
            i=np.kron(np.diag(f),C[axis].T);L=d@i+i@d
            assert np.linalg.norm(d@L-L@d,ord=np.inf)<1e-8
            # eps scales so exp remains numerically conditioned for refined high momentum.
            eps=.02;F=expm(eps*L);M=F.conj().T@F;e,U=eigh(M)
            W=(U*np.sqrt(e))@U.conj().T;Wi=(U/np.sqrt(e))@U.conj().T
            Q=F@Wi;d1=W@d@Wi;H=d1+d1.conj().T
            iso=float(np.max(abs(H-Q.conj().T@H0@Q)));spec=float(max(abs(eigvalsh(H)-E0)))
            massdot=L+L.conj().T;off=massdot.copy()
            for a in range(N):off[16*a:16*(a+1),16*a:16*(a+1)]=0
            row=dict(N=N,k=k,axis=axis,commutator=float(np.linalg.norm(d@L-L@d,ord=np.inf)),isometry_residual=iso,spectral_residual=spec,metric_tangent_offsite_fraction=float(np.linalg.norm(off)/max(np.linalg.norm(massdot),1e-15)),condition=float(max(e)/min(e)))
            rows.append(row)
    print(N,brackets[-1],max((x['spectral_residual'] for x in rows if x['N']==N),default=None),flush=True)
out=dict(rows=rows,brackets=brackets,scope='Exact discrete Cartan homotopy L=d i+i d, F=exp(eps L) commutes with d; pullback positive cochain masses F†F gives exact isospectral gauge orbit. This is a chain automorphism, not yet a physical metric chart or full GR gauge group. Nearest-neighbor vector-field generator closure fails at finite mesh; low-mode convergence tested. Cubical Fourier blocks, no native metric derivation.')
(root/'data/toe_20261201d_chain_metric_Ward.json').write_text(json.dumps(out,indent=2)+'\n')
