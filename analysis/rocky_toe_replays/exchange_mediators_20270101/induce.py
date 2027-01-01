"""Quadratic heat response from nearest-neighbor conductances on a four-torus."""
from pathlib import Path
import numpy as np,json,itertools
from scipy.special import exprel
def response(n,t,b,alpha=1.,mode=1):
    p=(n/np.pi*np.sin(np.pi*np.arange(n)/n))**2
    heat=np.exp(-t*p)
    mu=heat@p/heat.sum()
    var=heat@(p-mu)**2/heat.sum()
    # Duhamel interpolation between Fourier modes separated by the drive.
    y=np.roll(p,mode)
    low=np.minimum(p,y)
    R=(np.exp(-t*low)@exprel(-t*abs(p-y)))/heat.sum()
    q=p[mode]
    B=np.dot(b,b)
    s=sum(b)
    loc=-t*mu*B+t*t*(var*B+(mu*s)**2)
    dyn=-t*(mu*B+alpha**2*s*s*q/8)+t*t*R*(var*B+(mu*s+alpha*q*s/4)**2)
    return float((dyn-loc)*12/t/mode**2)
def direct(n,t,b,alpha):
    # independent small-grid diagonalization with the frozen spatial subtraction
    p=(n/np.pi*np.sin(np.pi*np.arange(n)/n))**2
    base=np.exp(-t*p).sum()
    x=np.cos(2*np.pi*np.arange(n)/n)
    steps=np.array(list(itertools.product(p,repeat=3)))
    def eval_at(e):
        S=e*x*sum(b)*alpha
        r=np.exp(S/2)
        diag=(np.roll(r,-1)+np.roll(r,1))/r
        T=(np.diag(diag)-np.roll(np.eye(n),1,axis=0)-np.roll(np.eye(n),-1,axis=0))*(n/(2*np.pi))**2
        V=steps@np.exp(-2*e*np.outer(b,x))
        w=np.linalg.eigvalsh(T+V[:,:,None]*np.eye(n))
        return (np.exp(-t*w).sum()-base*np.exp(-t*V).sum()/n)/base**4
    h=.0005
    return (eval_at(h)+eval_at(-h)-2*eval_at(0))*6/(t*h*h)
for b in ([1,1,1],[1,-1,0]):
    for a in (0.,1.):
        u,v=direct(8,.18,b,a),response(8,.18,b,a)
        print('cross',u,v)
        assert abs(u-v)<.0001
rows=[]
for n in (64,256,1024,4096,16384):
    t=4/n
    vals=[response(n,t,b,a) for b in ([1,-1,0],[1,1,1],[1,0,0]) for a in (0.,1.,2.)]
    print(n,np.round(vals,5))
    rows.append([n,t,vals])
assert np.max(abs(np.array(vals)-[-2,-2,-2,-7.5,6,-7.5,-1.5,0,-1.5]))<.01
Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=1)+'\n')
