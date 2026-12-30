"""Compact periodic loop-density locality criterion.
Run with OPENBLAS_NUM_THREADS=1 python photon.py.
The density is a supplied trial ensemble, NOT the ground state of the native Hamiltonian."""
import json, numpy as np
from scipy.special import ive

def nearest(L,J):
    # Exact compact ring transfer; Bessel scaling cancels.
    m=np.arange(-120,121)
    a=ive(abs(m),J)
    z=np.sum(a**L)
    c=np.sum(a**(L-1)*ive(abs(m+1),J))/z
    k=2*np.pi/L
    I=2*J*c*(1-np.cos(k))
    return dict(L=L,J=J,c1=float(c),Fisher=float(I),Fisher_over_k=float(I/k),Fisher_over_k2=float(I/k**2))

def long_range(L,J,seed,sweeps=3000,burn=700):
    # Symmetric circulant weights; each unordered pair counted once.
    rng=np.random.default_rng(seed)
    x=np.arange(L); dist=(x[:,None]-x[None,:])%L
    dist=np.minimum(dist,L-dist)
    W=np.zeros((L,L)); W[dist>0]=J/dist[dist>0]**2
    phase=np.ones(L,dtype=np.complex128)
    h=W@phase
    k=2*np.pi/L; r=np.arange(1,L//2+1)
    weight=J/r**2
    if L%2==0: weight[-1]*=.5
    coeff=2*weight*(1-np.cos(k*r))
    estimates=[]
    for t in range(sweeps+burn):
        for i in rng.permutation(L):
            old=phase[i]
            phase[i]=np.exp(1j*rng.vonmises(np.angle(h[i]),abs(h[i])))
            h+=W[:,i]*(phase[i]-old)
        if t>=burn and t%4==0:
            # Directional complex plane wave normalized to unit norm.
            c=(np.fft.ifft(abs(np.fft.fft(phase))**2).real/L)[r]
            grad=np.imag(phase*np.conj(h))
            score=abs(np.fft.fft(grad)[1])**2/L
            estimates.append([coeff@c,score,c[-1]])
    a=np.asarray(estimates)
    # batch-based standard errors (autocorrelations not certified)
    batches=np.array_split(a,15)
    means=np.array([b.mean(0) for b in batches])
    val=means.mean(0); se=means.std(0,ddof=1)/np.sqrt(len(means))
    assert 0<=val[0]<=sum(coeff)+1e-8
    return dict(L=L,J=J,Fisher_hessian=float(val[0]),Fisher_score=float(val[1]),c_long=float(val[2]),Fisher_over_k=float(val[0]/k),naive_upper_over_k=float(sum(coeff)/k),batch_se=se.tolist(),samples=len(a))

def spectral_series():
    # Exact infinite series and truncated R sums. Verify elementary
    # identity against high-resolution direct sums, with 4/R rigorous tail.
    r=np.arange(1,200001,dtype=float); out=[]
    for k in [.001,.005,.02,.1,1.,3.]:
        target=np.pi*k-k*k/2
        val=np.sum(2*(1-np.cos(k*r))/r**2)
        err=target-val
        assert -1e-10<=err<=4/r[-1]+1e-10
        out.append(dict(k=k,exact=target,truncated=float(val),tail=float(err)))
    return out

def dyadic():
    out=[]
    for n in [8,10,12,14,16,18,20]:
        L=2**n; k=2*np.pi/L; r=2.**np.arange(n-1)
        J=.8/np.sqrt(r); c=ive(1,J)/ive(0,J)
        I=float(np.sum(2*J*c*(1-np.cos(k*r))))
        bound=.8**2/np.e*(1-np.cos(1))*k/2
        assert I>=bound-1e-14
        # direct bond lower is a lower for ordinary positive loop Gibbs,
        # equality for independently auxiliary-dressed density.
        out.append(dict(L=L,k=k,Fisher=I,Fisher_over_k=I/k,lower=bound,sumJ=float(sum(J))))
    return out
def depth_extension():
    rows=[]
    for lam in [1e-2,1e-4,1e-6]:
        qplus=(lam+np.sqrt(lam*(lam+4)))/2
        qminus=(lam-np.sqrt(lam*(lam+4)))/2
        r=1/(1+qplus)
        for c in [.1,.5,1,2,5]:
            D=round(c/np.sqrt(lam))
            q=0.
            for j in range(D+1): q=lam+q/(1+q)
            ratio=(qplus/qminus)*r**(2*(D+1))
            exact=(qplus-ratio*qminus)/(1-ratio)
            assert abs(exact-q)<1e-12
            assert q<=min((D+1)*lam,qplus)+1e-12
            rows.append(dict(lam=lam,D=D,c=c,q=q,scaled=q/np.sqrt(lam),target=np.tanh(c)))
    return rows
if __name__=='__main__':
    out=dict(depth_extension=depth_extension(),dyadic=dyadic(),nearest=[nearest(L,J) for L in [16,32,64,128,256] for J in [1.,5.,10.]],spectral_series=spectral_series(),long_range=[long_range(L,J,20261230+L+int(J)) for L in [16,32,64] for J in [1.,8.]])
    print(json.dumps(out,indent=2))
