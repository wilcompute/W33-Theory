"""Test translation-invariant Higgs textures and frequency mixing against Pass 13021."""
import numpy as np,sys,json
from pathlib import Path
sys.path.insert(0,str(Path('../../analysis').resolve()))
from toe_pass13021_flux import modes,overlap
def run():
    P,X,Y=modes()
    I=np.eye(3)
    def split(f):
        M=overlap(P,f)
        return float(abs(M-I*np.trace(M)/3).max())
    err=[]
    for n in range(-6,7):
        for j in range(-6,7):
            M=overlap(P,np.exp(2j*np.pi*(n*X+j*Y)))
            pred=np.exp(-np.pi*(n*n+j*j)/6+1j*np.pi*n*j/3)*np.diag(np.exp(-2j*np.pi*j*np.arange(3)/3))@np.roll(I,n,axis=0)
            err.append(float(abs(M-pred).max()))
    assert max(err)<1e-12
    f=1+.45*np.cos(6*np.pi*X)+.45*np.cos(6*np.pi*Y)
    assert split(f)<1e-12 and split(f**4)<1e-12
    A=np.cos(8*np.pi*X)
    rows=[]
    for e in [0,.0001,.001,.01,.45]:
        r=1+e*np.cos(6*np.pi*X)
        rows.append(dict(e=e,higgs=split(r),arrow=split(A*r),ratio=split(A*r)/split(A)))
    periods=[]
    for h in [3,6,9,12]:
        r=1+.45*np.cos(2*np.pi*h*X)
        periods.append(dict(h=h,universal=split(r),arrow_ratio=split(A*r)/split(A)))
    return dict(periods=periods,max_error=max(err),protected=split(f),quartic=split(f**4),control=split(1+.45*np.cos(2*np.pi*X)),mix=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))