"""Positive local correction for the massive connection determinant."""
from itertools import combinations
import numpy as np

def operator(m,W,U):
    return np.diag(m+W.sum(1))-W*U

def insert(m,W,U,nodes,b,pivot=1.,phase=None):
    b=np.array(b)
    assert np.all(b>0) and np.isclose(b.sum(),1.)
    g=pivot*b/2
    mnew=np.r_[m,pivot/2]
    mnew[nodes]-=g/2
    w=np.pad(W,((0,1),(0,1)))
    u=np.pad(U.astype(complex),((0,1),(0,1)),constant_values=1)
    for a,i in enumerate(nodes):
        w[i,-1]=w[-1,i]=g[a]
        if phase is not None:
            u[i,-1]=phase[a]
            u[-1,i]=phase[a].conjugate()
        for j in range(a):
            v=nodes[j]
            w[i,v]-=g[a]*g[j]/pivot
            w[v,i]=w[i,v]
    assert mnew.min()>0 and w.min()>=0
    return mnew,w,u

def logdet(A):
    return np.linalg.slogdet(A)[1]

def eliminate(A):
    return A[:-1,:-1]-A[:-1,-1:]@A[-1:,:-1]/A[-1,-1]

def test():
    W=.4*(np.ones((4,4))-np.eye(4))
    m=np.ones(4)
    U=np.ones((4,4))
    A=operator(m,W,U)
    residual=[]
    for b in [[.25]*4,[.7,.1,.1,.1],[.05,.25,.3,.4]]:
        args=insert(m,W,U,[0,1,2,3],b,.85)
        B=operator(*args)
        inner=insert(*args,[0,1,2,4],[.25]*4,.2)
        C=operator(*inner)
        assert np.all(inner[1]<=inner[0][:,None]+1e-12)
        residual.append([float(np.linalg.norm(eliminate(eliminate(C))-A)),
                         float(logdet(C)-logdet(A)-np.log(.85*.2))])
    assert np.max(np.abs(residual))<1e-12
    def action(theta):
        args=insert(m,W,U,[0,1,2,3],[.25]*4,1.,np.exp(1j*np.array([theta,0,0,0])))
        return float(logdet(operator(*args))-logdet(A))
    h=.001
    assert abs(action(h)-action(-h))<1e-14 and action(h)>0
    twisted=action(2*np.pi/3)
    assert np.isclose(action(-2*np.pi/3),twisted)
    return dict(nested=residual,quadratic=action(h)/h**2,ternary=twisted)

if __name__=='__main__':
    print(test())
