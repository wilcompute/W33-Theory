"""Five scoped physics/mathematics controls; numpy/scipy only."""
from pathlib import Path
from collections import Counter, deque
from itertools import product, combinations
import json
import numpy as np
from scipy.linalg import eigh
P=3
rng=np.random.default_rng(141223)
J=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
pairs=list(combinations(range(4),2))

def rank(A):
    A=np.asarray(A,dtype=int).copy()%3
    k=0
    for j in range(A.shape[1]):
        nz=np.flatnonzero(A[k:,j])
        if len(nz)==0: continue
        i=k+nz[0]; A[[k,i]]=A[[i,k]]
        A[k]=A[k]*int(A[k,j])%3
        mask=np.arange(len(A))!=k
        A[mask]=(A[mask]-A[mask,j,None]*A[k])%3
        k+=1
        if k==len(A): break
    return k

def wedge(v,w):
    return np.array([v[i]*w[j]-v[j]*w[i] for i,j in pairs])%3

def laminate(M):
    h=1/np.mean(1/M[:,2,2])
    b=np.mean(M[:,:2,2]/M[:,2,2,None],axis=0)
    S=np.mean(M[:,:2,:2]-M[:,:2,2,None]*M[:,None,2,:2]/M[:,2,2,None,None],axis=0)
    E=np.zeros((3,3)); E[:2,:2]=S+h*np.outer(b,b); E[:2,2]=E[2,:2]=h*b; E[2,2]=h
    return E

def gravity():
    z=np.arange(2048)*2*np.pi/2048
    Hs=[np.diag([1,-1,0]),np.diag([1,1,0]),np.array([[0,0,1],[0,0,2],[1,2,3]])]
    for _ in range(20):
        H=rng.normal(size=(3,3)); Hs.append((H+H.T)/2)
    errors=[]; examples=[]
    for H in Hs:
        H=H/max(1,np.linalg.norm(H,2))
        target=-np.linalg.det(H[:2,:2])/2
        es=[]
        for eps in [.02,.01,.005,.0025]:
            g=np.eye(3)+eps*np.cos(z)[:,None,None]*H
            M=np.sqrt(np.linalg.det(g))[:,None,None]*np.linalg.inv(g)
            actual=(np.linalg.det(laminate(M))-np.mean(np.linalg.det(M)))/eps**2
            es.append(float(actual))
        errors.append(abs(es[-1]-target))
        if len(examples)<3: examples.append({"target":target,"observed":es})
    assert max(errors)<1e-5
    # Curved compatible metric: A=diag(a(z),1,1); g=diag(1,1/a,1/a).
    a=1+.3*np.cos(z)
    M=np.zeros((len(z),3,3)); M[:,0,0]=1/a; M[:,1,1]=M[:,2,2]=1
    diff=np.linalg.det(laminate(M))-np.mean(np.linalg.det(M))
    assert abs(diff)<1e-12
    return {"weak_contrast_cases":len(Hs),"max_scaled_error":max(errors),"examples":examples,
            "curved_exact_det_residual":float(diff),"scalar_curvature_at_z0":-.3}

def local_duality():
    # Centered-difference curl on a periodic 3^3 lattice. One-particle
    # Hermitian Maxwell/Riemann-Silberstein model, not a compact gauge QFT.
    L=3; N=L**3; coords=list(product(range(L),repeat=3)); ids={x:i for i,x in enumerate(coords)}
    Ds=[]
    for j in range(3):
        D=np.zeros((N,N))
        for i,x in enumerate(coords):
            for s in [-1,1]:
                y=list(x); y[j]=(y[j]+s)%L; D[i,ids[tuple(y)]]+=s/2
        Ds.append(D)
    A,B,C=Ds; Z=np.zeros_like(A)
    curl=np.block([[Z,-C,B],[C,Z,-A],[-B,A,Z]])
    div=np.hstack(Ds); assert np.linalg.norm(div@curl)<1e-12
    sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1]); U=sy
    H0=np.kron(sy,curl); G=np.kron(np.eye(2),div)
    X=np.array([[0,1],[1,0]]); ZZ=np.diag([1,-1]); I=np.eye(2)
    # Two separate local odd couplings; support on adjacent derivative stencil.
    Os=[]
    for s in [0,1]:
        Q=np.zeros((3*N,3*N)); Q[[s,N+s,2*N+s],[s,N+s,2*N+s]]=1
        Os.append(.6*np.kron(sz,curl@Q@curl))
    dim=len(H0); I0=np.eye(dim); I4=np.eye(4); delta=5
    H=np.kron(I4,H0)-delta*np.kron(np.kron(X,I)+np.kron(I,X),I0)
    H+=np.kron(np.kron(ZZ,I),Os[0])+np.kron(np.kron(I,ZZ),Os[1])
    S=np.kron(np.kron(X,X),np.kron(U,np.eye(3*N)))
    sym=float(np.linalg.norm(H@S-S@H))
    # divergence subspace preserved, curl kernel exactly decoupled from all matter terms.
    assert sym<1e-12 and all(np.linalg.norm(G@O)<1e-12 for O in [H0,*Os])
    e,v=eigh(curl); K=v[:,abs(e)<1e-10]
    K=np.kron(np.eye(2),K)
    zero=float(max(np.linalg.norm(O@K) for O in [H0,*Os]))
    assert zero<1e-10
    # compare low-energy effective matrix with local second-order Schrieffer-Wolff.
    vals,vec=eigh(H,subset_by_index=[0,dim])
    V=np.kron(np.ones((4,1))/2,I0)
    R=vec[:,:dim]; P0=R@R.conj().T
    b,W=eigh(V.conj().T@P0@V); iso=P0@V@(W*b**(-.5))@W.conj().T
    eff=iso.conj().T@H@iso+2*delta*I0
    Ud=np.kron(U,np.eye(3*N))
    err=float(np.linalg.norm(eff@Ud-Ud@eff))
    approx=H0-sum(O@O for O in Os)/(2*delta)
    assert err<1e-8
    return {"lattice_sites":N,"full_dimension":len(H),"symmetry_residual":sym,
            "gauss_residual":float(max(np.linalg.norm(G@O) for O in [H0,*Os])),
            "curl_kernel_dimension":K.shape[1],"kernel_residual":zero,
            "low_cluster_gap":float(vals[dim]-vals[dim-1]),"effective_symmetry_residual":err,
            "SW_operator_error":float(np.linalg.norm(eff-approx,2)),
            "doublers_even_lattice":8}

def enriched():
    V=np.array(list(product(range(3),repeat=4)))
    E=np.eye(4,dtype=int); Omega=wedge(E[0],E[1])+wedge(E[2],E[3])
    cov=np.array([J[i,j] for i,j in pairs])%3
    assert cov@Omega%3==2
    trans=[(E+np.outer(v,J@v))%3 for v in V if np.any(v) and v[np.flatnonzero(v)[0]]==1]
    G=[np.column_stack([wedge(g[:,i],g[:,j]) for i,j in pairs]) for g in trans]
    assert all(np.array_equal(g@Omega%3,Omega%3) and np.array_equal(cov@g%3,cov) for g in G)
    # Exact cyclic span under transvection generators, caching independent subspace bases.
    hist=Counter()
    for v in product(range(3),repeat=6):
        if not any(v): continue
        basis=[np.array(v)]; k=0
        while k<len(basis) and len(basis)<6:
            for g in G:
                x=g@basis[k]%3
                if rank(np.array(basis+[x]))>len(basis): basis.append(x)
                if len(basis)==6: break
            k+=1
        hist[len(basis)]+=1
    assert hist=={1:2,5:242,6:484}
    # Gauge-invariant Gram configurations of 5 closed flux labels, full rank.
    # Fix the first four as a basis abstractly; the last is minus their sum.
    # An adjacent exchange sends (v_i,v_j) to (v_i+t(v_i+v_j), v_j-t(v_i+v_j)).
    F=np.column_stack([E,-np.ones(4,dtype=int)])%3
    def pf(v): return (v[0]*v[5]-v[1]*v[4]+v[2]*v[3])%3
    def mat(v):
        A=np.zeros((4,4),dtype=int)
        for x,(i,j) in zip(v,pairs): A[i,j]=x; A[j,i]=-x
        return A%3
    def key(A): return tuple(int(A[i,j]%3) for i,j in pairs)
    states=[v for v in product(range(3),repeat=6) if pf(v)]
    moves=[]
    for i in range(4):
        j=i+1
        for t in [1,2]:
            M=F.copy(); M[:,i]=(F[:,i]+t*(F[:,i]+F[:,j]))%3
            M[:,j]=(F[:,j]-t*(F[:,i]+F[:,j]))%3
            moves.append(M[:,:4])
    graph={v:set(key(m.T@mat(v)@m) for m in moves)-{v} for v in states}
    assert all(pf(v)==pf(w) for v in graph for w in graph[v])
    unseen=set(states); comps=[]
    while unseen:
        root=min(unseen); dist={root:0}; q=deque([root])
        while q:
            v=q.popleft()
            for w in graph[v]:
                if w not in dist: dist[w]=dist[v]+1; q.append(w)
        unseen-=set(dist)
        diameter=0
        for v in dist:
            d={v:0}; q=deque([v])
            while q:
                x=q.popleft()
                for y in graph[x]:
                    if y not in d: d[y]=d[x]+1; q.append(y)
            diameter=max(diameter,max(d.values()))
        comps.append({"size":len(dist),"pfaffian":pf(root),"diameter":diameter,
                      "root_shells":dict(sorted(Counter(dist.values()).items()))})
    # Each Gram state has the same full free-center capacity, but different noncommutation adjacency.
    edge_counts=Counter(int(np.count_nonzero(np.triu(F.T@mat(v)@F%3,1))) for v in states)
    return {"cyclic_span_histogram":dict(hist),"gram_states":len(states),"components":comps,
            "noncommutation_edge_counts":dict(edge_counts),"free_center_capacity":3**5}

def reed_muller():
    # Punctured F3^5, degree <=2. Every polynomial of degree <=8 sums to zero on F3^5.
    pts=np.array(list(product(range(3),repeat=5)),dtype=np.int64)[1:]
    monos=[a for a in product(range(3),repeat=5) if sum(a)<=2]
    M=np.array([np.prod(pts**np.array(a),axis=1)%3 for a in monos])
    assert len(monos)==21 and rank(M)==21
    # Every product of 1..4 evaluated basis monomials has sum -1 iff all are constants.
    checks=0
    for k in range(1,5):
        for ix in __import__('itertools').combinations_with_replacement(range(21),k):
            assert np.prod(M[list(ix)],axis=0).sum()%3==(2 if not any(ix) else 0)
            checks+=1
    # X logical witness 1-x1^2, Z logical witness support x1=0,1; x2 arbitrary; x3..5=0.
    xword=(1-pts[:,0]**2)%3
    zword=np.where(np.all(pts[:,2:]==0,axis=1)&(pts[:,0]!=2),np.where(pts[:,0]==0,1,2),0)
    assert np.count_nonzero(xword)==80 and np.count_nonzero(zword)==5
    assert np.all(M[1:]@zword%3==0) and M[0]@zword%3==2
    # Analytic GRM distances before puncture: d(C)=81, d(C^perp)=6; logical extends at origin.
    return {"n":242,"k":1,"dX":80,"dZ":5,"X_stabilizer_rank":20,"Z_stabilizer_rank":221,
            "monomial_product_checks":checks,"Z_witness_indices":np.flatnonzero(zword).tolist(),
            "Z_witness_values":zword[zword!=0].tolist(),"physical_gate_power":-1}
def exceptional():
    # E8 A2^4 decomposition from ternary tetracode C, using SU3 tensor factors.
    c1=np.array([1,1,1,0]); c2=np.array([0,1,-1,1]); C=[(a*c1+b*c2)%3 for a,b in product(range(3),repeat=2)]
    assert all(x@y%3==0 for x in C for y in C) and Counter(np.count_nonzero(x) for x in C)=={0:1,3:8}
    # Two Weyl pairs in SU3^4. Center commutators e1 and -(e2+e3) equal modulo C.
    e=np.eye(4,dtype=int); z=e[0]; z2=-e[1]-e[2]
    assert any(np.array_equal((z-z2)%3,c) for c in C) and not any(np.array_equal(z,c) for c in C)
    zeta=np.exp(2j*np.pi/3); X=np.roll(np.eye(3),1,axis=0); Z=np.diag(zeta**np.arange(3))
    I=np.eye(3)
    # For each group element, compute tensor-triple and adjoint characters
    # directly from factor traces; independent JS uses exact phase counts.
    chars={}
    for a,b,c,d,t in product(range(3),repeat=5):
        # X1^a Z1^b ; X2^c Z2^-d ; X3^c Z3^-d ; factor4 identity
        mats=[np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b)*zeta**t,
              np.linalg.matrix_power(X,c)@np.linalg.matrix_power(Z,(-d)%3),
              np.linalg.matrix_power(X,c)@np.linalg.matrix_power(Z,(-d)%3),I]
        tr=[np.trace(M) for M in mats]
        parts=[abs(x)**2-1 for x in tr]
        by=[sum(parts),0j,0j]
        for word in C[1:]:
            # C enumeration starts at zero; each nonzero word has three factors.
            val=1+0j
            for j,x in enumerate(word):
                if x==1: val*=tr[j]
                if x==2: val*=np.conj(tr[j])
            by[int(word[0])]+=val
        chars[a,b,c,d,t]=by
    dims=[int(round(x.real)) for x in chars[0,0,0,0,0]]
    assert dims==[86,81,81]
    # Character inner products with center-trivial 1D chars; all neutral.
    hist=Counter(); mult={}
    for q in product(range(3),repeat=4):
        v=sum(by[0]*zeta**(-sum(u*w for u,w in zip(q,g[:4]))) for g,by in chars.items())/243
        assert abs(v.imag)<1e-10 and abs(v.real-round(v.real))<1e-10
        hist[int(round(v.real))]+=1; mult[q]=int(round(v.real))
    assert hist=={14:1,8:8,1:8,0:64}
    # Schr characters vanish unless all four vector coordinates vanish.
    m=[]
    for k in [1,2]:
        v=sum(by[k]*9*zeta**(-k*g[4]) for g,by in chars.items() if not any(g[:4]))/243
        assert abs(v-9)<1e-10; m.append(int(round(v.real)))
    # invariant A2 factor4 plus 3 and conjugate3. Nonzero bracket between
    # fixed tensor triplets: two epsilon contractions on identity tensors = 2.
    eps=np.zeros((3,3,3),dtype=int)
    for i,j,k in product(range(3),repeat=3):
        if len({i,j,k})==3: eps[i,j,k]=(-1)**((i>j)+(i>k)+(j>k))
    contraction=np.einsum('ija,ijb->ab',eps,eps)
    assert np.array_equal(contraction,2*np.eye(3,dtype=int))
    return {"group_order":243,"center_sector_dimensions":dims,"neutral_character_multiplicity_histogram":dict(hist),
            "charged_schrodinger_multiplicities":m,"fixed_lie_dimension":mult[(0,0,0,0)],
            "fixed_A2_module_dimensions":[8,3,3],"epsilon_contraction":contraction.tolist(),
            "net_charged_adjoint_asymmetry":dims[1]-dims[2]}
def main():
    result={}
    for name,f in [("gravity",gravity),("local_duality",local_duality),("enriched",enriched),
                   ("reed_muller",reed_muller),("exceptional",exceptional)]:
        result[name]=f(); print(name,json.dumps(result[name]),flush=True)
    Path(__file__).with_name(Path(__file__).stem+"_results.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__": main()
