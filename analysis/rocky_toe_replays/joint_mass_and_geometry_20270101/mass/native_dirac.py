"""Common cone on existing matching doublet, using the collision voltage words."""
import numpy as np,itertools as it, math,json
from pathlib import Path
from spatial import graph,edges,states,idx,sw,X,counts
HERE=Path(__file__).resolve().parent
def matching(e):
    u,v=edges[e];return min(e,edges.index(tuple(i for i in range(4)if i not in (u,v))))
Ms=sorted({matching(e)for e in range(6)})
def match_index(e):return Ms.index(matching(e))
def matching_projection():
    G,L,R,C=graph(True)
    S=np.zeros((96,27),int)
    for q,(v,e)in enumerate(states):
        a,b=counts(v,e);m=match_index(e);S[q,3*(3*a+b)+m]=1
    sizes=np.diag(S.T@S);O=S/np.sqrt(sizes)
    R9=C.T@R@C
    CS=np.diag(C.T@C)
    R9=R9/np.sqrt(CS[:,None]*CS[None,:])
    assert np.max(abs(R@O-O@np.kron(R9,np.eye(3))))<1e-12
    # Exact integer intertwining (unnormalized)
    Q=(S.T@R@S)//sizes[:,None];assert np.array_equal(R@S,S@Q)
    # The preexisting exchange Casimir separates the centered matching
    # two-dimensional irrep at eigenvalue 6, without an added mode.
    Ts=[];Us=[];I=np.eye(96,dtype=int)
    for j,k in it.combinations(range(4),2):
        p=list(range(4));p[j],p[k]=p[k],p[j]
        T=np.zeros_like(I);U=np.zeros((3,3),int)
        for q,(v,e)in enumerate(states):
            ee=edges.index(tuple(sorted(p[i]for i in edges[e])))
            T[idx[sw(v,j,k),ee],q]=1
            U[match_index(ee),match_index(e)]=1
        assert np.array_equal(T@S,S@np.kron(np.eye(9,dtype=int),U))
        Ts.append(T);Us.append(U)
    L0=sum(I-T for T in Ts)
    assert np.array_equal(L0@R,R@L0)
    assert np.array_equal(L0@S,S@np.kron(np.eye(9,dtype=int),6*np.eye(3,dtype=int)-2*np.ones((3,3),int)))
    U2=np.array([[1,1],[-1,1],[0,-2]],float)/np.sqrt(np.array([2,6]))
    assert np.max(abs(U2.T@U2-np.eye(2)))<1e-12
    V=O@np.kron(np.eye(9),U2)
    assert np.max(abs(L0@V-6*V))<1e-12
    assert np.max(abs(V.T@R@V-np.kron(R9,np.eye(2))))<1e-12
    # Other two states at L=6 are isolated under both R and R^T.
    w,U=np.linalg.eigh(L0);W=U[:,abs(w-6)<1e-9]
    A=(np.eye(96)-V@V.T)@W
    UU,sv,_=np.linalg.svd(A,full_matrices=False);Vextra=UU[:,sv>1e-9]
    assert Vextra.shape[1]==2
    assert max(np.linalg.norm(R@Vextra),np.linalg.norm(R.T@Vextra))<1e-11
    # Native matching transpositions with trace-zero angle 120 degrees.
    Ufirst=Us[0];Usecond=next(u for u in Us if not np.array_equal(u,Ufirst))
    A=U2.T@Ufirst@U2;B=U2.T@Usecond@U2
    Z=A;Y=(2*B+A)/np.sqrt(3);P=1j*Z@Y
    sigma=[Z,Y,P]
    for i,j in it.product(range(3),repeat=2):
        assert np.max(abs(sigma[i]@sigma[j]+sigma[j]@sigma[i]-2*np.eye(2)*int(i==j)))<1e-11
    assert all(np.max(abs(a.conj().T-a))<1e-12 for a in sigma)
    # Vacuum comparator: normalized filled negative band per record.
    vals=[]
    for u in (0,4,6,8,12):
        W=U[:,abs(w-u)<1e-9]
        g=np.linalg.svd(np.eye(W.shape[1])+3*W.T@R@W,compute_uv=False)
        vals.append(dict(exchange_eigenvalue=u,dimension=W.shape[1],vacuum_per_record=float(-g.mean())))
    assert min(vals,key=lambda v:v['vacuum_per_record'])['exchange_eigenvalue']==0
    # The V4 double transpositions fix each perfect matching, but are
    # the three nontrivial diagonal pi rotations of the actual tetrahedron.
    # Their spatial fixed-subspace intersection is zero, excluding an
    # intertwiner from the physical vector rep to the matching adjoint.
    rots=[]
    for p in ((1,0,3,2),(2,3,0,1),(3,2,1,0)):
        assert all(matching(edges.index(tuple(sorted(p[i]for i in e))))==matching(j)for j,e in enumerate(edges))
        Q=X.T@X[list(p)]//4
        assert np.array_equal(X@Q,X[list(p)])
        rots.append(Q)
    assert np.linalg.matrix_rank(np.concatenate([r-np.eye(3,dtype=int)for r in rots],axis=0))==3
    # Vacuum after projected actual hopping on the FCC Brillouin zone.
    # This is not the engineered native_Dirac Hamiltonian.
    frames=[U[:,abs(w-u)<1e-9]for u in (0,4,6,8,12)]
    basis=np.array([[0,2,2],[2,0,2],[2,2,0]],int)
    grid=[]
    for n in (3,5,7):
        energies=[]
        for t in it.product(range(n),repeat=3):
            k=2*np.pi*np.linalg.solve(basis,np.array(t)/n)
            M=np.zeros((96,96),complex)
            for a,b,d,z in G:M[b,a]=z*np.exp(1j*np.dot(k,d))
            energies.append([-np.linalg.svd(np.eye(V.shape[1])+3*V.T@M@V,compute_uv=False).mean()for V in frames])
        av=np.mean(energies,axis=0)
        assert int(np.argmin(av))==0
        grid.append(dict(grid=n,energies_per_record=av.tolist()))
    return R9,sigma,vals,grid,[r.tolist()for r in rots]
def words():
    G,L,R,C=graph(True);adj=[[]for _ in states]
    for t,(a,b,d,z) in enumerate(G+L):
        d=np.array(d,int);adj[a].append((b,d,z,t+1));adj[b].append((a,-d,z,-t-1))
    E=[]
    for e,(i,j)in enumerate(edges):
        l=next(k for k in range(4)if k not in edges[e]);q0=idx[0,e]
        end=idx[(1<<j)|(1<<l),e];p1=idx[1<<i,e];p2=idx[1<<l,e]
        # actual four-edge path diamond, no scalar sign
        path=[q0,p1,end,p2,q0];delta=np.zeros(3,int);sign=1;word=[]
        for a,b in zip(path,path[1:]):
            q,d,z,t=next(x for x in adj[a]if x[0]==b);delta+=d;sign*=z;word.append(t)
        assert sign==1 and np.array_equal(delta,X[i]-X[j])
        # Connect each other raw state to q0. Conjugation cancels voltages
        # and signs. Sum of the 96 orthogonal diagonal path words is T_delta.
        paths={q0:()};stack=[q0]
        while stack:
            a=stack.pop(0)
            for b,d,z,t in adj[a]:
                if b not in paths:paths[b]=paths[a]+(t,);stack.append(b)
        assert len(paths)==96
        errs=[]
        dd=np.array([x[2]for x in G+L],int);sg=np.array([x[3]for x in G+L],int)
        def eval(w):
            d=sum((np.sign(t)*dd[abs(t)-1]for t in w),np.zeros(3,int))
            z=math.prod(int(sg[abs(t)-1])for t in w)
            return d,z
        maxlen=0
        for q,p in paths.items():
            w=tuple(-t for t in p[::-1])+tuple(word)+p
            d,z=eval(w);assert np.array_equal(d,delta) and z==1
            maxlen=max(maxlen,len(w))
        E.append(dict(edge=list(edges[e]),voltage=delta.tolist(),loop_word=word,conjugated_words=len(paths),maximum_length=maxlen))
    return E
def main():
    N,sig,vacs,grid,rots=matching_projection();rows=words()
    E=np.array([x['voltage']for x in rows])
    rng=np.random.default_rng(20270101)
    err=0.;low=[]
    for h in (0.,1.):
        g0=np.sort(np.linalg.svd(h*np.eye(9)+3*N,compute_uv=False))
        mom=[np.zeros(3)]+[rng.uniform(-np.pi,np.pi,3)for _ in range(24)]
        for k in mom:
            u=E@k
            v=E.T@np.sin(u)/16
            # Wilson from composed scalar second differences on six root
            # translations (all available from native diamond words).
            W=float(np.sum((1-np.cos(u))**2))
            D=(h+W)*np.eye(9)+3*N
            K=sum(x*a for x,a in zip(v,sig))
            H=np.block([[np.kron(np.eye(9),K),np.kron(D,np.eye(2))],
                        [np.kron(D.T,np.eye(2)),-np.kron(np.eye(9),K)]])
            g=np.linalg.svd(D,compute_uv=False)
            expected=np.sort(np.repeat(g*g+np.dot(v,v),4))
            e=float(np.max(abs(np.sort(np.linalg.eigvalsh(H)**2)-expected)))
            assert e<1e-9;err=max(err,e)
            if h==0 and np.max(np.abs(k)):
                assert W>0 and min(g)>0
        for k in (np.eye(3)*1e-3):
            u=E@k;v=E.T@np.sin(u)/16;W=np.sum((1-np.cos(u))**2)
            g=np.sort(np.linalg.svd((h+W)*np.eye(9)+3*N,compute_uv=False))
            slopes=(g[:3]**2+np.dot(v,v)-g0[:3]**2)/np.dot(k,k)
            assert np.max(abs(slopes-1))<.0001
            low.append(dict(h=h,curvatures=slopes.tolist()))
    out=dict(matching_count_invariant_dimension=27,centered_matching_dimension=18,full_exchange_spectrum_6_dimension=20,
             extra_isolated_count_dimension=2,shared_spectrum='two copies of signed 9D ladder',vacuum_comparator=vacs,actual_projected_FCC_vacuum_grid=grid,physical_V4_vector_rotations=rots,matching_adjoint_vector_intertwiner_dimension=0,
             translation_words=rows,pure_translation_conjugates=sum(r['conjugated_words']for r in rows),
             finite_hamiltonian_checks=50,max_squared_spectrum_residual=err,small_momentum_curvatures=low,
             scope='addressed partial path isometries, coherent linear sums, selected matching doublet, supplied spin frame and Wilson stencil; no extra raw propagating port, not autonomous')
    (HERE/'native_dirac.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS native doublet, 576 translation conjugates, three-dimensional common cone',err)
if __name__=='__main__':main()
