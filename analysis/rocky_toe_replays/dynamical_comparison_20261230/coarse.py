"""Static homogenization: a microscopically common cone need not coarse-grain to one."""
import json, math
import numpy as np
from fractions import Fraction as F
import sympy as s
from scipy.sparse.linalg import LinearOperator,cg

I=s.eye(3); z=(0,0,0)
f={k:s.Rational(1,2) for k in [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(1,1,0),(-1,-1,0)]}
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def neg(k): return tuple(-x for x in k)
def conv(a,b):
    out={}
    for k,x in a.items():
        for l,y in b.items():
            m=add(k,l); out[m]=out.get(m,0)+x*y
    return out
def P(k):
    v=s.Matrix(k)
    return v*v.T/(v.dot(v)) if k!=z else s.zeros(3)
f2=conv(f,f); f3=conv(f,f2)
A2=f2[z]/2*I-sum((x*f[neg(k)]*P(k) for k,x in f.items()),s.zeros(3))
A3=f3[z]/6*I-sum((x*f2.get(neg(k),0)*P(k) for k,x in f.items()),s.zeros(3))
A3+=sum((x*y*f.get(neg(add(k,l)),0)*P(add(k,l))*P(l) for k,x in f.items() for l,y in f.items()),s.zeros(3))
assert A3==A3.T
assert A3!=s.trace(A3)/3*I
# Two-scale static Fourier collocation on a periodic smooth coefficient.
def effective(delta,N,constant=False):
    x=2*np.pi*np.arange(N)/N
    fx=np.cos(x[:,None])+np.cos(x[None,:])+np.cos(x[:,None]+x[None,:])
    a=np.exp(delta*fx)
    # Work on the gradient subspace using an orthogonal Fourier projector.
    k=np.fft.fftfreq(N)*N; K=np.array(np.broadcast_arrays(k[:,None],k[None,:]))
    norm=np.sum(K*K,axis=0); norm[0,0]=1
    def proj(v):
        v=v.reshape(2,N,N)
        V=np.fft.fftn(v,axes=(-2,-1))
        V=K*np.sum(K*V,axis=0)/norm
        return np.fft.ifftn(V,axes=(-2,-1)).real
    def op(u):
        p=proj(u)
        return (proj(a*p)+u.reshape(2,N,N)-p).ravel()
    A=np.zeros((3,3)); A[2,2]=a.mean()
    lin=LinearOperator((2*N*N,2*N*N),matvec=op,dtype=float)
    errors=[]
    for j in range(2):
        E=np.zeros((2,N,N)); E[j]=1
        rhs=-proj(a*E).ravel()
        u,info=cg(lin,rhs,rtol=1e-12,atol=1e-13,maxiter=2000)
        assert info==0
        residual=np.linalg.norm(op(u)-rhs)/max(np.linalg.norm(rhs),1)
        errors.append(residual)
        A[:2,j]=(a*(E+proj(u))).mean(axis=(1,2))
    assert np.max(abs(A-A.T))<1e-10
    return A,max(errors)
def compute(d,N):
    eps,e1=effective(d,N); mu,e2=effective(-d,N)
    # x+y and x-y are common principal directions, wave propagates along x+y.
    U=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
    ep=U.T@eps@U; mp=U.T@mu@U
    assert np.max(abs(ep-np.diag(np.diag(ep))))<1e-10
    assert np.max(abs(mp-np.diag(np.diag(mp))))<1e-10
    v1=1/math.sqrt(ep[1,1]*mp[2,2]); v2=1/math.sqrt(ep[2,2]*mp[1,1])
    return dict(delta=d,N=N,epsilon=eps.tolist(),mu=mu.tolist(),velocities=[v1,v2],split=v1-v2,split_over_delta_cubed=(v1-v2)/d**3,residual=max(e1,e2))
if __name__=='__main__':
    out=dict(A2=str(A2),A3=str(A3),A3_eigenvalues={str(k):v for k,v in A3.eigenvals().items()},cases=[compute(d,N) for d,N in [(0.025,33),(.05,33),(.1,33),(.2,33),(.4,33),(.4,65),(.6,65)]])
    assert abs(out['cases'][0]['split_over_delta_cubed']-.5)<.002
    out['conformal_layers']={'arithmetic_a':'3/2','harmonic_a':'4/3','det_A_star':'3','mean_a_cubed':'9/2','scalar_to_maxwell_speed_squared':'2/3'}
    print(json.dumps(out,indent=2))
