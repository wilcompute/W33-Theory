"""Finite-depth Wilson/atomic-self-energy control; exact identities + numeric replay."""
import itertools
import numpy as np

def tunnel(N,R,J,M):
    # A rows, opposite sublattice columns (atomic C, B1,...,BN).
    T=np.zeros((N,N+1))
    T[0,0]=M
    for j in range(1,N):T[j,j]=J
    for j in range(N):T[j,j+1]=R
    return T

def zero(N,R,J,M):
    if abs(R)<J:
        B=(-R/J)**np.arange(N-1,-1,-1,dtype=int)
    else:
        B=(-J/R)**np.arange(N,dtype=int)
    z=np.concatenate(([-R*B[0]/M],B))
    return z/np.linalg.norm(z)

def fiber(N,k,w=.5,M=5.,r=.25,J=1.,u=.2):
    R=r+w*np.sum(1-np.cos(k))
    T=tunnel(N,R,J,M)
    # Helicity +|D| and -|D|; take plus for this evaluator.
    s=u*np.linalg.norm(np.sin(k))
    H=np.block([[s*np.eye(N),T],[T.T,np.diag(np.r_[0.,np.full(N,-s)])]])
    return H,T,float(R),float(s)

def certify(N=32):
    results=[]
    for corners in itertools.product((0,1),repeat=3):
        k=np.pi*np.asarray(corners); nu=sum(corners)
        H,T,R,_=fiber(N,k)
        z=zero(N,R,1,5)
        assert np.linalg.norm(T@z)<1e-12
        w,V=np.linalg.eigh(H)
        ids=np.flatnonzero(abs(w)<1e-10)
        assert len(ids)==1
        assert abs(V[:,ids[0]]@np.r_[np.zeros(N),z])>1-1e-12
        test_k=k+np.array([1e-5,0.,0.])
        H1,_,_,s=fiber(N,test_k)
        e=np.linalg.eigvalsh(H1)
        assert abs(e[np.argmin(abs(e))]/s + (1-z[0]**2))<2e-8
        chirality=-(-1)**nu
        if nu==0:assert z[-1]**2>.93 and z[1]**2<1e-35
        else:
            assert z[1]**2>.34 and z[-1]**2<1e-5
            infinite=1/(1/(1-(1/R)**2)+(R/5)**2)
            assert abs(z[1]**2-infinite)<1e-6
        results.append(dict(corner=corners,R=R,B1=float(z[1]**2),BN=float(z[-1]**2),
                            physical_speed=float(.2*(1-z[0]**2)), chirality=chirality))
    assert sum(p['chirality'] for p in results)==0
    rng=np.random.default_rng(219)
    for k in rng.uniform(-np.pi,np.pi,size=(128,3)):
        H,_,_,s=fiber(N,k)
        assert s>0 and np.min(np.abs(np.linalg.eigvalsh(H)))>1e-8
    return results

if __name__=='__main__':
    import json
    print(json.dumps(certify(),indent=2))

# Finite-volume interacting whole-cell witness, after shifting the Fermi sea.
# This functions evaluates bounds, not the interacting eigenvalues.
def whole_cell_bound(L,J,M,n=32):
    D=9*M/17; V=L**3
    assert D>n*abs(J)*V
    return (n*J*J*V/2)/(D-n*abs(J)*V)

if __name__=='__main__':
    for L in (2,4,8):
        M=1e4*L**4
        upper=whole_cell_bound(L,1,M)
        assert upper < .01
        print('interacting finite-volume gap upper bound',L,M,upper)
