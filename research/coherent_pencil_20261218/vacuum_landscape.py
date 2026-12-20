"""A graph-invariant quartic on the 16-dimensional complex band."""
import numpy as np,json,itertools
from scipy.optimize import minimize
from graph_flavor import support

def geometry():
    E=np.array(json.load(open('shell_edges.json')))
    A=np.zeros((128,128),dtype=np.int64);A[tuple(E.T)]=1
    H,S=support(A+A.T)
    C=np.einsum('ai,aj,ak->ijk',H,S,S)//4
    chi=np.linalg.multi_dot(list(C))
    assert np.array_equal(chi@chi,np.eye(16))
    return A+A.T,H,S,C,chi

def cart(z):return np.r_[z.real,z.imag]
def cx(y):return y[:16]+1j*y[16:]
def run():
    _,_,S,C,chi=geometry()
    T=(abs(S).T@abs(S)>0).astype(int)
    first=(T@T)[0]>0
    component=np.diag(2*first.astype(int)-1)
    assert first.sum()==8 and not (T@component-component@T).any()
    def energy(y,weights):
        a,b,c,d,e=weights[:5]
        z=cx(y);n=np.vdot(z,z).real;t=z@z
        v=C@z;w=v@z;h=(chi if len(weights)==6 else component)@z;k=np.vdot(z,h).real
        R=np.outer(z,z.conj()).real;np.fill_diagonal(R,0)
        value=a*(n-1)**2+b*abs(t)**2+c*np.vdot(w,w).real+d*(n*n-k*k)+e*(R*R).sum()
        g=a*(n-1)*z+b*t*z.conj()+c*(w@v.conj())+d*(n*z-k*h)+e*R@z
        return value,4*cart(g)
    unit=np.ones(5);I=np.eye(16);axes=[];spectra=[]
    rng=np.random.default_rng(13012)
    for i,j in itertools.combinations(range(16),2):
        for s in [-1,1]:
            z=(I[i]+s*1j*I[j])/np.sqrt(2)
            y=cart(z)
            if abs(energy(y,unit)[0])>1e-10:continue
            axes.append(z)
            # cubic gradient, central difference with Richardson cancellation
            def hess(h):
                return np.array([(energy(y+h*q,unit)[1]-energy(y-h*q,unit)[1])/(2*h) for q in np.eye(32)])
            W=(4*hess(.5)-hess(1))/3
            assert np.allclose(W,W.T) and np.allclose(W@cart(1j*z),0)
            eig=np.linalg.eigvalsh(W);assert eig[1]>1e-6
            spectra.append(eig)
    old=sum(abs(energy(cart((I[i]+1j*I[j])/np.sqrt(2)),[1]*6)[0])<1e-10 for i,j in itertools.combinations(range(16),2))
    assert old==56
    assert len(axes)==48 and np.allclose(spectra,spectra[0])
    for _ in range(10):
        y,v=rng.normal(size=(2,32));y/=np.linalg.norm(y)
        f=lambda s:energy(y+s*v,unit)[0]
        assert abs((f(1e-6)-f(-1e-6))/2e-6-energy(y,unit)[1]@v)<1e-6
    records=[]
    for label,base in [('equal',unit),('varied',unit),('no_axis',[1,1,1,1,0]),('chirality_instead',[1]*6),('no_component',[1,1,1,0,1]),('no_cubic',[1,1,0,1,1])]:
        hits=[];errors=[];vals=[]
        for _ in range(128):
            y=rng.normal(size=32);y/=np.linalg.norm(y)
            p=np.exp(rng.uniform(-1,1,5)) if label=='varied' else base
            r=minimize(energy,y,args=(p,),jac=True,method='L-BFGS-B',options={'ftol':1e-14,'gtol':1e-9})
            z=cx(r.x);o=abs(np.array(axes)@z.conj())/np.linalg.norm(z)
            if r.fun<1e-8 and max(o)>1-1e-7:hits.append(int(o.argmax()))
            errors.append(1-max(o));vals.append(r.fun)
        records.append(dict(label=label,hits=len(hits),distinct=len(set(hits)),zero=sum(int(x<1e-8) for x in vals),
            median_infidelity=float(np.median(errors)),max_energy=float(max(vals))))
    return dict(chirality_pairs=int(old),oriented=len(axes),spectrum=np.round(spectra[0],7).tolist(),tests=records)
if __name__=='__main__':print(json.dumps(run(),indent=2))
