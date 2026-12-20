"""From the polar SIC triples to the A2^4 root subsystem of the SL9 model of E8."""
import numpy as np,json,itertools
from collections import Counter
from level_twelve import X,Z
def run():
    z=np.zeros(12);z[[1,5,7,11]]=[1,-1,-1,1];z/=2
    U=np.array([np.linalg.matrix_power(X(12),4*i)@np.linalg.matrix_power(Z(12),4*j)@z for i,j in itertools.product(range(3),repeat=2)]).T
    lines=[t for t in itertools.combinations(range(9),3) if np.linalg.matrix_rank(U[:,t],tol=1e-10)<3]
    assert lines==list(map(tuple,json.load(open('polar_frame.json'))['triples']))
    classes=sorted({tuple(j for j,b in enumerate(lines) if a==b or set(a).isdisjoint(b)) for a in lines})
    assert len(classes)==4 and all(len(c)==3 for c in classes)
    # scale the usual 9D root coordinates by three
    E=3*np.eye(9,dtype=int)
    root=lambda t:E[list(t)].sum(0)-1
    R=np.array([root(t) for t in lines])
    allroots=np.array([E[i]-E[j] for i,j in itertools.permutations(range(9),2)]+
        [k*root(t) for k in [1,-1] for t in itertools.combinations(range(9),3)])
    assert len(set(map(tuple,allroots)))==240
    assert (np.sum(allroots**2,1)==18).all()
    for c in classes:
        assert not R[list(c)].sum(0).any()
    assert np.linalg.matrix_rank(R)==8
    gram=R@R.T//9
    assert ((gram==-1).sum(1)==2).all() and ((gram==0).sum(1)==9).all()
    A=np.concatenate([R,-R])
    S=set(map(tuple,A));roots=set(map(tuple,allroots))
    assert all(tuple(a+b) in S for a in A for b in A if tuple(a+b) in roots)
    rem=roots-S
    # Connected components under steps by subsystem roots
    components=[]
    while rem:
        q=[rem.pop()]
        for a in q:
            for b in A:
                y=tuple(b+a)
                if y in rem:rem.remove(y);q.append(y)
        w=np.array(q)@R.T//9
        profiles=[len(set(map(tuple,w[:,c]))) for c in classes]
        assert sorted(profiles)==[1,3,3,3] and len(q)==27
        components.append(profiles.index(1))
    assert sorted(components)==[0,0,1,1,2,2,3,3]
    # Independent qutrit tensor identification (Pass 11680).
    T=np.zeros((27,3))
    for u,a in itertools.product(range(3),repeat=2):
        T[9*a+3*((a+u)%3)+(a-u)%3,u]=1/np.sqrt(3)
    eta=(T[:,1]-T[:,2])/np.sqrt(2)
    assert np.allclose(eta.reshape(3,3,3).swapaxes(0,1),-eta.reshape(3,3,3))
    return dict(classes=classes,gram=gram.tolist(),outside_27_singlet_factors=sorted(components),
        subsystem_dimension=8+len(S),adjoint=8+len(roots),exterior_seed_norm=float(eta@eta))
if __name__=='__main__':print(json.dumps(run(),indent=2))