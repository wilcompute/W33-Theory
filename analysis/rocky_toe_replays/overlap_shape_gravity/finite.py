"""Finite position registers, direct normalized overlaps with no determinant formula in the measurement."""
import numpy as np,json
def matrix(p,q):
    return np.array([[np.exp(p),np.exp(p)*q],[np.exp(p)*q,np.exp(-p)+np.exp(p)*q*q]])
def experiment():
    rows=[]
    for d in (3,9,27,81,243,729):
        a=(np.arange(d)-(d-1)/2)*np.sqrt(np.pi/d)
        x,y=a[:,None],a[None,:]
        def psi(h):
            m=matrix(.48+.35*h,.36-.62*h)
            f=np.exp(-.5*(m[0,0]*x*x+2*m[0,1]*x*y+m[1,1]*y*y))
            return f/np.linalg.norm(f)
        h=.001
        observed=4*np.linalg.norm((psi(h)-psi(-h))/(2*h))**2
        predicted=.35**2+np.exp(.96)*.62**2
        rows.append([d,observed,abs(observed-predicted)])
    assert rows[-1][-1]<1e-6 and rows[0][-1]>.01
    return rows
if __name__=='__main__': print(json.dumps(experiment(),indent=2))
