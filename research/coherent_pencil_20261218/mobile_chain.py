"""Quantize all three channels on their cyclic quotient before chain projection."""
import numpy as np,json
from pathlib import Path
from cp_chain import chain
def cell(x,h,n=192,imbalance=0):
    assert n%3==0
    a,b,f=x[:3]
    R=np.cos(a)*np.cos(b);C=f*np.sin(a)*np.sin(b)
    t=np.arange(n)*2*np.pi/n
    D=R*R+C*C+2*R*C*np.cos(t)
    Q=R*C*np.sin(t)/np.sqrt(D)
    I=np.eye(n)
    hop=lambda r:np.roll(I,r,0)+np.roll(I,-r,0)
    # Adiabatic oscillator elimination. Residual channel-dependent force is CP even.
    H=.0002*(2*I-hop(1))/(2*np.pi/n)**2+np.diag(-Q**2+imbalance*D)-h*hop(n//3)
    w,U=np.linalg.eigh(H)
    U=U[:,:6];w=w[:6]-w[0]
    q=U.T@(Q[:,None]*U)
    assert np.allclose(q.diagonal()[:2],0,atol=1e-7)
    # Invariant subspace embedding for three sheets over the full circle.
    if n==192:
        L=.0002*(2*I-hop(1))/(2*np.pi/n)**2
        Y=np.stack([np.roll(U,-j*n//3,axis=0) for j in range(3)])
        A=np.stack([L@y+np.roll(-Q**2+imbalance*D,-j*n//3)[:,None]*y for j,y in enumerate(Y)])
        A-=h*(Y.sum(0)-Y)
        assert np.max(abs(A-Y*np.linalg.eigvalsh(H)[:6]))<1e-10
    return w,q,np.degrees(np.arccos((U[:,0]**2)@np.cos(t)))
def run(x):
    out=[]
    for h in [0,.00001,.0001,.001]:
        w,q,a=cell(x,h)
        K=.005;critical=w[1]/(2*q[0,1]**2)
        out.append(dict(h=h,angle=a,refined=cell(x,h,384)[2],critical=critical,
            ordered=bool(K>critical),isolation=w[2]/w[1],control=[chain(w,q,d,4,K) for d in [2,6]]))
    from scipy.optimize import brentq
    def boundary(n):
        def difference(h):
            w,q,_=cell(x,h,n)
            return w[1]/(2*q[0,1]**2)-K
        return brentq(difference,0,.0001,xtol=1e-13)
    return dict(samples=out,crossings=[boundary(n) for n in (96,192,384)])
if __name__=='__main__':
    folder=Path(__file__).resolve().parents[2]/'data'
    print(json.dumps({i:run(json.load(open(folder/f'toe_pass13001_threshold_{i}_0.6.json'))['split_c2_flux']['x']) for i in (12,3)},indent=2))
