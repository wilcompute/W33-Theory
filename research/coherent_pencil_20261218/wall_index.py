"""Fixed-norm domain wall and a conditional 1D Dirac index with mirror control."""
import numpy as np,json
from vacuum_landscape import geometry
from relative_triplet import factor,triplet
import itertools
def run():
    _,_,S,C,chi=geometry()
    L=np.array([a@b for a,b in itertools.combinations(C,2)])
    A=(abs(S).T@abs(S)>0);np.fill_diagonal(A,False)
    def pick(s):
        for i,j in itertools.combinations(range(16),2):
            if chi[i,i]==s and np.array_equal(A[i],A[j]):
                return (np.eye(16)[i]+1j*np.eye(16)[j])/np.sqrt(2)
    l,r=pick(1),pick(-1)
    x=np.linspace(-12,12,2401);t=np.arctan(np.exp(2*x))
    z=np.cos(t)[:,None]*l+np.sin(t)[:,None]*r
    V=2-(abs(np.einsum('ni,aij,nj->na',z.conj(),L,z))**2).sum(1)
    assert np.allclose(V,1/np.cosh(2*x)**2)
    m=np.einsum('ni,ij,nj->n',z.conj(),chi,z).real
    assert np.allclose(m,-np.tanh(2*x))
    tension=float(2*V.sum()*(x[1]-x[0]));assert abs(tension-2)<1e-8
    # A separate Dirac probe with mass -m. Zero mode f'=-tanh(2x) f.
    f=1/np.sqrt(np.cosh(2*x));f/=np.linalg.norm(f)
    residual=np.max(abs(np.gradient(f,.01)[1:-1]-m[1:-1]*f[1:-1]))
    assert residual<2e-5
    # Count channels via sign crossings for the product of two factors.
    groups=list(itertools.product([-1,1],repeat=4))
    results={}
    for label,gs in [('even',[g for g in groups if np.prod(g)==1]),('independent',groups)]:
        b=np.convolve(factor(gs,4)[0],factor(gs)[0])
        results[label]=int(sum((-1)**(i+1)*k for i,k in enumerate(b)))
    return dict(tension=tension,probe_residual=float(residual),chi_trace=int(chi.trace()),odd_minus_even=results)
if __name__=='__main__':print(json.dumps(run(),indent=2))
