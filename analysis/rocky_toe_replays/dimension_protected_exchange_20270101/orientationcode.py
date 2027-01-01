"""Autonomous two-site clock-carrier cycle yields a protected two-particle orientation code."""
import itertools as it,json
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
words=list(it.product(range(3),repeat=4));ix={w:i for i,w in enumerate(words)}
swaps=[]
for k in [1,2,3,1]:
    a=np.zeros((81,81))
    for m,w in enumerate(words):
        y=list(w);y[0],y[k]=y[k],y[0];a[ix[tuple(y)],m]=1
    swaps.append(a)
U=[np.eye(81)]
for s in swaps:U.append(s@U[-1])
C=np.zeros((81,2))
for a in range(3):
    for j in [1,2]:
        w=(0,a,(a+j)%3,(a+2*j)%3);C[ix[w],j-1]=1/np.sqrt(3)
assert np.max(abs(U[-1]@C-C))<1e-12

def ham(delta,t,penalty,mpen):
    # clock, mediator qutrit, family qutrits 1,2,3
    H=np.zeros((324,324),float)
    for j in range(4):
        for i,w in enumerate(words):
            count=np.bincount(w,minlength=3)
            H[81*j+i,81*j+i]=(0 if j==0 else delta)+penalty*np.sum((count-[2,1,1])**2)+(mpen if j==0 and w[0]!=0 else 0)
        jj=(j+1)%4
        H[81*jj:81*(jj+1),81*j:81*(j+1)]-=t*swaps[j]
        H[81*j:81*(j+1),81*jj:81*(jj+1)]-=t*swaps[j].T
    return H

def clock(delta,t,phase=0):
    H=np.diag([0,delta,delta,delta]).astype(complex)
    for i in range(4):
        j=(i+1)%4;z=-t*np.exp(1j*phase if i==3 else 0)
        H[j,i]=z;H[i,j]=z.conjugate()
    return eigh(H)

def kl(P,site):
    # return maximum deviation of local erased operator compression from scalar
    a=P.reshape(12,3,3,3,2)
    a=np.moveaxis(a,site,0).reshape((12 if site==0 else 3),-1,2)
    err=0
    for i,j in it.product(range(a.shape[0]),repeat=2):
        X=a[i].conj().T@a[j];err=max(err,float(np.max(abs(X-np.trace(X)*np.eye(2)/2))))
    return err

def test():
    rows=[]
    for delta,t in [(1,.02),(1,.1),(1,.5),(1,1),(10,1),(100,1)]:
        H=ham(delta,t,3,3);ev=eigh(H,eigvals_only=True)
        e,V=clock(delta,t);v=V[:,0].real
        P=np.vstack([v[j]*U[j]@C for j in range(4)])
        assert np.max(abs(H@P-e[0]*P))<1e-10 and np.max(abs(P.T@P-np.eye(2)))<1e-10
        assert abs(ev[1]-e[0])<1e-8 and ev[2]-e[0]>1e-8
        z=e[0]
        a=delta-z
        # exact branch self-energy expression
        assert abs(z+2*t*t*(a*a-t*t+t*t)/(a*(a*a-2*t*t)))<1e-9
        ed=clock(delta,t,2*np.pi/3)[0][0]
        gap=float(ed-z);expected=3*t**4/delta**3
        assert abs(ev[2]-ev[0]-gap)<1e-8
        kls=[kl(P,s) for s in range(4)]
        a=P.reshape(12,27,2)
        exact=v[0]*v[2]/3
        X=a[0].T@a[6]
        assert np.max(abs(X-exact*np.array([[0,1],[1,0]])))<1e-12
        assert abs(kls[0]-abs(exact))<1e-12
        assert max(kls[1:])<1e-12
        rows.append(dict(delta=delta,t=t,ground_energy=float(z),gap=gap,leading_gap=expected,relative_error=abs(gap-expected)/expected,clock_home_weight=float(v[0]**2),family_KL_verified=True,mediator_KL_error=kls[0]))
    # Full 4-clock arbitrary phase vectors, not necessarily ground: family erasure exact.
    rng=np.random.default_rng(342)
    checks=0
    for _ in range(100):
        v=rng.normal(size=4)+1j*rng.normal(size=4);v/=np.linalg.norm(v)
        P=np.vstack([v[j]*U[j]@C for j in range(4)])
        assert max(kl(P,s) for s in [1,2,3])<1e-12
        checks+=27
    # Gauge no-go: occupied labels 1,2 are SU(2) fundamental, vacancy singlet.
    # total onsite gauge generator; simultaneous family/mediator rotations
    G=[]
    for s in [np.array([[0,1],[1,0]])/2,np.array([[0,-1j],[1j,0]])/2,np.diag([.5,-.5])]:
        q=np.zeros((3,3),complex);q[1:,1:]=s
        a=np.zeros((81,81),complex)
        for j in range(4):
            a+=np.kron(np.kron(np.eye(3**j),q),np.eye(3**(3-j)))
        G.append(a)
    # bare code |j> contains one↑ one↓; common SU2 generates leakage unless particular singlet combination
    Cas=sum(g@g for g in G);cs=C.T@Cas@C
    l,vs=np.linalg.eigh(cs);assert np.allclose(l,[0,2])
    # check penalty individual species not SU2 invariant, occupancy-only symmetric replacement.
    # singlet/triplet decomposition generated on code, triplet leakage from raising/lowering.
    Hdiag=ham(1,.1,3,3)
    comm=[float(np.linalg.norm(np.kron(np.eye(4),g)@Hdiag-Hdiag@np.kron(np.eye(4),g))) for g in G]
    return dict(rows=rows,random_clock_KL_checks=checks,occupied_SU2_casimir=l.tolist(),SU2_parent_commutator_norm=comm)
if __name__=='__main__':
    out=test();Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
