"""Actual spin-S Gauss-conserving ring ED on a two-square patch; checks harmonic limit."""
import json, numpy as np
from pathlib import Path
from itertools import product
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
# Two squares sharing one oriented edge, bipartite A-->B.
edges=[(0,3),(0,4),(1,4),(1,3),(1,5),(2,5),(2,4)]
loops=[[0,1,2,3],[2,4,5,6]]
C=np.zeros((7,2),int)
for s,lo in enumerate(loops):C[lo,s]=[1,-1,1,-1]
D=np.zeros((6,7),int)
for i,(a,b)in enumerate(edges):D[a,i]=1;D[b,i]=-1
assert not np.any(D@C)
E=2*np.diag(np.sum(C*C,axis=1))
freq=np.sqrt(2*np.linalg.eigvalsh(C.T@E@C))
target=np.sort([i*freq[0]+j*freq[1]for i in range(7)for j in range(7)])[:6]
def case(S):
    u=[z for z in product(range(-S,S+1),repeat=2)if np.max(abs(C@z))<=S]
    mapu={z:i for i,z in enumerate(u)};idx=[];jdx=[];data=[]
    for z in u:
        m=C@z
        for i in range(2):
            zz=list(z);zz[i]+=1;zz=tuple(zz)
            if zz not in mapu:continue
            x=C[:,i];sel=x!=0;d=x[sel];a=m[sel]
            amp=np.sqrt(S*(S+1)-a*(a+d))
            w=-float(np.prod(amp))/S**3
            idx.extend([mapu[z],mapu[zz]]);jdx.extend([mapu[zz],mapu[z]]);data.extend([w,w])
    H=coo_matrix((data,(idx,jdx)),shape=(len(u),len(u))).tocsr()
    rng=np.random.default_rng(1702)
    vals,vec=eigsh(H,k=6,which='SA',tol=1e-12,v0=rng.normal(size=len(u)));sort=np.argsort(vals);vals=vals[sort];vec=vec[:,sort]
    resid=np.linalg.norm(H@vec-vec*vals,axis=0).max()
    # Axial soft ladder: independent exact low modes of motif.
    gap=vals-vals[0];g=vec[:,0]
    # Orthogonal electric probe in independent loop coordinates, normalized.
    x=np.array(u,float);cov=x.T@(g[:,None]**2*x)/S
    Ehat=C.T@E@C
    # H=-sum d^2/dy²+1/2 y^T Ehat y; cov=1/2 sqrt(2/Ehat)
    w,Q=np.linalg.eigh(Ehat);expected=(Q*(1/np.sqrt(2*w)))@Q.T
    rows=dict(S=S,states=len(u),ground=float(vals[0]),centered_ground=float(vals[0]+4*S+8),gaps=gap.tolist(),target=target.tolist(),max_gap_error=float(np.max(abs(gap-target))),ritz=float(resid),covariance=cov.tolist(),covariance_error=float(np.linalg.norm(cov-expected)))
    assert resid<5e-7
    return rows
def main():
    rows=[case(S)for S in (3,5,8,12,20,40,64,96)]
    assert rows[-1]['max_gap_error']<rows[0]['max_gap_error']
    out=dict(frequencies=freq.tolist(),rows=rows,scope='Two adjacent unscaled square motifs, exact spin-S Hamiltonian at zero local flux count (not native 3/7 density); tests finite-volume semiclassical convergence, not a three-dimensional phase proof.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(freq, rows[-1])
if __name__=='__main__':main()
