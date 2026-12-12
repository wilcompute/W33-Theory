"""Spin(10) x spin-SU2 quartic singlet: exact full four-particle spectrum,
single-particle Green function, and boundary relocation comparator."""
import numpy as np
from itertools import combinations,product
from scipy.sparse import coo_matrix,eye
from math import prod
from fractions import Fraction as F
import sympy as sp

def spin():
    I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
    def kron(ls):
        a=np.array([[1]])
        for x in ls:a=np.kron(a,x)
        return a
    G=[kron([Z]*i+[p]+[I]*(4-i)) for i in range(5) for p in (X,Y)];C=np.eye(32,dtype=complex)
    for g in G[1::2]:C=C@g
    idx=[k for k in range(32) if k.bit_count()%2==0];M=np.array([(C@g)[np.ix_(idx,idx)] for g in G])
    assert np.all(M==M.transpose(0,2,1))
    for a,b in product(range(10),repeat=2):
        assert np.array_equal(M[a].conj().T@M[b]+M[b].conj().T@M[a],2*(a==b)*np.eye(16))
    for a,b in combinations(range(10),2):
        T=(G[a]@G[b]/2)[np.ix_(idx,idx)]
        for k in range(10):assert np.array_equal(T.T@M[k]+M[k]@T,(k==a)*M[b]-(k==b)*M[a])
    pairs={}
    for a in range(10):
        for i,j in np.argwhere(M[a]):pairs.setdefault((int(i),16+int(j)),[]).append((a,M[a,i,j]))
    b2=list(combinations(range(32),2));ix={v:i for i,v in enumerate(b2)};b4=list(combinations(range(32),4));r=[];c=[];v=[]
    for col,occ in enumerate(b4):
        for i,j in combinations(range(4),2):
            for a,z in pairs.get((occ[i],occ[j]),[]):
                r.append(a*len(b2)+ix[tuple(x for k,x in enumerate(occ) if k not in (i,j))]);c.append(col);v.append((-1)**(i+j-1)*z)
    B=coo_matrix((v,(r,c)),shape=(10*len(b2),len(b4))).tocsr()
    K=B@B.conj().T;K.sum_duplicates();K.sort_indices();K.eliminate_zeros()
    D=K.shape[0];Id=eye(D,dtype=complex,format='csr')
    assert (K-K.conj().T).nnz==0
    norm=int(np.max(np.asarray((abs(K.real)+abs(K.imag)).sum(axis=1))));roots=[0,12,20,24,28,48]
    assert prod(norm+x for x in roots)<2**53 and D*norm**5<2**53
    T=Id.copy()
    for root in roots:
        T=T@(K-root*Id);T.sum_duplicates();T.sort_indices();T.eliminate_zeros()
    assert T.nnz==0
    moments=[D];T=Id.copy()
    for j in range(1,6):
        T=T@K;T.sum_duplicates();T.sort_indices();moments.append(int(T.diagonal().sum().real))
    mul=list(sp.Matrix([[r**j for r in roots] for j in range(6)]).inv()*sp.Matrix(moments))
    assert mul==[45,3885,630,210,189,1]
    u=np.zeros(D,complex)
    for p,aa in pairs.items():
        for a,z in aa:u[a*len(b2)+ix[p]]=z.conjugate()
    assert np.array_equal(K@u,48*u)
    psi=B.conj().T@u;normpsi=int(np.vdot(psi,psi).real);assert normpsi==7680
    ix4={v:i for i,v in enumerate(b4)};s=np.zeros(len(b4),complex)
    for j,occ in enumerate(b4):
        if not psi[j]:continue
        for i in occ:
            if i<16 or i-16 in occ:continue
            new=tuple(sorted((set(occ)-{i})|{i-16}));sg=(-1)**sum(i-16<x<i for x in occ);s[ix4[new]]+=sg*psi[j]
    assert not np.any(s)
    # One-particle Krylov eigenvectors, independently evaluate quartic action on k3/k5.
    def apply_pair(occ,v,creation=False):
        out={}
        for state,z0 in occ.items():
            if creation:
                for (a,b),z in v.items():
                    if a in state or b in state:continue
                    sg=(-1)**(sum(x<a for x in state)+sum(x<b for x in state));new=tuple(sorted(state+(a,b)))
                    out[new]=out.get(new,0)+sg*z.conjugate()*z0
            else:
                for i,j in combinations(range(len(state)),2):
                    z=v.get((state[i],state[j]),0)
                    if z:
                        new=tuple(x for k,x in enumerate(state) if k not in (i,j));out[new]=out.get(new,0)+(-1)**(i+j-1)*z*z0
        return {k:v for k,v in out.items() if v}
    ps={state:z for state,z in zip(b4,psi) if z};pm=[{} for _ in range(10)]
    for p,aa in pairs.items():
        for a,z in aa:pm[a][p]=z
    def applyK(v):
        out={}
        for p in pm:
            for state,z in apply_pair(apply_pair(v,p),p,True).items():out[state]=out.get(state,0)+z
        return {k:v for k,v in out.items() if v}
    checks=[]
    for mode in (0,5,15,16,21,31):
        for add in (False,True):
            v={}
            for state,z in ps.items():
                if (mode in state)==add:continue
                key=tuple(sorted(state+(mode,))) if add else tuple(x for x in state if x!=mode)
                v[key]=(-1)**sum(x<mode for x in state)*z
            lam=46 if add else 24
            assert applyK(v)=={k:lam*z for k,z in v.items()}
            w=int(sum(abs(z)**2 for z in v.values())+.5)
            assert w==(6720 if add else 960)
            checks.append(dict(mode=mode,addition=add,weight=str(F(w,normpsi)),quartic_eigenvalue=lam))
    # H=U(n-4)^2+mu(n-4)-sum B_a^dag B_a.
    # Each B_a contains 16 terms with norm<=1; total positive quartic norm <=2560.
    # For U=12000 and mu=(3U+83)/4 every other occupation sector has energy > -28.
    U=12000;mu=F(3*U+83,4)
    assert min(U*(n-4)**2+mu*(n-4)-2560 for n in range(33) if n!=4)>-28
    dp=U+2+mu;dm=U+24-mu
    assert dp==7*dm and -F(7,8)/dp+F(1,8)/dm==0
    return dict(full_four_particle_dimension=len(b4),pair_gram_dimension=D,roots=roots,multiplicities=list(map(int,mul)),
        full_four_particle_zero_multiplicity=int(len(b4)-sum(mul[1:])),gap=20,ground_state_support=int(np.count_nonzero(psi)),
        ground_norm_squared=normpsi,gaussian_integer_row_bound=norm,single_particle_checks=checks,green_zero=dict(U=U,mu=str(mu),addition_gap=str(dp),removal_gap=str(dm)))

def boundary_control():
    # Free chiral SSH/domain-wall comparator: removing last layer moves rather than removes its edge mode.
    out=[]
    for L in (6,8,12,16):
        vals=[]
        for n in (L,L-1):
            Q=.4*np.eye(n)-np.diag(np.ones(n-1),1)
            u,s,vh=np.linalg.svd(Q);a=abs(u[:,-1])**2;b=abs(vh[-1])**2
            assert {int(np.argmax(a)),int(np.argmax(b))}=={0,n-1}
            vals.append(dict(layers=n,edge_splitting=float(s[-1]),edge_positions=[int(np.argmax(a)),int(np.argmax(b))]))
        out.append(vals)
    return out
if __name__=='__main__':
    import json
    print(json.dumps(dict(spin10=spin(),boundary_relocation=boundary_control()),indent=2))
