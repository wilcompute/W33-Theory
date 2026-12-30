"""Gauge-invariant compact sine-plaquette spectrum of a Gaussian photon lift."""
import numpy as np
import json
def remainder(z):
    # Stable subtraction; relative error < 1e-15 on |z| < .01
    y=z*z
    return np.where(np.abs(z)<.01,z*y*(1/6+y*(1/120+y*(1/5040+y/362880))),np.sinh(z)-z)
def run(L,alpha):
    k=2*np.pi*np.fft.fftfreq(L)
    d=4*np.sin(k/2)**2
    lam=d[:,None,None]+d[None,:,None]+d[None,None,:]
    w=np.sqrt(lam)
    p=np.divide(d[:,None,None]+d[None,:,None],w,out=np.zeros_like(w),where=w>0)
    # B_xy Fourier covariance: alpha*(d_x+d_y)/sqrt(lambda)
    S=alpha*p
    C=np.fft.ifftn(S).real
    variance=C[0,0,0]
    R=remainder(C)
    # exact even real-space subtraction, compared to linear cusp
    diff=-2*np.sum(np.sin(k[:,None,None]/2)**2*R)
    cusp=S[1,0,0]
    # k used as real-space indexing: np.fft.fftfreq(L) has 2pi*x/L modulo 2pi
    exact_cusp=(cusp+diff)/cusp
    # Cancel analytic k^2 contamination exactly; the residual weight is -(1-cos(k*x))^2.
    diff4=-4*np.sum(np.sin(k[:,None,None]/2)**4*R)
    cusp4=2*cusp-.5*S[2,0,0]
    improved=(cusp4+diff4)/cusp4
    moment4=np.sum(np.minimum(np.arange(L),L-np.arange(L))[:,None,None]**4*np.abs(R))
    moment=np.sum(np.minimum(np.arange(L),L-np.arange(L))[:,None,None]**2*np.abs(R))
    ts=[]
    for eta in (0.1,0.25,0.5):
        t=eta*L
        Ct=np.fft.ifftn(S*np.exp(-t*w)).real
        Rt=remainder(Ct)
        r=np.fft.fftn(Rt).real[1,0,0]
        pole=cusp*np.exp(-t*w[1,0,0])
        assert r>=-1e-12
        # Bound from largest covariance and Parseval
        M=np.max(np.abs(Ct))
        bound=(np.sinh(M)/M**3-1/M**2 if M>.01 else 1/6+M*M/120+M**4/5000)*M*np.sum(Ct**2)
        assert r<=bound+1e-12
        ts.append(dict(eta=eta,relative=float(r/pole),scaled_L8=float(r/pole*L**8),remainder_bound=float(bound)))
    return dict(L=L,alpha=alpha,variance=float(variance),bare_pole_renorm=float(np.exp(-variance)),static_cusp_ratio=float(exact_cusp),static_remainder_moment=float(moment),filtered_cusp_ratio=float(improved),static_fourth_moment=float(moment4),temporal=ts)
def gauge_test():
    rng=np.random.default_rng(9)
    L=6
    A=rng.normal(scale=9,size=(3,L,L,L)); phi=rng.uniform(-np.pi,np.pi,size=(L,L,L))
    def curl(A):
        return np.roll(A[1],-1,axis=0)-A[1]-np.roll(A[0],-1,axis=1)+A[0]
    transformed=A+np.array([np.roll(phi,-1,axis=i)-phi for i in range(3)])+rng.normal(size=(3,1,1,1))
    wrapped=np.angle(np.exp(1j*transformed))
    err=np.max(np.abs(np.sin(curl(wrapped))-np.sin(curl(A))))
    assert err<1e-12
    return float(err)
out=dict(gauge_invariance_residual=gauge_test(),cases=[run(L,a) for a in (.5,2,24) for L in (8,16,32,64,128)])
print(json.dumps(out,indent=2))
