"""Native triality neutral-composite and equivariant frame constraint.
Exact integer sparse matrix Casimir certificate; no spectral fitting.
"""
import json
from itertools import combinations, permutations
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix, eye, kron

def native_tori():
    A=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
    edges=[(p,7+a) for a,s in enumerate(A) for p in sorted(s)]
    adj=[[v for v in range(14) if tuple(sorted((u,v))) in edges] for u in range(14)]
    def canon(v):
        v=tuple(v);w=v[::-1]
        return min([v[i:]+v[:i] for i in range(len(v))]+[w[i:]+w[:i] for i in range(len(v))])
    darts=[(u,v) for u in range(14) for v in adj[u]]
    didx={e:i for i,e in enumerate(darts)}
    nxt=[[didx[(v,adj[v][(adj[v].index(u)+s)%3])] for s in (1,-1)] for u,v in darts]
    tori={}
    for bits in range(1<<14):
        visited=set();cycles=[]
        for i in range(42):
            if i in visited:continue
            j=i;cyc=[]
            while j not in visited:
                visited.add(j);u,v=darts[j];cyc.append(u);j=nxt[j][(bits>>v)&1]
            if len(cyc)!=6:break
            cycles.append(canon(cyc))
        if len(cycles)==7:tori.setdefault(tuple(sorted(cycles)),[]).append(bits)
    assert len(tori)==8 and all(len(x)==2 for x in tori.values())
    tori=sorted(tori)
    return tori

def main():
    tori=native_tori()
    assert len(tori)==8
    I=np.eye(2,dtype=np.complex128)
    X=np.array([[0,1],[1,0]],complex)
    Y=np.array([[0,-1j],[1j,0]],complex)
    Z=np.diag([1,-1]).astype(complex)
    def kp(seq):
        z=np.ones((1,1),complex)
        for a in seq:z=np.kron(z,a)
        return z
    G=[kp([Z]*j+[p]+[I]*(3-j)) for j in range(4) for p in (X,Y)]
    even=[i for i in range(16) if i.bit_count()%2==0]
    odd=[i for i in range(16) if i.bit_count()%2]
    for i in range(8):
        for j in range(8):
            assert np.array_equal(G[i]@G[j]+G[j]@G[i],2*np.eye(16)*(i==j))
    M=eye(8,dtype=complex,format='csr')
    D=eye(512,dtype=complex,format='csr')
    def lift(A,B,C):return kron(kron(A,B,format='csr'),C,format='csr')
    C=csr_matrix((512,512),dtype=complex)
    bound=0
    def mul(A,B):
        nonlocal bound
        # The sum of absolute integral real/imaginary products at each
        # output is bounded by maximum row l1 times maximum entry l1.
        assert np.all(A.data.real==np.rint(A.data.real)) and np.all(A.data.imag==np.rint(A.data.imag))
        assert np.all(B.data.real==np.rint(B.data.real)) and np.all(B.data.imag==np.rint(B.data.imag))
        row=float(np.max(np.bincount(np.repeat(np.arange(A.shape[0]),np.diff(A.indptr)),weights=abs(A.data.real)+abs(A.data.imag),minlength=A.shape[0])))
        elem=float(np.max(abs(B.data.real)+abs(B.data.imag))) if B.nnz else 0
        bound=max(bound,row*elem)
        assert bound<2**53
        return A@B
    deriv=[[],[],[]]
    pair_gen=[[],[],[]]
    Js=[];trilinear=np.stack([g[np.ix_(even,odd)] for g in G]).ravel()
    assert np.vdot(trilinear,trilinear)==64
    for i,j in combinations(range(8),2):
        V=np.zeros((8,8),complex);V[i,j]=2;V[j,i]=-2
        B=G[i]@G[j]
        # uses dual of odd on trilinear via conjugation below (equivalent rep)
        KO=lift(csr_matrix(V),M,M)+lift(M,csr_matrix(B[np.ix_(even,even)]),M)+lift(M,M,csr_matrix(B[np.ix_(odd,odd)].conj()))
        assert np.max(np.abs(KO@trilinear))==0
        Js.append(KO)
        C-=mul(KO,KO)
        parts=[lift(csr_matrix(V),M,M),lift(M,csr_matrix(B[np.ix_(even,even)]),M),lift(M,M,csr_matrix(B[np.ix_(odd,odd)].conj()))]
        for a in range(3):
            deriv[a].append(parts[a]@trilinear)
            pair_gen[a].append(parts[(a+1)%3]+parts[(a+2)%3])
    # C is four times normalized quadratic Casimir, exact Gaussian integers.
    assert (C-C.getH()).nnz==0
    eig=[0,48,64,96]; mult=[]
    P=D
    for x in eig:P=mul(P,C-x*D)
    P.eliminate_zeros();assert P.nnz==0
    for x in eig:
        A=D;den=1
        for y in eig:
            if y!=x:A=mul(A,C-y*D);den*=x-y
        tr=A.diagonal().sum()
        assert tr.imag==0 and int(tr.real)%den==0
        mult.append(int(tr.real)//den)
        # Exact projector scaled by denominator, with entries <2^53.
        R=mul(A,A)-den*A;R.eliminate_zeros();assert R.nnz==0
        assert np.max(np.abs(A.data))<2**26
    assert mult==[1,56,105,350]
    # Explicit two adjoint copies in the derivative span of the tensor.
    DD=[np.array(d).T for d in deriv]
    for a in range(3):
        assert np.array_equal(C@DD[a],48*DD[a])
        for b in range(3):
            assert np.array_equal(DD[a].conj().T@DD[b],(64 if a==b else -32)*np.eye(28))
    assert np.array_equal(sum(DD),np.zeros_like(DD[0]))
    # Pair terms have just two Casimir eigenvalues 7 and 15; all symmetric
    # two-body invariants therefore reduce to an affine total Casimir.
    psum=csr_matrix((512,512),dtype=complex)
    for gens in pair_gen:
        Cpair=csr_matrix((512,512),dtype=complex)
        for k in gens:Cpair-=mul(k,k)
        Q=mul(Cpair-28*D,Cpair-60*D);Q.eliminate_zeros();assert Q.nnz==0
        psum+=60*D-Cpair
    Q=psum-(96*D-C);Q.eliminate_zeros();assert Q.nnz==0
    # Quartic in Lie generators parent whose lowest band is the two adjoints.
    # Alternative affine Casimir favors singlet, so the adjoint selection is a supplied interaction.
    parent=[(x//4-12)**2 for x in eig];assert parent==[144,0,16,144]
    # Nonidentity central elements labelled by their unique periodic triality rep.
    # The triplet tensor is central-neutral, as the three characters multiply to 1.
    chars=np.array([[1 if r==z else -1 for r in range(3)] for z in range(3)])
    assert np.all(np.prod(chars,axis=1)==1)
    pairs=list((r,z) for r in range(3) for z in range(3))
    allowed=[(r,z) for r,z in pairs if r!=z] # omitted character is negative
    # Symmetry-equivariant relation: -chi_r(z) = +1, not a preferred direction.
    adj=np.zeros((6,6),int)
    for i,a in enumerate(allowed):
        for j,b in enumerate(allowed):
            adj[i,j]=int(a!=b and (a[0]==b[0] or a[1]==b[1]))
    L=2*np.eye(6,dtype=int)-adj
    W=np.ones(6)
    assert np.array_equal(L@W,np.zeros(6))
    assert np.allclose(np.linalg.eigvalsh(L),[0,1,1,3,3,4])
    checks=0
    for p in permutations(range(3)):
        U=np.zeros((6,6),int)
        for k,(r,z) in enumerate(allowed):U[allowed.index((p[r],p[z])),k]=1
        assert np.array_equal(U@L,L@U);checks+=1
    # Bounded mixing can't cure collapse. At each small length bound lowest eig <= diagonal bad energy.
    # normalized prior leading winding coefficient C(nP,nA)=8*nP-7*nA.
    results={'native_unoriented_tori':len(tori),'native_clifford_checks':64,'trilinear_generator_checks':len(Js),'Casimir_eigenvalue_to_multiplicity':dict(zip([x//4 for x in eig],mult)),
      'Casimir_polynomial_residual_nnz':P.nnz,'maximum_exact_product_bound':int(bound),'derivative_overlap_blocks':9,'adjoint_band_derivative_rank':56,'pair_casimir_eigenvalues':[7,15],'pair_projector_sum_eigenvalues':[3,1.5,1,0],'frustration_free_neutral_pair_parent_ground_dim':350,'frustration_free_neutral_pair_parent_gap':1,'leading_C_with_pair_parent_band':8*(8+350)-7*16,'adjoint_band_parent_energies':parent,
      'adjoint_band_gap':16,'neutral_odd_fermion_dim':512,
      'leading_C_original_all_triality':8*8-7*16,'leading_C_with_one_neutral_adjoint':8*(8+28)-7*16,
      'leading_C_with_full_adjoint_band':8*(8+56)-7*16,
      'center_relation':chars.tolist(),'balanced_frame_sectors':allowed,
      'selector_laplacian_spectrum':[0,1,1,3,3,4],'equivariance_checks':checks,
      'limitations':'Exact internal composite representation and hard center-flag constraint, not derivation of their spatial binding or Casimir UV validity.'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results))
if __name__=='__main__':main()
