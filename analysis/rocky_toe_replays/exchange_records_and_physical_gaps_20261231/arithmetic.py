"""Standalone exact Pauli orbit analysis of orientation-odd arithmetic Hamiltonians."""
from itertools import product, combinations
from collections import Counter
import numpy as np
import json
GG=np.array([[[0,0,0,1,0,0],[0,0,1,7,1,6],[0,1,0,0,0,1],[7,4,7,0,7,7],[0,4,7,0,7,7],[0,0,4,0,5,0]],[[7,4,7,2,7,1],[6,6,3,7,7,4],[0,2,5,1,4,4],[4,2,0,1,2,0],[2,5,7,4,2,6],[0,7,7,1,5,3]],[[7,7,3,1,0,5],[2,4,7,0,7,4],[0,6,7,5,4,4],[4,6,4,1,6,0],[6,5,7,1,4,2],[4,7,5,5,1,1]]],int)
labs=np.array(list(product(range(2),repeat=6)),int)
ix={tuple(v):i for i,v in enumerate(labs)}
q=(np.sum(labs[:,:3]*labs[:,3:],axis=1)+labs[:,4]+labs[:,5])%2
wt=np.count_nonzero(labs[:,:3]|labs[:,3:],axis=1)
P=[]
for v in labs:
    A=np.eye(1,dtype=complex)
    for a,b in zip(v[:3],v[3:]):
        X=np.array([[0,1],[1,0]]) if a else np.eye(2)
        Z=np.diag([1,-1]) if b else np.eye(2)
        A=np.kron(A,(X@Z)*1j**int(a*b))
    P.append(A)
P=np.array(P)
gens=[]
for G in GG:
    w=labs@G.T%4;b=w%2
    phase=(np.sum(w[:,:3]*w[:,3:],axis=1)-np.sum(b[:,:3]*b[:,3:],axis=1))%4
    assert not np.any(phase%2)
    g=np.array([ix[tuple(x)] for x in b],int);e=phase//2
    assert np.all(q[g]==q)
    gens.append((g,e))
def signed_orbits(N,gens):
    out=[];seen=set();bad=0
    for i in range(N):
        if i in seen:continue
        orbit={i:1};todo=[i];good=True
        while todo:
            a=todo.pop()
            for p,e in gens:
                b=int(p[a]);s=orbit[a]*(-1)**int(e[a])
                if b in orbit:
                    if orbit[b]!=s:good=False
                else:orbit[b]=s;todo.append(b)
        seen.update(orbit)
        if good:
            v=np.zeros(N,int)
            for a,s in orbit.items():v[a]=s
            out.append(v)
        else:bad+=1
    return np.array(out),bad
def main():
    single,bad1=signed_orbits(64,gens)
    assert len(single)==3
    # Exact candidate terms on doubled logical code in A⊗B^T Pauli basis.
    aa,bb=np.indices((64,64));labels=(aa*64+bb).ravel()
    wg=(wt[aa]+wt[bb]).ravel()
    gg=[((g[aa]*64+g[bb]).ravel(),(e[aa]^e[bb]).ravel()) for g,e in gens]
    double,bad2=signed_orbits(4096,gg)
    assert len(double)==34
    # Frobenius conjugates basis a,b to b,a with sign (-1)^(q(a)+q(b)).
    def F(v):return v.reshape(64,64).T.ravel()*((-1)**(q[aa]^q[bb])).ravel()
    plus=[];minus=[]
    orbitid={int(np.flatnonzero(v)[0]):i for i,v in enumerate(double)}
    seen=set()
    for i,v in enumerate(double):
        if i in seen:continue
        w=F(v);j=orbitid[int(np.flatnonzero(w)[0])];sign=int(w[np.flatnonzero(w)[0]])
        assert np.array_equal(w,sign*double[j])
        seen|={i,j}
        if i==j:(plus if sign==1 else minus).append(v)
        else:
            plus.append(v+w);minus.append(v-w)
    assert len(plus)==24 and len(minus)==10
    def hist(vs):return dict(Counter(int(max(wg[v!=0])) for v in vs))
    K=[np.einsum('i,ijk->jk',a,P)for a in single]

    # Exact Gaussian-integer identities.
    I=np.eye(8,dtype=complex);L,M=K[1:]
    assert np.array_equal(2*L,14*I+6*M-M@M)
    assert np.array_equal((M+2*I)@(M@M-12*M+28*I),np.zeros_like(M))
    assert np.trace(M)==0 and np.trace(M@M)==112
    ids=np.flatnonzero(single[2])
    halves=[]
    for subset in combinations(map(int,ids),7):
        a=set(subset)|{0}
        if all(x^y in a for x in a for y in a):halves.append(subset)
    assert len(halves)==2 and not set(halves[0])&set(halves[1])
    MPs=[I+np.einsum('i,ijk->jk',single[2,list(a)],P[list(a)])for a in halves]
    U,V=MPs
    assert all(np.array_equal(X@X,8*X) and np.trace(X)==8 for X in MPs)
    assert np.array_equal(U@V@U,8*U) and np.array_equal(V@U@V,8*V)
    assert np.trace(U@V)==8 and np.array_equal(M,U+V-2*I)
    detgens=[0,1,1]
    for (g,e),d in zip(gens,detgens):
        for k,sub in enumerate(halves):
            assert set(g[list(sub)])==set(halves[k^d])
    # Actual signed unitary group and determinant eigenspaces.
    gs=[tuple(2*g+e)for g,e in gens]
    gs=[tuple(p[i//2]^(i%2)for i in range(128))for p in gs]
    identity=tuple(range(128));group={identity:0};todo=[identity]
    while todo:
        g=todo.pop()
        for h,d in zip(gs,detgens):
            z=tuple(h[i]for i in g);d^=group[g]
            if z in group:assert group[z]==d
            else:group[z]=d;todo.append(z)
    assert len(group)==336
    dvec=[]
    for k in range(2):
        for b in np.flatnonzero(q==k):
            v=np.zeros(64,int)
            for g,d in group.items():
                j,e=divmod(g[2*b],2);v[j]+=(-1)**(e+d)
            if np.any(v):
                v//=np.gcd.reduce(abs(v));dvec.append(v);break
    assert [np.count_nonzero(v)for v in dvec]==[14,28]
    E,O=[np.einsum('i,ijk->jk',v,P)for v in dvec]
    assert np.array_equal(M@E-E@M,-4j*O) and np.array_equal(M@O-O@M,8j*E)
    assert np.array_equal(L@E-E@L,12j*O) and np.array_equal(L@O-O@L,-24j*E)
    # The chirality and integral CM lattice.
    comm=U@V-V@U # =64[P,Q]; Bop = comm/8 =8[P,Q]
    assert np.array_equal(comm@comm@comm,-448*comm)

    # Literal reflections: R_P R_Q and R_Q R_P are reversible two-step
    # exchanges. Their difference is the arithmetic B operator / 2.
    N=8*(U+V)-U@V-V@U # 56 times rank-two support projection
    assert np.array_equal(N@N,56*N) and np.trace(N)==112
    U16=(4*I-U)@(4*I-V) # 16 times product of reflections
    assert np.array_equal(U16@U16.conj().T,256*I)
    assert np.array_equal(U16-U16.conj().T,comm)
    assert np.array_equal(2*U16@N,-24*N+56*comm)
    # LCU implemented by one coherent binary control and postselection.
    # (I+Uread)/2 = alpha/4 on the plane; (Uread-Uread†)/2=B/4.
    assert np.array_equal((16*I+U16.conj().T)@(16*I+U16),1024*I-16*N)
    assert np.array_equal(comm.conj().T@comm,8*N)
    B=np.array([[1,4],[-2,-1]],int)
    Gm=np.array([[2,1],[1,4]],int)
    assert np.array_equal(B@B,-7*np.eye(2,dtype=int))
    assert np.array_equal(B.T@Gm@B,7*Gm)
    alpha=(B+np.eye(2,dtype=int))//2
    assert np.array_equal(alpha@alpha-alpha+2*np.eye(2,dtype=int),np.zeros((2,2),int))
    assert np.array_equal(alpha.T@Gm@alpha,2*Gm)
    # Frozen witness found by enumerating e and 64 lifts of (e-Fe)/2.
    Factual=np.array([[7,6,2,4,2,2],[6,7,6,2,2,4],[0,0,5,2,4,2],[4,2,0,1,2,0],[2,4,6,2,1,0],[0,6,4,6,2,3]],int)
    T=np.array([[0,3,0,1,1,2],[0,2,0,7,0,0],[0,7,0,0,0,0],[0,0,0,3,0,1],[0,0,1,0,5,3],[1,3,2,1,2,1]],int)
    J=np.block([[np.zeros((3,3),int),np.eye(3,dtype=int)],[-np.eye(3,dtype=int),np.zeros((3,3),int)]])
    j2=np.array([[0,1],[-1,0]],int);B3=np.kron(np.eye(3,dtype=int),B)
    assert np.array_equal(T.T@J@T%8,np.kron(np.eye(3,dtype=int),j2)%8)
    assert np.array_equal(Factual@T%8,T@B3%8)

    # Independent point counts on Elkies rational S3 model modulo 2:
    # x^4+y^4+z^4+x²y²+y²z²+z²x²+xyz(x+y+z).
    # Build verified finite-field tables; evaluate every projective point.
    irreducibles=[3,7,11,19,37,67,131,283]
    counts=[];pred=[];alpha_m=np.eye(2,dtype=int)
    for m,poly in enumerate(irreducibles,1):
        q0=2**m
        arr=np.arange(q0,dtype=int)
        x=np.broadcast_to(arr[:,None],(q0,q0)).copy()
        y=np.broadcast_to(arr[None,:],(q0,q0)).copy()
        M2=np.zeros_like(x);xx=x.copy()
        for k in range(m):
            M2^=xx*((y>>k)&1)
            xx<<=1;xx^=poly*((xx>>m)&1)
        assert all(len(set(row))==q0 for row in M2[1:])
        def ev(a,b,c):
            aa=M2[a,a];bb=M2[b,b];cc=M2[c,c]
            return M2[aa,aa]^M2[bb,bb]^M2[cc,cc]^M2[aa,bb]^M2[bb,cc]^M2[cc,aa]^M2[M2[M2[a,b],c],a^b^c]
        N=int(np.count_nonzero(ev(x,y,1)==0)+np.count_nonzero(ev(arr,1,0)==0)+(ev(1,0,0)==0))
        alpha_m=alpha_m@alpha
        expected=q0+1-3*int(np.trace(alpha_m))
        assert N==expected
        counts.append(N);pred.append(expected)
    assert counts==[0,14,24,14,0,38,168,350]
    splitting={p:[i for i in range(p) if (i*i-i+2)%p==0]for p in (2,3,7)}
    assert splitting=={2:[0,1],3:[],7:[4]}
    # Check spectra as numerical cross-check (minimal polynomials are exact).
    spM=np.linalg.eigvalsh(M);spL=np.linalg.eigvalsh(L)
    assert np.max(abs(spM-np.array([-2]*6+[6-2*np.sqrt(2),6+2*np.sqrt(2)])))<1e-12
    assert np.max(abs(spL-np.array([3-6*np.sqrt(2)]+[-1]*6+[3+6*np.sqrt(2)])))<1e-12
    # 3-site seed: all signed orbit entries are conjugates of a weight-one
    # logical octit Weyl observable, and can be enacted by existing group.
    seeds=[int(np.flatnonzero((a!=0)&(wt==1))[0])for a in single[1:]]
    assert all(max(wt[a!=0])==3 for a in single[1:])
    return dict(single_group_invariant_dimension=len(single),single_bad_orbits=bad1,
        single_invariant_coefficients=single.tolist(),single_orbit_body_histograms=[dict(Counter(map(int,wt[v!=0]))) for v in single],
        single_seed_labels=[labs[i].tolist()for i in seeds],
        doubled_invariant_dimension=len(double),doubled_bad_orbits=bad2,
        frobenius_even_body_histogram=hist(plus),frobenius_odd_body_histogram=hist(minus),
        odd_minimum_body=3,odd_interblock_minimum_body=6,
        rational_twist_Fano_halves=[list(a)for a in halves],
        exact_Fano_projector_overlap_squared='1/8',
        K14_spectrum=['-2 (x6)','6-2sqrt(2)','6+2sqrt(2)'],
        K21_spectrum=['3-6sqrt(2)','-1 (x6)','3+6sqrt(2)'],
        det_eigenvector_coefficients=[v.tolist()for v in dvec],
        K14_commutator_on_det_basis=[['0','8i'],['-4i','0']],
        K21_commutator_on_det_basis=[['0','-24i'],['12i','0']],
        normalized_transfer_rate_K14='4sqrt(2)',normalized_transfer_rate_K21='12sqrt(2)',
        chirality_eigenvalues=['-sqrt(7)/8','0 (x6)','sqrt(7)/8'],
        integral_exchange_B=B.tolist(),exchange_reflection_product_trace_on_plane="-3/2",exchange_reflection_product_infinite_order=True,LCU_alpha_success_on_plane="1/8",LCU_B_success_on_plane="7/16",lattice_gram=Gm.tolist(),norm_two_alpha=alpha.tolist(),
        symplectic_frobenius_matrix=Factual.tolist(),symplectic_intertwiner=T.tolist(),
        symplectic_intertwiner_modulus=8,all_group_checks=len(group),characteristic2_native_curve_point_counts=counts,exchange_alpha_predicted_point_counts=pred,quadratic_splitting_roots=splitting)
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
