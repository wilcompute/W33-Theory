"""Gauge-constrained one-square complete electric tower and weak field limit."""
import numpy as np, json
from scipy.linalg import eigh_tridiagonal
from pathlib import Path
P=Path(__file__).parent

def solve(N,eps,K,levels=3):
    n=np.arange(1,N+1,dtype=float)
    return eigh_tridiagonal(4*eps*(n*n-1)+K,np.full(N-1,-K/2),select='i',select_range=(0,levels-1))

if __name__=='__main__':
    rows=[]
    for ratio in (10.,100.,1e3,1e4,1e5,1e6):
        eps=1.; K=ratio; scale=(K/eps)**.25; ss=np.sqrt(2*eps*K)
        refN=max(64,int(np.ceil(12*scale)))
        ref,v=solve(refN,eps,K)
        for mult in (.5,1,2,4,8):
            N=max(3,int(np.ceil(mult*scale)));ev,V=solve(N,eps,K)
            # residual of cutoff eigenvectors in larger exact tower comes only from final boundary
            residual=K/2*np.abs(V[-1,:]);
            assert np.all(ev>=ref-1e-6)
            rows.append(dict(ratio=ratio,N=N,multiple=mult,scaled_energies=((ev+4*eps)/ss).tolist(),reference_scaled=((ref+4*eps)/ss).tolist(),gap_scaled=float((ev[1]-ev[0])/ss),relative_ground_error=float((ev[0]-ref[0])/ref[0]),residual_over_scale=(residual/ss).tolist(),potential_lower=float(K*(1-np.cos(np.pi/(N+1)))/ss)))
    data=dict(rows=rows,oscillator_levels=[3,7,11],oscillator_gap=4)
    (P/'continuum.json').write_text(json.dumps(data,indent=2)+'\n');print(rows[-5:])
