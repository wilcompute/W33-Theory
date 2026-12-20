"""Conditional gauge localization and the singular bulk-floor limit."""
import numpy as np,json
from scipy.linalg import eigh_tridiagonal

def run():
    # f=2|h|^2 on an aligned wall plus an optional uniform background.
    data=[]
    for R in [6,12,24,48]:
        h=.02
        x=np.arange(-R+h/2,R,h)
        w=1/np.cosh(x)**4
        for eps in (0,.001,.01,.1):
            f=w+eps
            face=2*f[1:]*f[:-1]/(f[1:]+f[:-1])
            diag=(np.r_[0,face]+np.r_[face,0])/(h*h*f)
            off=-face/(h*h*np.sqrt(f[1:]*f[:-1]))
            E,U=eigh_tridiagonal(diag,off,select='i',select_range=(0,3))
            assert abs(E[0])<1e-8
            zero=np.sqrt(f/f.sum())
            assert abs(U[:,0]@zero)>1-1e-8
            if not eps:
                assert abs(E[1]-3)<.005
                assert np.allclose(diag*zero+np.r_[off*zero[1:],0]+np.r_[0,off*zero[:-1]],0,atol=1e-9)
            norm=h*f.sum()
            assert abs(norm-(4/3+2*R*eps))<1e-8
            profile=np.full_like(f,1/np.sqrt(norm))
            g3=h*sum(f*profile**3)
            g4=h*sum(f*profile**4)
            assert abs(g3**2-g4)<1e-10
            data.append(dict(radius=R,floor=eps,first=float(E[1]),second=float(E[2]),coupling_square=float(g4)))
    return dict(boxes=data)
if __name__=='__main__':print(json.dumps(run(),indent=2))