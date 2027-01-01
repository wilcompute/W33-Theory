"""Sharp finite-record locality leakage bound and native apartment saturating frames.
Independently constructs the Fano and symplectic generalized quadrangle incidence.
"""
from itertools import product,combinations
from collections import Counter
from pathlib import Path
from fractions import Fraction
import numpy as np,json
from scipy.sparse import csr_matrix

def proj(q,d):
    return [a for a in product(range(q),repeat=d)if next((x for x in a if x),0)==1]
def plane(q):
    P=proj(q,3)
    return np.array([[int(sum(u*v for u,v in zip(a,b))%q==0)for b in P]for a in P],np.int64)
def symplectic(q):
    P=np.array(proj(q,4));ix={tuple(x):i for i,x in enumerate(P)};L=set()
    for i,j in combinations(range(len(P)),2):
        u,v=P[i],P[j]
        if int(u[0]*v[2]+u[1]*v[3]-u[2]*v[0]-u[3]*v[1])%q:continue
        mem=set()
        for s,t in product(range(q),repeat=2):
            if not(s or t):continue
            v0=(s*u+t*v)%q;k=next(x for x in v0 if x)
            mem.add(ix[tuple(v0*pow(int(k),-1,q)%q)])
        assert len(mem)==q+1;L.add(tuple(sorted(mem)))
    return np.array([[int(i in l)for l in sorted(L)]for i in range(len(P))],np.int64)

def apartment_matrix(B,length):
    n=len(B);E=[(int(i),int(j+n))for i,j in zip(*np.nonzero(B))];v=2*n
    D=np.zeros((v,len(E)),np.int64);nbr=[[]for _ in range(v)]
    for e,(i,j)in enumerate(E):
        D[i,e]=-1;D[j,e]=1;nbr[i].append((j,e,1));nbr[j].append((i,e,-1))
    out=[]
    def dfs(a,b,used,path):
        if len(path)==length-1:
            for t,e,sg in nbr[b]:
                if t==a and used[1]<used[-1]:
                    c=np.zeros(len(E),np.int64)
                    for f,s in path+[(e,sg)]:c[f]=s
                    out.append(c)
            return
        for t,e,sg in nbr[b]:
            if t>a and t not in used:dfs(a,t,used+[t],path+[(e,sg)])
    for a in range(v):dfs(a,a,[a],[])
    C=np.array(out)
    assert np.all(D@C.T==0)
    return C,D

def rankmod(A,p):
    A=np.array(A,dtype=np.int64)%p;r=0
    for j in range(A.shape[1]):
        nz=np.flatnonzero(A[r:,j])
        if not len(nz):continue
        i=r+int(nz[0]);A[[r,i]]=A[[i,r]];row=A[r]*pow(int(A[r,j]),-1,p)%p
        factors=A[:,j].copy();A=(A-factors[:,None]*row)%p;A[r]=row
        r+=1
        if r==len(A):break
    return r

def native(B,l,p):
    C,D=apartment_matrix(B,l)
    n=C.shape[1]-D.shape[0]+1;m=C.shape[0]
    S=csr_matrix(C);F=(S.T@S).toarray();G=(S@S.T).toarray();k=m*l//n
    assert m*l==n*k
    assert np.array_equal(F@F,k*F) and np.trace(F)==m*l
    assert np.all(np.diag(G)==l)
    # exact sum over all ordered unequal pairs, both Q_i-P_j and P_i-Q_j
    total=Fraction(2*(int(np.sum(G*G))-m*l*l),l*l)
    bound=2*Fraction(m*(m-n),n)
    assert total==bound
    maxoff=int(np.max(abs(G-l*np.eye(m,dtype=np.int64))))
    hist=Counter(abs(int(x))for x in G[np.triu_indices(m,1)])
    # Pauli lift: cycle subspace remains nondegenerate over p, and all apartment pairs
    # have same invertible self-pairing l.
    assert l%p and k%p and rankmod(F,p)==rankmod(C,p)==n
    # G^2=kG and nondegenerate image give rank(G mod p)=n without dense elimination.
    gramsq=(S@F)@S.T
    assert np.array_equal(gramsq,k*G)
    nonzero=int(np.count_nonzero(np.triu(G%p,1)))
    return dict(physical_pairs=n,apartment_probes=m,cycle_length=l,frame_constant=k,
                all_offsite_squared=str(total),sharp_lower_bound=str(bound),
                mean_mixed_offsite_squared=str(Fraction(m-n,n*(m-1))),
                max_mixed_overlap=str(Fraction(maxoff,l)),pair_abs_integer_overlap_hist={str(k):v for k,v in sorted(hist.items())},
                finite_Pauli_prime=p,modular_cycle_rank=n,full_probe_symplectic_rank=2*n,
                irreducible_Hilbert_dimension=str(p**n),noncommuting_mod_p_pairs=nonzero,
                commuting_mod_p_pairs=int(m*(m-1)//2-nonzero))

def general():
    rng=np.random.default_rng(144);out=[]
    for n,m in [(2,5),(3,7),(4,10),(6,14)]:
        vals=[]
        for test in range(16):
            R=rng.normal(size=(2*m,2*n))
            pb=lambda x,y:x[:n]@y[n:]-x[n:]@y[:n]
            for i in range(m):
                v=pb(R[2*i],R[2*i+1]);R[2*i+1]/=v
            A=R[:,:n]@R[:,n:].T-R[:,n:]@R[:,:n].T
            cross=A.copy()
            for i in range(m):
                assert abs(A[2*i,2*i+1]-1)<1e-10
                cross[2*i:2*i+2,2*i:2*i+2]=0.
            norm=float(np.sum(cross*cross));bound=2*m*(m/n-1)
            assert norm+1e-10>=bound
            vals.append(norm/bound)
        # Saturation by k independent copies, where M divisible by N.
        d=3*n;U=np.tile(np.eye(n),(3,1));G=U@U.T
        assert 2*(np.sum(G*G)-d)==2*d*(d/n-1)
        out.append(dict(n=n,m=m,random_trials=16,minimum_ratio=min(vals),duplicate_frame_pairs=d,saturation=True))
    return out

if __name__=='__main__':
    out=dict(heawood=native(plane(2),6,5),W33=native(symplectic(3),8,3),general_controls=general(),
            theorem='For M disjoint probe pairs with local canonical brackets 1 in N continuous canonical pairs, total squared offsite Poisson entries >= 2M(M/N-1).')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(out)
