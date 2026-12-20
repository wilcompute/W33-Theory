"""All sign-compatible gauge choices on (27,3), with the E8 singlet brackets."""
from three_axes import *
from commuting_248 import terms
from graded_248 import tensors
from transition_net import cloud
def realrank(A):
    # matrices in this computation have exact Gaussian integer entries
    C=np.array(A).reshape(len(A),-1)
    return int(np.linalg.matrix_rank(C))
def run():
    G=next(actions());D,B=spin_basis();M=terms();d,h=tensors();D0,L=algebras()
    F=np.concatenate([restrict(D,comm(G[32])),1j*restrict(B,comm(G[32]))])
    points=cloud();w=np.r_[1,1,1,np.full(24,2)];z=points[~(points*w@points.T==7).any(1)]
    X=z[:,7:];H=X[:,:4];S=X[:,4:]
    modes=[];J,_=product()
    for i,j,g in json.load(open('vacuum_scan.json'))['vacua']:
        v=np.eye(27)[11+i]+1j*np.eye(27)[11+j]
        sm=kernel(F,split(v@F))
        assert len(sm)==12 and not sm[:,:7,7:].any() and not sm[:,7:,:7].any()
        A=sm[:,7:,7:]
        C=np.einsum('ia,ib,ic->abc',X,X,X)
        for a in A:
            t=(a@C.reshape(20,-1)).reshape(20,20,20)
            assert not (t+t.transpose(1,2,0)+t.transpose(2,0,1)).any()
        # Complex singlets, dual singlets from trace metric
        q=np.array([np.eye(27)[2],v]);r=q.conj()*w
        assert not (q@sm).any() and realrank(sm.transpose(1,0,2).reshape(27,-1))==25
        assert not np.einsum('ai,bj,ijk->abk',q,q,d).any()
        assert not np.einsum('ai,bj,ijk->abk',r,r,h).any()
        T=np.einsum('ai,bj,ijmn->abmn',q,r,M,optimize=True).reshape(4,27,27)
        assert not (T[:,None]@sm-sm@T[:,None]).any()
        assert realrank(T)==4
        c=common(np.concatenate([D0,1j*L]),sm)
        assert len(c)==5
        # Dimension of [centralizer,centralizer] in the E6 part includes all four mixed brackets
        K=[a@b-b@a for a,b in itertools.combinations(c,2)]
        assert realrank([*T,*K])==4
        modes.append([i,j,g])
    return dict(vacua=modes,commutant_graded=[5+8,6,6],derived_graded=[4+8,6,6],
        positive_singlet_bracket=0,spin_families=3)
if __name__=='__main__':print(json.dumps(run(),indent=2))
