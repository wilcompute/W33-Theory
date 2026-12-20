"""Deck and H27 invariant Hartree field. Test where selection ceases to hold."""
from eta_seed import waves
from level_twelve import X,Z
import numpy as np,json,itertools
def run():
    n=np.arange(12)
    F=np.exp(2j*np.pi*np.outer(n,n)/12)/np.sqrt(12)
    T=np.diag(np.exp(1j*np.pi*n*n/12))
    W=[F,T,np.linalg.matrix_power(X(12),4),np.linalg.matrix_power(Z(12),4)]
    E=np.eye(12)
    dims=[]
    for idx in [[0,1],[0,1,2,3],[2,3],[0,1,2,3,4]]:
        generators=W+[X(12)]
        constraints=np.vstack([np.kron(E,generators[i])-np.kron(generators[i].T,E) for i in idx])
        dims.append(144-int(np.linalg.matrix_rank(constraints,tol=1e-9)))
    assert dims==[4,2,16,1]
    u=-np.linalg.matrix_power(X(12),6);v=-np.linalg.matrix_power(Z(12),6)
    K=u+v+u@v
    # orbit average single off-site displacement under Weil generators
    assert np.allclose(F@u@F.conj().T,v)
    assert np.allclose(T@u@T.conj().T,u@v)
    assert np.allclose(F@K@F.conj().T,K) and np.allclose(T@K@T.conj().T,K)
    P=np.array([(E+a*u)@(E+b*v)/4 for a,b in itertools.product([1,-1],repeat=2)])
    q=np.arange(54)/54;x,y=np.meshgrid(q,q)
    rows=[]
    for t in [1j,.5+np.sqrt(.75)*1j,.31+1.37j,2j]:
        V=waves(12,t,x.ravel(),y.ravel())
        def rho(p):return np.einsum('ni,ij,nj->n',V,p,V.conj()).real/3
        R=np.array(list(map(rho,P)))
        gram=R@R.T/len(V)
        assert np.allclose(gram.diagonal(),gram[0,0]) and np.linalg.eigvalsh(gram)[0]>0
        # unmarked H27 average of a localized state, without imposing deck symmetry
        q0=V[0].conj()/np.linalg.norm(V[0])
        orb=np.array([np.linalg.matrix_power(X(12),4*i)@np.linalg.matrix_power(Z(12),4*j)@q0
                for i,j in itertools.product(range(3),repeat=2)]).T
        outside=rho(orb@orb.conj().T/3)
        assert np.mean(outside**2)>gram[0,0]
        rows.append(dict(tau=str(t),gram_row=gram[0].tolist(),minimum_gap=gram[0,0]-max(gram[0,1:]),
                 unrestricted_control=np.mean(outside**2)))
    return dict(commutants=dims,rows=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))