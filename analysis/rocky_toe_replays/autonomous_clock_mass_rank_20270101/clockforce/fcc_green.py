"""Newton coefficient on the actual intrinsic scaled FCC displacement lattice."""
from itertools import combinations
from pathlib import Path
import numpy as np
import json
def main():
    X=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],int)
    ds=np.array([X[i]-X[j]for i,j in combinations(range(4),2)])
    B=ds[:3].T;det=round(abs(np.linalg.det(B)));assert det==16
    coord=np.rint(np.linalg.solve(B,ds.T)).astype(int).T
    assert np.array_equal(coord@B.T,ds)
    Q=ds.T@ds;assert np.array_equal(Q,16*np.eye(3,dtype=int))
    # Graph Laplacian on primitive cell coordinates; normalized inverse Fourier measure
    # in physical momentum has Jacobian |det B| exactly canceling leading symbol 16|k|².
    rows=[]
    for L in (16,32,64,128):
        q=2*np.pi*np.arange(L)/L;x=q[:,None,None];y=q[None,:,None];z=q[None,None,:]
        den=np.zeros((L,L,L))
        for a,b,c in coord:den+=2*(1-np.cos(a*x+b*y+c*z))
        assert np.sum(den<1e-12)==1
        den[0,0,0]=np.inf
        G=np.fft.ifftn(1/den).real
        # Check graph Green equation directly, mass source minus uniform background.
        rhs=-np.ones_like(G)/L**3;rhs[0,0,0]+=1
        LG=12*G.copy()
        for d in coord:LG-=np.roll(G,tuple(d),axis=(0,1,2))+np.roll(G,tuple(-d),axis=(0,1,2))
        err=float(np.max(abs(LG-rhs)));assert err<1e-11
        step=float(np.linalg.norm(B[:,0]))
        force=[]
        for l in (1,2,4,8,12,16):
            if l+1>=L//2:continue
            r=l*step;rr=(l+1)*step
            normalized=4*np.pi*r*rr/(rr-r)*(G[l,0,0]-G[l+1,0,0])
            force.append(dict(step=l,r=r,coefficient=float(normalized)))
        rows.append(dict(L=L,vertices=L**3,source_residual=err,green_origin=float(G[0,0,0]),force=force))
    out=dict(displacements=ds.tolist(),primitive_basis=B.tolist(),integer_directions=coord.tolist(),covolume=det,second_moment=Q.tolist(),rows=rows,scope='Native FCC infinite-volume leading Green normalization conditional on host and unit weights; finite torus removes zero mode.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS FCC Green covariance and normalization',rows[-1]['force'])
if __name__=='__main__':main()
