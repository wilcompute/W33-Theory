"""Native collision FCC normalization for inverse Laplacian at large distances."""
from pathlib import Path
import numpy as np, math,json
from spatial import X,edges
HERE=Path(__file__).resolve().parent
def main():
    E=np.array([X[i]-X[j]for i,j in edges],int)
    B=np.array([[0,2,2],[2,0,2],[2,2,0]],int)
    assert round(abs(np.linalg.det(B)))==16
    assert np.array_equal(E.T@E,16*np.eye(3,dtype=int))
    C=np.rint(E@np.linalg.inv(B)).astype(int);assert np.array_equal(C@B,E)
    rows=[]
    for L in (64,128,192):
        q=2*np.pi*np.arange(L)/L
        a,b,c=np.meshgrid(q,q,q,indexing='ij',sparse=True)
        denom=sum(2*(1-np.cos(d[0]*a+d[1]*b+d[2]*c))for d in C)
        denom[0,0,0]=1
        F=1/denom;F[0,0,0]=0
        G=np.fft.ifftn(F).real
        # Torus Green difference cancels its leading additive finite-volume
        # constant. For continuum G=1/(4 pi r), ratio is 1.
        vals=[]
        for d in (np.array([1,0,0]),np.array([1,1,1]),np.array([1,-1,0])):
            for m in (2,4,6,8):
                x=m*d;y=2*x;r=float(np.linalg.norm(x@B))
                v=8*np.pi*r*(G[tuple(x%L)]-G[tuple(y%L)])
                vals.append(dict(direction=d.tolist(),step=m,r=r,normalized_difference=float(v)))
        rows.append(dict(L=L,controls=vals))
        if L==192:assert max(abs(v['normalized_difference']-1)for v in vals if v['step']==4)<.06
    out=dict(native_lattice_basis=B.tolist(),covolume=16,metric_second_moment=(E.T@E).tolist(),
             unnormalized_laplacian_symbol='2 sum_e (1−cos(d_e.k))=16|k|²+O(k⁴)',
             physical_Fourier_measure='16/(2π)^3 d³k',continuum_Green_coefficient='1/(4π|x|)',
             grids=rows,scope='static inverse Laplacian normalization in supplied native displacement units; actual gravitational coefficient and dynamics not derived')
    (HERE/'fcc_green.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS FCC inverse Laplacian normalization determinant cancels metric factor')
if __name__=='__main__':main()
