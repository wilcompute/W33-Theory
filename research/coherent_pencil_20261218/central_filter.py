"""Class spectra of all overlap shells and induced positive kernels."""
import numpy as np,json
from ruling_distance import lifts
def run():
    M,Y=lifts()
    R=(np.einsum('auix,bvjx->abuvij',Y,Y)**2).sum((2,3,4,5))//64
    t=M.trace(axis1=1,axis2=2);e=t.argmax()
    d=np.rint(np.linalg.det(M)).astype(int)
    h=(t*t+(M@M).trace(axis1=1,axis2=2))//2-1-t
    chars=np.array([t*0+1,d,h,t,t*d])
    assert np.array_equal(chars@chars.T,24*np.eye(5))
    scores=np.unique(R)
    raw=np.array([chars@(R[e]==k).astype(int) for k in scores])
    def spectrum(w):return (w@raw/chars[:,e]).tolist()
    band=[spectrum((scores*(8-scores)/16)**p) for p in range(1,9)]
    assert [int(np.argmax(row[1:])+1) for row in band]==[2,2]+[3]*6
    return dict(band=band,order=['1','sign','2','T','axial'],scores=scores.tolist(),numerators=raw.tolist(),
        linear=spectrum(scores),powers=[spectrum((scores/8)**p) for p in [2,3,4]],
        saturated=[spectrum(scores/(scores+x)) for x in [.01,.1,1,5,20,100]])
if __name__=='__main__':print(json.dumps(run(),indent=2))