"""Second variation of the actual unitary walk, without a continuum curvature input."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import numpy as np,json
from scipy.special import exprel
from cone import coin,X
def adj(A):return A.conj().swapaxes(-1,-2)
def norm(A):return (abs(A)**2).sum((-2,-1))/4
def calc(N,t,batch=8192,q=(1,0,0),tangent=None,phase=None):
    h=2*np.pi/N
    a,b=1/np.sqrt(3),np.sqrt(2/3)
    C=coin([a*a,b*b/2,b*b/2])
    T=coin([b*b,a*a/2,a*a/2])
    T[X[:,0,None]==X[:,0]]*=-1
    if tangent is not None:
        T=sum(r*coin(row) for r,row in zip(tangent,np.eye(3)))
    assert np.allclose(C@T+T@C,0) and np.allclose(T@T,np.eye(4))
    if phase is not None:
        Q=np.diag(X[:,phase])
        T=T+1j*(Q@C-C@Q)
    # one periodic valley. Sign shifts by pi are equivalent to a scalar sign per step.
    v=np.arange(-N//4,N//4)
    if N>192:v=v[t*np.sin(np.maximum(abs(v)-1,0)*h)**2/(3*h*h)<42]
    idx=np.stack(np.meshgrid(v,v,v,indexing='ij'),-1).reshape(-1,3)
    if N>192:idx=idx[t*np.sin(np.maximum(abs(idx)-1,0)*h)**2@np.ones(3)/(3*h*h)<42]
    z=0
    res=np.zeros(2 if phase is None else 3)
    for start in range(0,len(idx),batch):
        k=idx[start:start+batch]*h
        def base(k):
            D=np.exp(-1j*k@X.T)
            U=D[:,:,None]*C
            H=(adj(U)-U)/(2j*h)
            e=(np.sin(k)**2).mean(1)/h**2
            return D,H,e
        D,H,e=base(k)
        w=np.exp(-t*e)
        z+=sum(w)
        for j in ([0,1] if phase is None else [0,1,-1]):
            E,K,f=base(k+j*h*np.array(q))
            H1=(T*D.conj()[:,None,:]-E[:,:,None]*T)/(4j*h)
            L1=K@H1+H1@H
            R=np.exp(-t*np.minimum(e,f))*exprel(-t*abs(e-f))
            # +/- mode contributions equal by reflection after summing all momenta
            res[j]+=np.sum(-t*w*(2*norm(H1)-e/2)+t*t*R*norm(L1))
    if phase is not None:
        # Only the subtracted result is used. The diagonal second derivative
        # of C has the same average for varying and frozen perturbations.
        return float(((res[1]+res[2])/2-res[0])/(z*t))
    return [N,t,*(res/z).tolist(),float((res[1]-res[0])/(z*t))]
if __name__=='__main__':
    out=[]
    for t in [.2,.1]:
        for n in [24,48,96,192,2048]:
            row=calc(n,t)
            print(row,flush=True);out.append(row)
    assert abs(out[-1][4]+1/72)<.0005 and abs(out[-1][2]-1.5)<.002
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
