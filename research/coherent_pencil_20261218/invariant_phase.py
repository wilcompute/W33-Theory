"""Continuous-symmetry alternative to the graph-only pinning terms."""
from vacuum_landscape import geometry,cart,cx
from graph_flavor import symmetry
from scipy.linalg import expm
import numpy as np,itertools,json
def run():
    _,H,S,C,chi=geometry()
    ps=symmetry(H,S)[0][:,4:,4:]
    L=np.array([a@b for a,b in itertools.combinations(C,2)])
    def energy(y):
        z=cx(y);n=np.vdot(z,z).real
        r=np.einsum('i,aij,j->a',z.conj(),L,z)
        return (n-1)**2+2*n*n-np.vdot(r,r).real
    # Each generator rotates the six moment operators by a skew matrix.
    for a in ps:
        d=a@L-L@a
        O=np.einsum('aij,bij->ab',d,L)/16
        assert np.allclose(O,O.real) and np.allclose(O+O.T,0)
        assert np.allclose(d,np.einsum('ab,bij->aij',O,L))
    def pin(y):
        z=cx(y);R=np.outer(z,z.conj()).real;np.fill_diagonal(R,0)
        return (R*R).sum()
    e=np.eye(16);u=np.eye(32);rows=[]
    for i,j in itertools.combinations(range(16),2):
        z=(e[i]+1j*e[j])/np.sqrt(2)
        if abs(energy(cart(z)))>1e-10:continue
        tangent=ps@z
        rank=np.linalg.matrix_rank(np.c_[tangent.real,tangent.imag])
        assert rank==9;rows.append((i,j))
    assert len(rows)==24
    i,j=rows[0];z=(e[i]+1j*e[j])/np.sqrt(2)
    y=cart(z)
    def Hess(h):
        return np.array([[(energy(y+h*(a+b))-energy(y+h*(a-b))-energy(y-h*(a-b))+energy(y-h*(a+b)))/(4*h*h) for a in u] for b in u])
    eig=np.linalg.eigvalsh((4*Hess(.5)-Hess(1))/3)
    assert sum(abs(eig)<1e-8)==9 and eig[9]>0
    rng=np.random.default_rng(831)
    check=[]
    for _ in range(40):
        m=expm(np.einsum('a,aij->ij',rng.normal(size=len(ps)),ps))
        w=cart(m@z)
        assert abs(energy(w))<1e-9
        check.append(pin(w))
    return dict(coordinate_pairs=len(rows),hessian=np.round(eig,7).tolist(),orbit_dimension=int(rank),
        pin_range=[float(min(check)),float(max(check))])
if __name__=='__main__':print(json.dumps(run(),indent=2))
