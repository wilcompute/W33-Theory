"""Unrestricted wall check against the original 16 complex coordinates."""
import itertools
import json
import numpy as np
from vacuum_landscape import geometry


def run():
    _, _, _, C, chi = geometry()
    L = np.array([a @ b for a, b in itertools.combinations(C, 2)])

    def potential(z):
        n = np.sum(abs(z)**2, axis=1)
        m = np.einsum('ni,aij,nj->na', z.conj(), L, z)
        V = (n-1)**2 + 2*n*n - (abs(m)**2).sum(1)
        grad = (12*n-4)[:, None]*z - 4*np.einsum('na,aij,nj->ni', m.conj(), L, z)
        return V, grad

    pairs = np.array([(a+1j*b)/np.sqrt(2) for a,b in itertools.combinations(np.eye(16),2)])
    vac = pairs[abs(potential(pairs)[0]) < 1e-10]
    left, right = [vac[np.linalg.norm(vac @ chi.T-s*vac,axis=1)<1e-9] for s in (1,-1)]
    assert len(left) == len(right) == 12
    x = np.linspace(-14,14,561)
    t = np.tanh(x)[:,None]
    d = 1-t*t
    err = []
    for l,r in itertools.product(left,right):
        z = ((1-t)*l+(1+t)*r)/2
        V, grad = potential(z)
        residual = grad-2*t*d*(l-r)
        assert np.allclose(V,d[:,0]**2/2)
        assert np.allclose(np.sum(z.conj()*(z @ chi.T),1),-t[:,0])
        err.append(float(np.max(abs(residual))))
    assert max(err)<1e-10
    energy = float((V+d[:,0]**2/2).sum()*(x[1]-x[0]))
    assert abs(energy-4/3)<1e-10
    rng = np.random.default_rng(413)
    z = (rng.normal(size=(1024,16))+1j*rng.normal(size=(1024,16)))/6
    a,b = [np.linalg.norm((z+s*z@chi.T)/2,axis=1) for s in (1,-1)]
    excess = potential(z)[0] - ((a+b)**2-1)**2/2 - ((a-b)**2-1)**2/2
    assert min(excess)>-1e-10
    return dict(tension=energy, max_field_residual=max(err), pairs=len(err),
                min_random_potential_slack=float(min(excess)), core_norm_squared=0.5)


if __name__ == '__main__':
    print(json.dumps(run(),indent=2))
