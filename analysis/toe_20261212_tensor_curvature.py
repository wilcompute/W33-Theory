"""Local nonlinear constrained tensor waves on staggered cubic grid; not nonlinear GR."""
import numpy as np
from itertools import product
import json
def run(N=7):
    rng=np.random.default_rng(1212);sh=(N,)*3
    eps=np.zeros((3,3,3),int)
    for i,j,k in product(range(3),repeat=3):
        if len({i,j,k})==3:eps[i,j,k]=(-1)**((i>j)+(i>k)+(j>k))
    terms=[(i,j,a,b,c,d,int(eps[i,a,b]*eps[j,c,d])) for i,j,a,b,c,d in product(range(3),repeat=6) if eps[i,a,b]*eps[j,c,d]]
    def d(x,a):return np.roll(x,-1,axis=a)-x
    def dt(x,a):return np.roll(x,1,axis=a)-x
    def curvature(h):
        B=np.zeros_like(h)
        for i,j,a,b,c,k,z in terms:B[...,i,j]+=z*d(d(h[...,b,k],a),c)
        return B
    def adj(B):
        h=np.zeros_like(B)
        for i,j,a,b,c,k,z in terms:h[...,b,k]+=z*dt(dt(B[...,i,j],a),c)
        return h
    def gauge(x):
        return np.stack([np.stack([d(x[...,j],i)+d(x[...,i],j) for j in range(3)],axis=-1) for i in range(3)],axis=-2)
    for _ in range(10):
        x=rng.integers(-3,4,size=sh+(3,));h=rng.integers(-2,3,size=sh+(3,3));h=h+np.swapaxes(h,-1,-2)
        B=curvature(h);assert not np.any(curvature(gauge(x)))
        assert np.array_equal(curvature(h+gauge(x)),B)
        assert np.sum(adj(B**3)*gauge(x))==0
    th=np.stack(np.meshgrid(*[2*np.pi*np.fft.fftfreq(N)]*3,indexing='ij'),axis=-1)
    q=2*np.sin(th/2);qq=np.einsum('...i,...j->...ij',q,q);q2=np.sum(q*q,axis=-1);I=np.eye(3)
    phase=np.exp(-.5j*(th[...,None]+th[...,None,:]))
    axes=(0,1,2)
    def fft(h):return np.fft.fftn(h,axes=axes)*phase
    def back(h):
        v=np.fft.ifftn(h/phase,axes=axes);assert np.max(abs(v.imag))<1e-10;return v.real
    P=I-qq/np.where(q2>0,q2,1)[...,None,None];P[0,0,0]=0
    def tt(x):
        h=P@fft(x)@P
        return back(h-.5*np.trace(h,axis1=-2,axis2=-1)[...,None,None]*P)
    def K(p):return back(fft(p)-.5*I*np.trace(fft(p),axis1=-2,axis2=-1)[...,None,None])
    def E(h):
        H=fft(h);w=np.einsum('...ij,...j->...i',H,q);tr=np.trace(H,axis1=-2,axis2=-1)
        return back(q2[...,None,None]*H-np.einsum('...i,...j->...ij',q,w)-np.einsum('...i,...j->...ij',w,q)+qq*tr[...,None,None]+I*(np.sum(q*w,axis=-1)-q2*tr)[...,None,None])
    def constraints(h,p):
        H=fft(h);Pi=fft(p)
        C=np.sum(qq*H,axis=(-2,-1))-q2*np.trace(H,axis1=-2,axis2=-1)
        M=np.einsum('...ij,...j->...i',Pi,q)
        return float(max(np.max(abs(C)),np.max(abs(M))))
    def sym(x):return (x+np.swapaxes(x,-1,-2))/2
    h0=tt(sym(rng.normal(size=sh+(3,3))))*.05;p0=tt(sym(rng.normal(size=sh+(3,3))))*.05
    lam=.15
    def potential(h):return E(h)+lam*adj(curvature(h)**3)
    def energy(h,p):return float(.5*np.sum(p*K(p)+h*E(h))+lam/4*np.sum(curvature(h)**4))
    rows=[]
    for dt0 in (.04,.02,.01):
        h=h0.copy();p=p0.copy();e0=energy(h,p);defect=constraints(h,p);err=0
        for _ in range(round(2/dt0)):
            p-=dt0/2*potential(h);h+=dt0*K(p);p-=dt0/2*potential(h)
            defect=max(defect,constraints(h,p));err=max(err,abs(energy(h,p)-e0)/e0)
        assert defect<1e-9 and np.all(np.isfinite(h))
        rows.append(dict(step=dt0,max_constraint_defect=defect,max_relative_energy_error=err,initial_energy=e0))
    # At nonzero momenta constraint ranks are (3 momentum,1 scalar),
    # each first-class removes two real canonical dimensions.
    return dict(grid=N,integer_gauge_checks=10,physical_configuration_dof_per_nonzero_k=2,
        nonlinear_potential='lambda/4 sum (double curl h)_ij^4',scan=rows,
        linear_dispersion='omega^2=4 sum sin^2(k_i/2)',scope='local positive quartic curvature on linear gauge constraints; no field-dependent ADM structure functions, nonlinear GR or derived Lorentz invariance')
if __name__=='__main__':print(json.dumps(run(),indent=2))
