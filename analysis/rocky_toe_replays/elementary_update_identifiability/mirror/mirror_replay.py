"""Numerical checks of atomic Green identities and finite-depth Gaussian control."""
import numpy as np
from fractions import Fraction

def atom():
    M=2.
    lam=[Fraction(7429,327680)]
    for l in range(8):
        lam.append(lam[-1]*Fraction(8-l,17+l))
    assert 1-lam[1]/lam[0]==Fraction(9,17)
    for t in np.linspace(-.975,1,300):
        # D(u)=(1+2tu+u²)^8 from the two conjugate eigenspaces.
        D=(2+2*t)**8
        deriv=8*(2+2*t)**7*(2+2*t)
        assert abs(deriv/D-8)<1e-12
    for z in (.3j, 1.5+.2j, 4.0+.5j):
        h=np.array([[0,M],[M,0]])
        G=np.linalg.inv(z*np.eye(2)-h)[0,0]
        assert abs(G-z/(z*z-M*M))<1e-14

def slab(N,r,J,M):
    # rows A_1,..,A_N, columns C,B_1,..,B_N; C models self-energy.
    T=np.zeros((N,N+1))
    T[0,0]=M
    for j in range(1,N): T[j,j]=J
    for j in range(N): T[j,j+1]=r
    zero=np.array([-r/M*(-r/J)**(N-1)]+[(-r/J)**(N-j) for j in range(1,N+1)])
    zero=zero/np.linalg.norm(zero)
    assert np.linalg.norm(T@zero)<1e-12
    s=np.linalg.svd(T,compute_uv=False)
    assert s[-1]>=min(M,J)-abs(r)-1e-12
    for j in range(1,N+1):
        assert zero[j]**2 <= abs(r/J)**(2*(N-j))+1e-15
    # Gaussian auxiliary and reduced frozen self-energy give same physical G.
    H=np.block([[np.zeros((N,N)),T],[T.T,np.zeros((N+1,N+1))]])
    i=[j for j in range(2*N+1) if j!=N]
    for z in (.13j,.6+.3j):
        K=z*np.eye(2*N)-H[np.ix_(i,i)]
        K[0,0]-=M*M/z
        G=np.linalg.inv(z*np.eye(2*N+1)-H)[np.ix_(i,i)]
        assert np.max(np.abs(np.linalg.inv(K)-G))<3e-13
    return float(s[-1]), float(zero[1]**2)

def rebound(N,r,J,M):
    # A_1..A_N, B_1..B_(N-1), and two auxiliary modes C_A,C_B.
    # Both physical boundary orbitals are zero in all zero modes;
    # the hidden boundary pole reappears on the first untreated A site.
    H=np.zeros((2*N+1,2*N+1))
    def h(j,k,e):H[j,k]=H[k,j]=e
    for j in range(N-1):
        h(j,N+j,r); h(j+1,N+j,J)
    h(0,2*N-1,M); h(N,2*N,M)
    w=np.zeros(2*N+1)
    w[1:N]=(-r/J)**np.arange(N-1)
    w[-1]=-J/M
    w/=np.linalg.norm(w)
    E,V=np.linalg.eigh(H)
    piv=np.flatnonzero(np.abs(E)<1e-10)
    assert len(piv)==1 and np.linalg.norm(H@w)<1e-12
    assert abs(w@V[:,piv[0]])>1-1e-12
    return float(w[1]**2)

def toy_ghz(M,J,r,n=4):
    """n=4 parity atom with the same equal one-body covariance/odd gap."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.linalg import eigsh
    N=1<<(3*n); mask=(1<<n)-1
    rr=[]; cc=[]; vv=[]
    for st in range(N):
        cat=(st&mask) in (0,mask)
        rr.append(st);cc.append(st);vv.append(M*(.5 if cat else 1)+n*J)
        if cat:rr.append(st^mask);cc.append(st);vv.append(-M/2)
        for x,y,h in [(j,n+j,r) for j in range(n)]+[(n+j,2*n+j,J) for j in range(n)]:
            if ((st>>x)^(st>>y))&1:
                sign=(-1)**((st&((1<<y)-(1<<(x+1)))).bit_count())
                rr.append(st^(1<<x)^(1<<y));cc.append(st);vv.append(sign*h)
    H=coo_matrix((vv,(rr,cc)),shape=(N,N)).tocsr()
    return sorted(eigsh(H,k=6,which='SA',tol=3e-13,v0=np.random.default_rng(217).normal(size=N),return_eigenvectors=False))[:2]

if __name__=='__main__':
    atom()
    for N in (4,8,16,32):
        print(N,slab(N,.35,1,2))
    for M in (1,2,5,20):print('whole-cell rebound residue:',M,rebound(32,.35,1,M))
    n=32; M=10.; J=1.; r=.1
    v=n*abs(r); b2=n*r*r/2; D=9*M/17
    assert D-v-J>0
    bound=J-b2/(D-v-J)
    assert bound>.85
    print('true many-body finite-block analytic gap lower bound:',bound)
    M=1000.; J=1.; v=n*J; b2=n*J*J/2; D=9*M/17
    C=b2*v*v/(M*M*(D-v))
    assert 3.29e-5 < C < 3.30e-5
    print('true many-body whole-cell low bandwidth upper bound:',C)
    for r in (.02,.01,.005):
        M=3.; J=1.
        e0,e1=toy_ghz(M,J,r)
        e0_coeff=-4/(2*(M+J))
        gap_coeff=-J/(2*(M*M-J*J))
        a,b=e0/r**2,(e1-e0-J)/r**2
        assert abs(a-e0_coeff)<1e-4 and abs(b-gap_coeff)<1e-4
        print('toy atomic perturbation',r,a,b)
