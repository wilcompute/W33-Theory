"""Discrete polar connection of moving Peirce tangent spaces on the 26-regular graph."""
from transition_net import *
from charge_channels import model
def polar(M):
    U,s,V=np.linalg.svd(M,full_matrices=False)
    return U@V,min(s)
def run():
    y=cloud();w=np.r_[1,1,1,np.full(24,2)]
    z=y[~(y*w@y.T==7).any(1)]
    A=(z*w@z.T==5);J,_=product();sm=model()[0][:,11:,11:]
    frames=[]
    for v in z:
        B=np.einsum('i,ijk->jk',v,J).T*np.sqrt(w[:,None]/w)
        P=B@(6*np.eye(27)-B)/9
        V,s=polar(P[:,11:])
        assert s>.1 and np.allclose(V@V.T,P)
        frames.append(V)
    neighbors=np.flatnonzero(A[0]);links={};min_sv=1.
    for i,j in zip(*np.triu(A,1).nonzero()):
        U,s=polar(frames[i].T@frames[j]);min_sv=min(min_sv,s)
        links[i,j]=U;links[j,i]=U.T
    assert min_sv>.01
    loops=np.array([links[0,i]@links[i,j]@links[j,0] for i,j in itertools.combinations(neighbors,2) if A[i,j]])
    # Gap of the 12-generator centralizer system, real coefficients.
    R=sm[:,None]@loops-loops@sm[:,None];F=R.reshape(12,-1)
    sv=np.linalg.svd(np.c_[F.real,F.imag],compute_uv=False)
    # Whole matrix commutant: stack normal equations for the real/complex linear equations.
    I=np.eye(16)
    gram=sum(2*np.eye(256)-np.kron(U,U)-np.kron(U.T,U.T) for U in loops)
    ev=np.linalg.eigvalsh(gram)
    assert np.allclose(loops@loops.transpose(0,2,1),I)
    return dict(min_overlap=min_sv,triangles=len(loops),trace_hist=Counter(map(str,loops.trace(axis1=1,axis2=2).round(7))),
         gauge_singular=sv.tolist(),commutant_dimension=int(sum(abs(ev)<1e-8)),smallest_gram=ev[:5].tolist())
if __name__=='__main__':print(json.dumps(run(),indent=2))
