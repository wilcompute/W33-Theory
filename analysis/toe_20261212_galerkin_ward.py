"""Dealiased finite-mode Einstein cubic Ward repair and quartic obstruction.
A separate exact matrix sine algebra illustrates Jacobi without a Leibniz rule."""
import json
from itertools import product
import numpy as np
from toe_20261212_einstein_cubic_ward import field,deriv
def terms(h,N):
    dh=deriv(h,N,'spectral')
    G=(dh.swapaxes(-1,-2)+dh-dh.transpose(0,1,2,5,3,4))/2
    H=h@h;G2=-np.einsum('...ad,...dbc->...abc',h,G);G3=np.einsum('...ad,...dbc->...abc',H,G)
    def pair(A,B):return np.einsum('...aib,...bja->...ij',A,B)-np.einsum('...aij,...bab->...ij',A,B)
    P2=pair(G,G);P3=pair(G,G2)+pair(G2,G);P4=pair(G,G3)+pair(G3,G)+pair(G2,G2)
    tr=lambda x:np.trace(x,axis1=-2,axis2=-1)
    dot=lambda x,y:np.einsum('...ij,...ij->...',x,y)
    v1=tr(h)/2;v2=tr(h)**2/8-tr(H)/4
    S2=tr(P2);S3=tr(P3)+v1*S2-dot(h,P2)
    S4=tr(P4)+v1*tr(P3)-dot(h,P3)+v2*S2-v1*dot(h,P2)+dot(H,P2)
    return np.array([S2.mean(),S3.mean(),S4.mean()])
def proj(a,N,K):
    k=np.fft.fftfreq(N,1/N);mask=np.max(abs(np.stack(np.meshgrid(k,k,k,indexing='ij'))),axis=0)<=K
    return np.fft.ifftn(np.fft.fftn(a,axes=(0,1,2))*mask.reshape(mask.shape+(1,)*(a.ndim-3)),axes=(0,1,2)).real
def run():
    rows=[];N=17;K=2
    for seed in range(410,416):
        h,v=field(N,seed)
        h=proj(h,N,K);v=proj(v,N,K);dv=deriv(v,N,'spectral');dh=deriv(h,N,'spectral')
        d0=dv+dv.swapaxes(-1,-2)
        d1=np.einsum('...a,...ija->...ij',v,dh)+np.einsum('...aj,...ai->...ij',h,dv)+np.einsum('...ia,...aj->...ij',h,dv)
        dp=proj(d1,N,K)
        def direct(d):return (8*(terms(h+.5*d,N)-terms(h-.5*d,N))-(terms(h+d,N)-terms(h-d,N)))/6
        a,b,c=direct(d0),direct(d1),direct(dp)
        assert abs(a[0])<1e-10 and abs(a[1]+b[0])<1e-10 and abs(a[2]+b[1])<1e-10
        assert abs(a[1]+c[0])<1e-10
        rows.append(dict(seed=seed,full_cubic=float(abs(a[1]+b[0])),projected_cubic=float(abs(a[1]+c[0])),
            full_quartic=float(abs(a[2]+b[1])),projected_quartic=float(abs(a[2]+c[1])),
            discarded_transform_norm=float(np.linalg.norm(d1-dp))))
    assert max(r['projected_quartic'] for r in rows)>1e-5
    # Exact projected Witt bracket, Jacobi counterexample.
    def br(m,n,K):
        return (m+n,n-m) if abs(m+n)<=K else (0,0)
    examples=[]
    for k in (2,3,4,5):
        for m,n,p in product(range(-k,k+1),repeat=3):
            j=0
            for a,b,c in ((m,n,p),(n,p,m),(p,m,n)):
                s,v=br(b,c,k);_,w=br(a,s,k);j+=v*w
            if j:
                examples.append(dict(K=k,triple=[m,n,p],jacobi_coefficient=j,total_frequency=m+n+p));break
        else:raise AssertionError('expected Jacobi obstruction')
    # Exact Lie algebra on finite 2D torus via associative twisted product.
    # Compute mod p with p-1 divisible by N. F(k,l)=z^(kxl)-z^(-kxl).
    p=1009;n=7;z=next(x for x in range(2,p) if pow(x,n,p)==1)
    V=list(product(range(n),repeat=2));cross=lambda a,b:(a[0]*b[1]-a[1]*b[0])%n
    add=lambda a,b:tuple((x+y)%n for x,y in zip(a,b))
    f=lambda a,b:(pow(z,cross(a,b),p)-pow(z,-cross(a,b)%n,p))%p
    checks=0
    for a,b,c in product(V,repeat=3):
        assert (f(b,c)*f(a,add(b,c))+f(c,a)*f(b,add(c,a))+f(a,b)*f(c,add(a,b)))%p==0
        checks+=1
    convergence=[]
    for n in (17,33,65,129):
        errs=[abs(n/(2*np.pi)*np.sin(2*np.pi*k/n)-k) for k in range(-4,5)]
        convergence.append(dict(N=n,max_error=float(max(errs))))
    return dict(rows=rows,projected_Witt_counterexamples=examples,sine_algebra=dict(N=7,prime=p,root=z,exact_Jacobi_checks=checks,convergence=convergence),
        scope='dealiased finite Fourier projection preserves cubic integrated Ward identity but not quartic or Jacobi; sine algebra is area-preserving 2D comparator only, not full 3D gravity')
if __name__=='__main__':print(json.dumps(run(),indent=2))
