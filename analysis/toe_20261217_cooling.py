"""One-loop comparison on the fixed-support tensor slice. Reduced dimensionless units."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from collections import defaultdict
from itertools import combinations
import numpy as np
import json
from pathlib import Path
from scipy.optimize import minimize

def read(name):return json.loads(Path(__file__).with_name(name).read_text())
def run():
    d=read('toe_20261217_cubic_oscillator.json')
    T=d['lines']
    A=np.array([[int(i in t) for i in range(27)] for t in T])
    U=np.linalg.svd(A,full_matrices=True)[0][:,21:]
    assert np.allclose(U.T@A,0)
    site=defaultdict(list)
    for a,t in enumerate(T):
        for i in t:
            for j in range(27):
                if i!=j:site[tuple(sorted([v for v in t if i!=v]+[j]))].append((27*i+j,a))
    edge={(x,y):(a,b) for v in site.values() for x,a in v for y,b in v if x!=y}
    groups=sorted({tuple(sorted({i}|{y for x,y in edge if x==i})) for i,j in edge})
    assert len(groups)==72
    mask=np.zeros((72,6,6,45),dtype=np.int8)
    for k,h in enumerate(groups):
        for i,j in combinations(range(6),2):
            a,b=edge[h[i],h[j]]
            mask[k,i,j,b]=1
            mask[k,i,j,a]=-1
            mask[k,j,i]=-mask[k,i,j]
    # A diagonal gauge within each block makes the reference edges -1.
    R=mask.reshape(-1,45).astype(float)
    def evaluate(theta,c=1.,beta=1.,details=False):
        e=-np.exp(1j*(R@theta).reshape(-1,6,6))
        x,v=np.linalg.eigh(e+6*np.eye(6))
        x=np.maximum(0.,x)
        log=np.log(np.maximum(x,1e-25))
        # Shifted partition: 3654 states, remove 432 magnetic eigenvalues.
        p=np.exp(-beta*x)
        Z=2931+290*np.exp(-6*beta)+np.exp(-60*beta)+p.sum()
        w=(x*x*log).sum()-72*180*np.log(6)
        if details:return dict(cw=w,partition=Z,roots=int((x<1e-8).sum()),min=float(x.min()),max=float(x.max()))
        f=-np.log(Z)/beta+c*w
        m=p/Z+c*x*(1+2*log)
        K=(v*m[:,None,:])@v.conj().transpose(0,2,1)
        grad=(-K.conj()*e).imag.flatten()
        # Re(conj(K) i e) = -Im(conj(K)e)
        return f,R.T@grad
    phase=np.array(read('toe_20261217_standard_flats.json')['phase_lifts_times_30'][0])/30

    def spectra(theta):
        x,v=np.linalg.eigh(-np.exp(1j*(R@theta).reshape(-1,6,6))+6*np.eye(6))
        return np.maximum(x,0.),v
    def cw(theta):
        a,g=evaluate(theta,1)
        b,h=evaluate(theta,0)
        return a-b,g-h
    def reduced(z):
        w,g=cw(phase@z)
        return -w,-phase.T@g
    from scipy.optimize import brentq
    z=lambda a:np.pi+np.array([-a,0,a])
    a=brentq(lambda u:reduced(z(u))[1][2],.6,1.45,xtol=1e-14)
    theta=phase@z(a)
    x,v=spectra(theta)
    small=x<1e-9
    assert small.sum()==8
    def hessian(fun,h):
        m=np.array([U.T@(fun(theta+t*h)[1]-fun(theta-t*h)[1])/(2*h) for t in U.T])
        return (m+m.T)/2
    def mass(theta):
        x,v=spectra(theta)
        K=(v*small[:,None,:])@v.conj().transpose(0,2,1)
        e=-np.exp(1j*(R@theta).reshape(-1,6,6))
        return x[small].sum(), R.T@(-K.conj()*e).imag.flatten()
    print(a,cw(theta)[0],np.linalg.norm(cw(theta)[1]),x[~small].min(),flush=True)
    # Exact zero-mode mass Hessian from the cycle frame.
    grid=np.array([[int(i in t[:3])-int(i in t[3:]) for i in range(45)] for t in d['grids']])
    f=read('toe_20261217_phase_flats.json')
    rows=[r for j in f['sm'][0] for r in f['grids'][j]]
    Z=grid[rows]@U
    B=Z.T@Z/9
    assert np.max(abs(B-hessian(mass,1e-4)))<1e-6
    assert np.linalg.matrix_rank(B,tol=1e-7)==21
    out=[]
    for h in [1e-3,1e-4,1e-5]:
        M=-hessian(cw,h)
        from scipy.linalg import eigvalsh
        Q=np.linalg.qr(U.T@phase)[0]
        E=Q.T@M@Q
        assert np.linalg.eigvalsh(E).min()>0
        def eig(r):return np.linalg.eigvalsh(M+r*B)
        critical=brentq(lambda r:eig(r)[0],0,5000)
        out.append(dict(step=h,restricted=np.linalg.eigvalsh(E).tolist(),negative=int(sum(eig(0)<0)),
                        full_min=eig(0)[0],critical=critical,stabilized=eig(500).tolist()))
        assert critical>60
    # Matsubara sum for all 432 phase-dependent masses, including heavy states.
    from scipy.special import kve
    def free(theta,T,r):
        x,v=spectra(theta)
        eps=(8*r**4-3)/(64*np.pi**2)
        cost,g=cw(theta)
        val=-cost
        grad=-g
        e=-np.exp(1j*(R@theta).reshape(-1,6,6))
        for scale,mult,fermi in [(1,3,False),(r,8,True)]:
            z=scale*np.sqrt(x)/T
            # Handle the near-massless branch by its small-z expansion
            low=z<.05
            high=~low
            a0=7/8 if fermi else 1
            b0=1/48 if fermi else 1/24
            c0=0 if fermi else -1/(12*np.pi)
            y=z[low]
            f=-a0*np.pi**2/90+b0*y*y+c0*y**3
            D=np.zeros_like(x)
            D[low]=b0+1.5*c0*y
            y=z[high]
            n=np.arange(1,1+int(np.ceil(35/y.min())))[:,None]
            u=y*n
            sign=(-1.)**(n-1) if fermi else 1.
            factor=sign*np.exp(-u)/(2*np.pi**2)
            val+=mult*T**4/eps*(f.sum()-(factor*(y/n)**2*kve(2,u)).sum())
            D[high]=.5*(factor*(y/n)*kve(1,u)).sum(0)
            K=(v*D[:,None,:])@v.conj().transpose(0,2,1)
            grad+=mult*scale**2*T**2/eps*(R.T@(-K.conj()*e).imag.flatten())
        return val,grad

    # Fixed-r and fixed-T continuation. Use even finite difference cancellation.
    def trial(T,eps):
        r=((3+64*np.pi**2*eps)/8)**.25
        fun=lambda t:free(t,T,r)
        slope=lambda u:(phase.T@fun(phase@z(u))[1])[2]
        q=brentq(slope,.7,1.4,xtol=1e-12)
        t=phase@z(q)
        def mat(h):
            m=np.array([U.T@(fun(t+h*j)[1]-fun(t-h*j)[1])/(2*h) for j in U.T])
            return (m+m.T)*.5
        K=2*mat(5e-6)-mat(1e-5)
        return np.linalg.eigvalsh(K)[0]
    lo=brentq(lambda T:trial(T,1e-6),.016,.017,xtol=1e-8)
    hi=brentq(lambda T:trial(T,1e-6),.035,.04,xtol=1e-8)
    a=0.0  # necessary sign boundary, not a lower thermal root
    b=brentq(lambda e:trial(.02,e*1e-6),1,3,xtol=1e-6)
    ratio=lambda e:((3+64*np.pi**2*e*1e-6)/8)**.25
    # Radiation-dominated external bath. t in units of reduced Mpl / (gv)^2
    gstar=100
    age=lambda T:1/(2*np.sqrt(np.pi**2*gstar/90)*T**2)
    return dict(T_bounds=[lo,hi],efolds=np.log(hi/lo),time_factor=age(lo)-age(hi),
                eps_micro=[a,b],sign_and_upper=[ratio(a),ratio(b)],upper_relative_width=(ratio(b)-ratio(a))/ratio(1))
if __name__=='__main__':
    result=run()
    print(result)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
