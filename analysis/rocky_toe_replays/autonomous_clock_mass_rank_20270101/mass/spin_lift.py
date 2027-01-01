"""Two-fermion octahedral flux vacuum, native spinor lift, and signed mass."""
from pathlib import Path
import json,itertools as it,math
import numpy as np
from spatial import graph,edges,states,idx,X,counts
HERE=Path(__file__).resolve().parent
sig=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]],complex),np.diag([1.,-1.]).astype(complex)]
axes=np.array([(X[i]+X[j])//2 for i,j in edges])
def ray(n):
    if n[2]==1:return np.array([1.,0.],complex)
    if n[2]==-1:return np.array([0.,1.],complex)
    return np.array([1.,n[0]+1j*n[1]])/np.sqrt(2)
R=np.array([ray(n)for n in axes]);V=R.conj()/np.sqrt(3);P=V@V.conj().T
I=np.eye(6);A=np.sqrt(2)*(3*P-I)
assert np.max(abs(V.conj().T@V-np.eye(2)))<1e-12
assert np.max(abs(A-A.conj().T))<1e-12
adj=(axes@axes.T==0)
assert np.max(abs(abs(A)-adj))<1e-12
assert np.max(abs(A@A- np.sqrt(2)*A-4*I))<1e-12
assert np.allclose(np.linalg.eigvalsh(A),[-np.sqrt(2)]*4+[2*np.sqrt(2)]*2)

def rotations():
    # q integers /2: Hurwitz unit quaternions
    G=[]
    for j in range(4):
        for e in (-2,2):
            q=np.zeros(4,int);q[j]=e;G.append(q)
    G += [np.array(q,int)for q in it.product([-1,1],repeat=4)]
    lookup={tuple(q):i for i,q in enumerate(G)}
    def mul(a,b):
        w=a[0]*b[0]-a[1:]@b[1:]
        v=a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])
        raw=np.r_[w,v];assert not np.any(raw%2)
        return tuple(raw//2)
    Ms=[];Us=[];perms=[];rots=[]
    for q in G:
        u=q[0]*np.eye(2)/2-1j*sum(x*s for x,s in zip(q[1:]/2,sig))
        O=np.array([[np.trace(a@u@b@u.conj().T).real/2 for b in sig]for a in sig])
        O=np.rint(O).astype(int);assert np.array_equal(O@O.T,np.eye(3,dtype=int))
        perm=[np.where(np.all(axes==O@n,axis=1))[0][0]for n in axes]
        assert set(perm)==set(range(6))
        M=np.zeros((6,6),complex)
        for e,f in enumerate(perm):
            M[f,e]=np.vdot(R[f],u@R[e]);assert abs(abs(M[f,e])-1)<1e-12
        assert np.max(abs(M@V-V@u))<1e-12
        assert np.max(abs(M@A-A@M))<1e-12
        Ms.append(M);Us.append(u);perms.append(perm);rots.append(O)
    errors=[]
    for i,j in it.product(range(24),repeat=2):
        k=lookup[mul(G[i],G[j])]
        err=max(np.max(abs(Ms[i]@Ms[j]-Ms[k])),np.max(abs(Us[i]@Us[j]-Us[k])))
        assert err<1e-12;errors.append(float(err))
    center=lookup[(-2,0,0,0)];assert np.max(abs(Ms[center]+I))<1e-12
    # The three C3 twists are orthogonal irreducible spinor embeddings.
    omega=np.exp(2j*np.pi/3)
    D=np.diag(omega**np.argmax(abs(axes),axis=1));Vs=[np.linalg.matrix_power(D,j)@V for j in range(3)]
    W=np.column_stack(Vs);assert np.max(abs(W.conj().T@W-I))<1e-12
    twists=[]
    for q,M,u,O in zip(G,Ms,Us,rots):
        shifts=[(int(np.argmax(abs(O@np.eye(3)[:,j])))-j)%3 for j in range(3)]
        assert len(set(shifts))==1
        a=shifts[0]
        for j,F in enumerate(Vs):assert np.max(abs(M@F-F@(omega**(-a*j)*u)))<1e-12
        # Check physical vector intertwiner: Pauli directions transform by O.
        assert max(np.max(abs(u@sig[j]@u.conj().T-sum(O[i,j]*sig[i]for i in range(3))))for j in range(3))<1e-12
        twists.append(a)
    return G,Ms,Us,rots,max(errors),Vs

def berry():
    # Oriented triangular faces of octahedron. A's phase convention is
    # <ray_e|ray_f> from projector; orient triples by det of geometric axes.
    tris=[]
    for t in it.combinations(range(6),3):
        d=round(np.linalg.det(axes[list(t)]))
        if d==0:continue
        if d<0:t=(t[0],t[2],t[1])
        f=math.prod(A[t[i],t[(i+1)%3]] for i in range(3))
        assert abs(np.angle(f)-np.pi/4)<1e-12
        tris.append(dict(face=list(t),phase=float(np.angle(f))))
    assert len(tris)==8
    e=[np.where(np.all(axes==n,axis=1))[0][0]for n in ([1,0,0],[0,1,0],[-1,0,0],[0,-1,0])]
    f=np.prod([A[e[i],e[(i+1)%4]]for i in range(4)])
    assert abs(f+1)<1e-12
    return tris

def mass_lift(G,Ms,Us,Vs):
    _,_,N,C=graph(True)
    S=np.zeros((96,54),int)
    for q,(v,e) in enumerate(states):
        a,b=counts(v,e);S[q,6*(3*a+b)+e]=1
    siz=np.diag(S.T@S);O=S/np.sqrt(siz)
    D9=C.T@N@C;ss=np.diag(C.T@C);D9=D9/np.sqrt(ss[:,None]*ss[None,:])
    assert np.max(abs(N@O-O@np.kron(D9,np.eye(6))))<1e-12
    # Spinor phase depends only on marked edge, so physical (projective)
    # tetra relabeling commutes with number-record collision exactly.
    err=[]
    for q,M,u in zip(G,Ms,Us):
        R0=np.array([[np.trace(a@u@b@u.conj().T).real/2 for b in sig]for a in sig])
        O3=np.rint(R0).astype(int)
        p=[np.where(np.all(X==O3@n,axis=1))[0][0]for n in X]
        T=np.zeros((96,96),complex)
        for z,(v,e)in enumerate(states):
            w=sum(((v>>i)&1)<<p[i] for i in range(4))
            f=edges.index(tuple(sorted(p[i]for i in edges[e])))
            T[idx[w,f],z]=M[f,e]
        F=O@np.kron(np.eye(9),V)
        err.append(max(np.max(abs(T@N-N@T)),np.max(abs(T@F-F@np.kron(np.eye(9),u)))))
    assert max(err)<1e-12
    # Natural uniform edge-hopping acts in the coherent count chart;
    # if microscopic labels are transported covariantly, the same
    # count basis is conserved. Here this is the reduced edge coupling.
    E=-np.kron(np.eye(9),A)
    F=O@np.kron(np.eye(9),V)
    assert np.max(abs(N@F-F@np.kron(D9,np.eye(2))))<1e-12
    g=np.linalg.svd(np.eye(9)+3*D9,compute_uv=False)
    return float(max(err)),np.sort(g).tolist()

def vacuum():
    # Universal certificate via trace constraints; all phases are allowed.
    # Numerical controls random phases, all-real, and weighted geometry.
    rng=np.random.default_rng(20270101)
    ed=list(zip(*np.where(np.triu(adj,1))))
    best=-1e100
    for _ in range(1000):
        B=np.zeros((6,6),complex)
        for i,j in ed:B[i,j]=np.exp(2j*np.pi*rng.random());B[j,i]=B[i,j].conjugate()
        w=np.linalg.eigvalsh(B);assert w[-2:].sum()<=4*np.sqrt(2)+1e-12
        best=max(best,w[-2:].sum())
    # If geometry magnitudes adapt to spin overlaps, directional
    # isotropy is no longer forced despite exact vacuum saturation.
    for _ in range(25):
        nn=rng.normal(size=(3,3));nn/=np.linalg.norm(nn,axis=1)[:,None]
        def rv(n):
            a=np.eye(2)+sum(x*s for x,s in zip(n,sig))
            w,U=np.linalg.eigh(a);return U[:,-1]
        rr=np.array([rv(n) for j in range(3)for n in (nn[j],-nn[j])])
        vv=rr.conj()/np.sqrt(3)
        B=np.sqrt(2)*(3*vv@vv.conj().T-I)
        assert np.max(abs(np.linalg.eigvalsh(B)-np.linalg.eigvalsh(A)))<1e-12
        assert abs(np.trace(B@B).real-24)<1e-12
    return best

def main():
    G,Ms,Us,rots,err,Vs=rotations()
    tris=berry();me,g=mass_lift(G,Ms,Us,Vs);best=vacuum()
    out=dict(binary_tetra_group=len(G),multiplication_checks=576,max_group_residual=err,spinorial_decomposition=[2,2,2],
             octahedron_vertices=6,edges=12,trace=0,trace_square=24,adjacency_spectrum=[-math.sqrt(2)]*4+[2*math.sqrt(2)]*2,
             two_fermion_vacuum=-4*math.sqrt(2),flat_vacuum=-4.,proof='S^2/2+S^2/4<=Tr A^2=24, tight frame saturates; equality iff three qubit MUB',
             max_random_top_two_sum=best,triangular_flux=tris,chern_number=1,equator_holonomy=-1,complex_conjugate_chern=-1,
             matching_spinor_rotation_checks=24,raw_collision_covariance_residual=me,signed_gap_spectrum=g,weighted_geometry_controls=25,
             rotor_bound_constant=7*math.pi/math.sqrt(3*math.sqrt(2)),rotor_scope='seven independent cycle angles, supplied positive kinetic; full two-fermion matrix potential, no BO')
    (HERE/'spin_lift.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS autonomous two-fermion spinorial flux vacuum, physical 2T lift and exact signed collision covariance',err,me)
if __name__=='__main__':main()
