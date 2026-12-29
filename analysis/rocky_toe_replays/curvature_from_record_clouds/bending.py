"""A metric-invisible variation tests the relative signs of the two extrinsic energies."""
import numpy as np,json
from record_bracket import records,geometry,grad,E,ij
def check(n):
    y=records(n,.065)
    g,R,L=geometry(y,True)
    inv=np.linalg.inv(g)
    T=grad(y).reshape(n,n,n,3,18)
    u=np.zeros((n,n,n,6,6,3))
    for i in range(6):u[...,i,i,:]=y[...,i,:]
    A=np.concatenate([u.reshape(n,n,n,6,18),T,L],axis=3)
    e=np.zeros(18);e[0]=1
    Z=e-(A.swapaxes(-1,-2)@np.linalg.solve(A@A.swapaxes(-1,-2),A[...,:1]))[...,0]
    def parts(Y):
        t=grad(Y)
        G=E('...ika,...jka->...ij',t,t)
        I=np.linalg.inv(G)
        H=grad(t)
        trace=E('...ij,...ijka->...ka',I,H)
        proj=E('...ka,...ika->...i',trace,t)
        first=E('...ka,...ka->...',trace,trace)-E('...i,...ij,...j->...',proj,I,proj)
        return G,first,first+geometry(Y)/np.sqrt(np.linalg.det(G))
    eps=1e-16
    dg,dU,dV=[r.imag/eps for r in parts(y+1j*eps*Z.reshape(y.shape))]
    return dict(n=n,metric=max(abs(dg.ravel())),U=float(abs(dU).max()),V=float(abs(dV).max()),
                difference=float(abs(dU-dV).max()),ratio=float(np.sum(dU*dV)/np.sum(dV*dV)))
if __name__=='__main__':print(json.dumps([check(n) for n in (7,11,15,19,23)],indent=2))
