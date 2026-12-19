"""Test the internal charge hypothesis separately from soft-pole assumptions."""
from logical_axes import *
from itertools import permutations
from scipy.linalg import expm
V=(L-R)/2
D=(L+R)/2
h=(E+sum(x@y for x,y in zip(L,R)))/4
t=E-h
def bond(A,B):return sum(np.kron(x,y) for x,y in zip(A,B))
def additive(x):return np.kron(x,E)+np.kron(E,x)
def comm(a,b):return a@b-b@a
def test():
    H=(bond(L,L)+bond(R,R))/2
    swap=np.eye(16).reshape(4,4,4,4).transpose(1,0,2,3).reshape(16,16)
    error=float(np.linalg.norm(expm(-1j*np.pi*H/2)+1j*swap))
    assert error<1e-12
    H0=bond(V,V)
    assert np.allclose(H,H0+bond(D,D))
    assert all(np.allclose(comm(H,additive(v)),0) for v in V)
    for perm in permutations(range(1,4)):
        U=np.kron(E[:,[0,*perm]],E[:,[0,*perm]])
        assert np.allclose(comm(U,H),0)
    P=np.kron(h,h);Q=np.kron(t,t)
    assert np.allclose(P@H@Q@H@P,3*P)
    assert np.linalg.norm(Q@H0@P)<1e-10
    # A scalar charge K commutes with all local rotations. Test K1+K2 conservation separately.
    basis=[np.outer(e,f) for e in E for f in E]
    def nullity(B):
        A=np.stack([np.concatenate([comm(x,v).ravel() for v in V]+[comm(additive(x),B).ravel()]) for x in basis])
        return 16-int(np.linalg.matrix_rank(A))
    assert nullity(H0)==2 and nullity(H)==1
    # What an observer sampling only at swaps can infer.
    clock=[]
    for tick in (np.pi/8,np.pi/4,np.pi/2):
        u=expm(-1j*tick*H)
        # Explicit tolerance handles the vanishing commutator at a full swap.
        C=np.stack([comm(additive(x),u).ravel() for x in basis])
        A=np.stack([np.concatenate([comm(x,v).ravel() for v in V]+[comm(additive(x),u).ravel()]) for x in basis])
        clock.append([16-int(np.linalg.matrix_rank(m,tol=1e-10)) for m in (C,A)])
    assert clock==[[7,1],[7,1],[16,2]]
    # Singlet-pair -> triplet-pair probability against an analytic formula
    p=[]
    for s in np.linspace(0,np.pi/2,41):
        u=expm(-1j*s*H)
        r=float(np.trace(Q@u@P@u.conj().T).real)
        assert abs(r-.75*np.sin(2*s)**2)<1e-12
        p.append(r)
    # Soft gauge variation for a nonzero hard conversion in the center of momentum.
    pp=np.array([[5,0,0,4],[5,0,0,-4],[5,3,0,0],[5,-3,0,0]])
    ward=np.stack([-pp[:2].sum(0),pp[2:].sum(0)],axis=1)
    assert np.linalg.matrix_rank(ward)==1 and (ward@np.ones(2)==0).all()
    return dict(clock_nullities=clock,swap_error=error,nullities=[nullity(H0),nullity(H)],amplitude_squared=float(np.linalg.norm(Q@H@P)**2),
            max_conversion=max(p),ward=ward.tolist(),charge_mismatch_norm=np.linalg.norm(comm(additive(h),H)))
if __name__=='__main__':print(json.dumps(test(),indent=2))
