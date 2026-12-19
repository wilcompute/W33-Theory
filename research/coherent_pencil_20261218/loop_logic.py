"""Four-block singlet logic and spectral braid tests."""
from exchange_spectrum import E,P,S,H,I
import numpy as np,json
from scipy.linalg import orth,expm
from itertools import combinations,permutations
eta=np.arccosh(2)
def gate(u):return I+4*P*np.sinh(1j*u)/np.sinh(eta-1j*u)
def ybe(F,x,y):
    a=lambda u:np.kron(F(u),E)
    b=lambda u:np.kron(E,F(u))
    return np.linalg.norm(a(x)@b(x+y)@a(y)-b(y)@a(x+y)@b(x))
def lie(g):
    basis=[]
    def add(x):
        for y in basis:x=x-y*np.vdot(y,x).real
        if np.linalg.norm(x)>1e-8:basis.append(x/np.linalg.norm(x))
    for a in g:add(1j*a)
    for x in basis:
        for a in g:add(1j*(x@a-a@x))
    return len(basis)
def test():
    # Three Brauer pairings and the orientation tensor
    a=np.kron(E.ravel(),E.ravel()).reshape([4]*4)/4
    F=np.column_stack([a.ravel(),a.transpose(0,2,1,3).ravel(),a.transpose(0,2,3,1).ravel()])
    assert np.allclose(F.T@F,.75*np.eye(3)+.25)
    B=orth(F)
    eps=np.zeros_like(a)
    for p in permutations(range(4)):eps[p]=(-1)**sum(i>j for i,j in combinations(p,2))
    eps=eps.ravel()/np.sqrt(24)
    assert np.allclose(B.T@eps,0)
    proj=[];swap=[]
    for i in range(3):
        for g,out in [(P,proj),(S,swap)]:
            G=np.kron(np.eye(4**i),np.kron(g,np.eye(4**(2-i))))
            m=B.conj().T@G@B
            assert np.allclose(G@B,B@m)
            assert np.allclose(G@eps,(-1 if g is S else 0)*eps)
            out.append(m)
    assert np.isclose(np.trace(proj[0]@proj[1]),1/16)
    dims=[lie(proj),lie(proj+swap),lie(proj+[swap[1]@proj[0]@swap[1]])]
    assert dims==[4,9,9]
    dims.append(lie([s-4*p for s,p in zip(swap,proj)]))
    u=.27;v=.53
    assert np.allclose(gate(u)@gate(-u),I)
    assert ybe(gate,u,v)<1e-12
    linear=ybe(lambda t:expm(4j*t*P),u,v)
    assert linear>1e-3
    # Fixed braid ratio 1+4z for I+4zP
    ratios=[]
    for z in [-2+np.sqrt(3),-2-np.sqrt(3)]:
        assert ybe(lambda t:I+4*z*P,u,v)<1e-10
        ratios.append(1+4*z)
    return dict(dimensions=dims,constant_ratios=ratios,linear_residual=linear,spectral_residual=ybe(gate,u,v))
if __name__=='__main__':print(json.dumps(test(),indent=2))
