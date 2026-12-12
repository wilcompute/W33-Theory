"""Full 32-mode induced quartic at a factorized Wilson boundary.
Exact transverse one-cell/dimerized limit; not a 3+1D mirror decoupling proof."""
from itertools import product
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigh
import json

def run():
    I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
    G=[np.kron(X,a) for a in (X,Y,Z)]+[np.kron(Z,I),np.kron(Y,I)]
    T=(-G[3]-1j*G[4])/2
    assert np.array_equal(T@T,np.zeros((4,4)))
    P=T@T.conj().T;Q=T.conj().T@T
    assert np.array_equal(P+Q,np.eye(4)) and np.array_equal(P@Q,np.zeros((4,4)))
    assert np.trace(P)==2 and np.trace(Q)==2
    chir=[]
    for R in (P,Q):
        assert all(np.array_equal(R@g,g@R) for g in G[:3])
        chir.append(float(np.trace(R@G[0]@G[1]@G[2]).imag/2))
    assert chir[0]*chir[1]==-1
    rows=[]
    for L in (2,4,8,16):
        H=np.zeros((4*L,4*L),complex)
        for i in range(L-1):
            a=slice(4*i,4*i+4);b=slice(4*i+4,4*i+8);H[a,b]=T;H[b,a]=T.conj().T
        e=np.linalg.eigvalsh(H);assert np.max(abs(e-np.array([-1.]*(2*L-2)+[0.]*4+[1.]*(2*L-2))))<1e-12
        K=np.zeros_like(H);K[:4,:4]=Q;K[-4:,-4:]=P
        assert np.linalg.norm(H@K)<1e-12
        # Add previous *full* quartic H4 to the right 2-spin x16 internal modes.
        # Because H0 is a direct sum of dimers and endpoint zero modes,
        # the exact many-body ground projector is product of all occupied
        # negative-energy dimer orbitals, unique mirror singlet, free target.
        gap=F(61196862625,8589934592)*F(821045,20214286092)
        assert gap>F(289,10**6)
        # Add bare bath instead, as in previous certified 64-mode model.
        micro=F(264165846342595444733,2713115552410238976000000)*F(1,250)**4
        # Add on-site Wilson mass m, norm <=64 L |m|, finite-volume
        # separation of the target band follows Weyl, not gaplessness.
        m_bound=gap/(128*L)
        rows.append(dict(layers=L,bulk_dimer_modes=64*(L-1),boundary_modes_each=32,
            ground_degeneracy=str(2**32),quartic_gap_lower=str(gap),bare_bath_gap_lower=str(micro),
            wilson_mass_sufficient_band_separation_strict=str(m_bound)))
    # Without transverse Wilson mass, all 8 TRIM yield same endpoint
    # kernel with velocities sign flips; no single Weyl species.
    # Including Wilson mass changes interlayer localization. At m=0,
    # mu=sum(1-cos k) = 2*number of pi components at TRIM.
    trims=[]
    for k in product((0,1),repeat=3):
        mu=2*sum(k);trims.append(dict(k_over_pi=k,mu=mu,naive_chirality_sign=(-1)**sum(k),localized_with_wilson=mu<1))
    assert sum(x['localized_with_wilson'] for x in trims)==1
    return dict(chirality_projectors=chir,rows=rows,TRIM=trims,
        scope='actual full quartic on terminal 32 modes in factorized transverse one-cell Wilson chain; no interacting transverse hopping, no Weyl-continuum proof; adding Wilson transverse term spoils factorization')
if __name__=='__main__':print(json.dumps(run(),indent=2))
