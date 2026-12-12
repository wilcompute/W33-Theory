"""Tree-level high-mode elimination repairs quartic Ward identity.
Spatial Einstein-Hilbert ansatz, Fourier gauge slice; not exact finite GR."""
import json
import numpy as np
from toe_20261212_einstein_cubic_ward import field,deriv as deriv0
from toe_20261212_galerkin_ward import terms as terms0
N=17;K=2
k=np.fft.fftfreq(N,1/N);ks=np.stack(np.meshgrid(k,k,k,indexing='ij'),axis=-1)
k2=np.sum(ks*ks,axis=-1);safe=np.where(k2,k2,1.)
low=np.max(abs(ks),axis=-1)<=K;hi=~low
T=np.eye(3)-ks[..., :,None]*ks[...,None,:]/safe[...,None,None]
def fft(x):return np.fft.fftn(x,axes=(0,1,2))
def ifft(x):return np.fft.ifftn(x,axes=(0,1,2)).real
def mask(x,m):return ifft(fft(x)*m.reshape(m.shape+(1,)*(x.ndim-3)))
def deriv(x):return deriv0(x,N,'spectral')
def terms(h):return terms0(h,N)
def pair(A,B):return np.einsum('...aib,...bja->...ij',A,B)-np.einsum('...aij,...bab->...ij',A,B)
def trace(x):return np.trace(x,axis1=-2,axis2=-1)
def conn(h):
    dh=deriv(h);return (dh.swapaxes(-1,-2)+dh-dh.transpose(0,1,2,5,3,4))/2
def pairgrad(A,B,W):
    ga=np.einsum('...ij,...bja->...aib',W,B)-np.einsum('...ij,...bab->...aij',W,B)
    gb=np.einsum('...ij,...aib->...bja',W,A)-np.einsum('...a,bc->...bac',np.einsum('...ij,...aij->...a',W,A),np.eye(3))
    return ga,gb
def conn_adj(U):
    z=deriv(U)
    return .5*(-np.einsum('...ibjb->...ij',z)-np.einsum('...ijcc->...ij',z)+np.einsum('...aija->...ij',z))
def grads(h):
    G=conn(h);G2=-np.einsum('...ad,...dbc->...abc',h,G);I=np.broadcast_to(np.eye(3),h.shape)
    p,q=pairgrad(G,G,I);S2=conn_adj(p+q)
    p,q=pairgrad(G,G2,I);r,s=pairgrad(G2,G,I)
    W=trace(h)[...,None,None]*I/2-h;u,v=pairgrad(G,G,W)
    dG=p+s+u+v-np.einsum('...ad,...abc->...dbc',h,q+r)
    P=pair(G,G);S3=conn_adj(dG)-np.einsum('...abc,...dbc->...ad',q+r,G)+trace(P)[...,None,None]*I/2-P
    return terms(h),(S2+S2.swapaxes(-1,-2))/2,(S3+S3.swapaxes(-1,-2))/2
def inner(a,b):return np.einsum('...ij,...ij->...',a,b).mean()
def d1(h,v):
    dh=deriv(h);dv=deriv(v)
    return np.einsum('...a,...ija->...ij',v,dh)+np.einsum('...aj,...ai->...ij',h,dv)+np.einsum('...ia,...aj->...ij',h,dv)
def high_transverse(x):return T@fft(x)@T*hi[...,None,None]
def K_apply(x):
    z=high_transverse(x);tr=trace(z)
    return ifft(-k2[...,None,None]/2*(z-tr[...,None,None]*T))
def high_solution(J):
    z=high_transverse(J);tr=trace(z)
    return ifft(2/safe[...,None,None]*(z-tr[...,None,None]*T))
def compensate(Y):
    y=fft(Y)*hi[...,None,None];z=np.einsum('...ij,...j->...i',y,ks);c=np.einsum('...i,...i->...',z,ks)
    return ifft(1j*(z/safe[...,None]-ks*c[...,None]/(2*safe[...,None]**2)))
def run():
    h,_=field(N,1);h=ifft(high_transverse(h*np.cos(3*2*np.pi*np.arange(N)/N)[:,None,None,None,None]));_,G2,_=grads(h)
    err=np.linalg.norm(mask(G2,hi)-K_apply(h))/np.linalg.norm(G2);assert err<1e-10
    rows=[]
    for seed in range(410,414):
        h,v=field(N,seed);h=mask(h,low);v=mask(v,low);dv=deriv(v);d0=dv+dv.swapaxes(-1,-2)
        Y=d1(h,v);d1L=mask(Y,low)
        val,G2,J=grads(h);hH=high_solution(J);vH=compensate(Y)
        dvH=deriv(vH);check=mask(Y,hi)+dvH+dvH.swapaxes(-1,-2)
        assert np.max(abs(np.einsum('...ij,...j->...i',fft(check),ks)))<1e-8
        kres=np.linalg.norm(K_apply(hH)+ifft(high_transverse(J)))/np.linalg.norm(J);assert kres<1e-10
        d2L=mask(d1(hH,v)+d1(h,vH),low)
        def eff(x):
            a,_,j=grads(x);return a[2]+.5*inner(j,high_solution(j))
        var=(8*(eff(h+.5*d0)-eff(h-.5*d0))-(eff(h+d0)-eff(h-d0)))/6
        def plain(x):return terms(x)[2]
        var0=(8*(plain(h+.5*d0)-plain(h-.5*d0))-(plain(h+d0)-plain(h-d0)))/6
        defect=var0+inner(J,d1L);fixed=var+inner(J,d1L)+inner(G2,d2L)
        rows.append(dict(seed=seed,naive_quartic_defect=float(abs(defect)),corrected_quartic_defect=float(abs(fixed)),
            high_stationarity_relative=float(kres),quartic_correction=float(.5*inner(J,hH)),second_order_low_gauge_term=float(inner(G2,d2L))))
        assert abs(fixed)<1e-9
    return dict(free_Hessian_relative_error=float(err),rows=rows,scope='tree-level Fourier high-mode stationary elimination in transverse gauge slice, induced quartic action and corrected transformation; no all-orders exact finite GR or dynamical spacetime theory')
if __name__=='__main__':print(json.dumps(run(),indent=2))
