"""Leading anomalous four-bath-fermion transfer through number-changing Spin10 cluster.
Full intermediate charge sectors, all 5-step virtual paths, no imposed self-energy."""
import numpy as np
from itertools import combinations,product
from collections import defaultdict
from functools import lru_cache
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import cg,LinearOperator
import json

def run():
    I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
    def kron(ls):
        a=np.array([[1]])
        for x in ls:a=np.kron(a,x)
        return a
    G=[kron([Z]*i+[p]+[I]*(4-i)) for i in range(5) for p in (X,Y)];C=np.eye(32,dtype=complex)
    for g in G[1::2]:C=C@g
    idx=[k for k in range(32) if k.bit_count()%2==0];M=np.array([(C@g)[np.ix_(idx,idx)] for g in G])
    w=[sum((1-2*((k>>(4-a))&1))*32**a for a in range(5)) for k in idx]*2
    terms=[[(i,16+j,M[a,i,j]) for i,j in product(range(16),repeat=2) if M[a,i,j]] for a in range(10)]
    Q=defaultdict(complex)
    for tt in terms:
        for (i,j,z),(k,l,v) in product(tt,repeat=2):
            a=(i,j,k,l)
            if len(set(a))!=4:continue
            s=(-1)**sum(a[u]>a[v] for u,v in combinations(range(4),2))
            Q[sum(1<<x for x in a)]+=s*(z*v).conjugate()
    assert all(z.imag==0 and z.real==int(z.real) for z in Q.values())
    Q={a:float(z.real) for a,z in Q.items() if z}
    assert all(sum(w[i] for i in range(32) if x>>i&1)==0 and (x&65535).bit_count()==2 for x in Q)
    norm=sum(z*z for z in Q.values());quartet=sorted(i for i in range(32) if max(Q,key=lambda x:abs(Q[x]))>>i&1)
    def sign(x,i):return (-1)**((x&((1<<i)-1)).bit_count())
    # all half-subsets up to 6 (8 particle total, spin zero to +/-2).
    half=[]
    for n in range(9):
        a=defaultdict(list)
        for occ in combinations(range(16),n):a[sum(w[i] for i in occ)].append(sum(1<<i for i in occ))
        half.append(a)
    @lru_cache(None)
    def sector(n,s):
        charge=-sum(w[i] for j,i in enumerate(quartet) if s>>j&1)
        spin=-sum((1 if i<16 else -1) for j,i in enumerate(quartet) if s>>j&1)
        assert (n+spin)%2==0
        up=(n+spin)//2;dn=n-up
        bs=[a|(b<<16) for q,aa in half[up].items() for a in aa for b in half[dn].get(charge-q,[])]
        ix={x:i for i,x in enumerate(bs)};r=[];c=[];v=[];ys={}
        for j,x in enumerate(bs):
            for a,tt in enumerate(terms):
                for i,k,z in tt:
                    if x>>i&1 and x>>k&1:
                        y=x^(1<<i);sg=sign(x,i)*sign(y,k);y^=1<<k
                        r.append(ys.setdefault((a,y),len(ys)));c.append(j);v.append(sg*z)
        D=len(bs);B=coo_matrix((v,(r,c)),shape=(len(ys),D)).tocsr()
        shift=12000*(n-4)**2+36083/4*(n-4)+48
        K=(diags(np.full(D,shift))-B.conj().T@B).real.tocsr()
        return bs,ix,K
    bs,ix,K=sector(4,0);g=np.array([Q.get(x,0) for x in bs])/np.sqrt(norm)
    assert abs(g@g-1)<1e-12 and np.linalg.norm(K@g)<1e-10
    # Prove uniqueness of the Spin10 x spin-SU2 invariant in Lambda^4(16 x 2).
    ann=[(G[2*i]+1j*G[2*i+1])/2 for i in range(5)]
    root=[ann[i].conj().T@ann[i+1] for i in range(4)]+[ann[3].conj().T@ann[4].conj().T]
    ops=[]
    for R in root:
        R=R[np.ix_(idx,idx)];assert not np.any(R.imag)
        ops.append([(int(i)+s,int(j)+s,int(R[i,j].real)) for i,j in np.argwhere(R) for s in (0,16)])
    ops.append([(i,i+16,1) for i in range(16)])
    Arows={};qv=np.array([int(Q.get(x,0)) for x in bs],dtype=np.int64)
    for a,op in enumerate(ops):
        for j,x in enumerate(bs):
            for i,k,z in op:
                if x>>k&1 and not x>>i&1:
                    y=x^(1<<k);sg=sign(x,k)*sign(y,i);y|=1<<i
                    row=Arows.setdefault((a,y),np.zeros(len(bs),dtype=np.int64));row[j]+=sg*z
    assert all(r@qv==0 for r in Arows.values())
    basis={};p=1009
    for r in Arows.values():
        r=r%p
        for i,v in basis.items():r=(r-r[i]*v)%p
        nz=np.flatnonzero(r)
        if len(nz):
            i=int(nz[0]);basis[i]=r*pow(int(r[i]),-1,p)%p
    assert len(basis)==len(bs)-1
    bs2,ix2,K2=sector(4,15);g2=np.array([Q.get(x,0) for x in bs2])/np.sqrt(norm)
    assert np.linalg.norm(K2@g2)<1e-10
    def hop(n,s,j,v):
        a,_,_=sector(n,s);b,ix,_=sector(n-1,s|1<<j);out=np.zeros(len(b));i=quartet[j]
        ss=(-1)**(n-1+(s&((1<<j)-1)).bit_count())
        for x,z in zip(a,v):
            if z and x>>i&1:out[ix[x^(1<<i)]]+=ss*sign(x,i)*z
        return out
    def quart(n,s,v):
        a,_,_=sector(n,s);b,ix,_=sector(n+4,s);out=np.zeros(len(b))
        for x,z in zip(a,v):
            if not z:continue
            for y,q in Q.items():
                if x&y:continue
                yy=y;sg=1
                while yy:
                    a1=yy&-yy;yy^=a1;sg*=sign(x,a1.bit_length()-1)
                out[ix[x|y]]+=sg*q*z
        return out
    residual=[]
    def resolve(n,s,v):
        _,_,K=sector(n,s)
        if not np.any(v):return v
        P=LinearOperator(K.shape,matvec=lambda x:x/K.diagonal())
        x,info=cg(K,-v,M=P,rtol=2e-12,atol=0,maxiter=300)
        assert info==0;residual.append(float(np.linalg.norm(K@x+v)/np.linalg.norm(v)))
        return x
    A={0:g};B={};final=None
    for s in sorted(range(16),key=int.bit_count):
        k=s.bit_count();n=4-k
        if k:A[s]=resolve(n,s,sum(hop(n+1,s^(1<<j),j,A[s^(1<<j)]) for j in range(4) if s>>j&1))
        v=quart(n,s,A[s])
        for j in range(4):
            if s>>j&1:v+=hop(n+5,s^(1<<j),j,B[s^(1<<j)])
        if k<4:B[s]=resolve(n+4,s,v)
        else:final=float(g2@v)
    assert abs(final)>1e-20
    return dict(quartic_creation_terms=len(Q),quartic_vacuum_norm_squared=norm,quartet=quartet,quartet_ground_amplitude=float(Q[sum(1<<i for i in quartet)]/np.sqrt(norm)),
        intermediate_sectors=[dict(n=n,bath_mask=s,dimension=len(sector(n,s)[0])) for s in range(16) for n in (4-s.bit_count(),8-s.bit_count())],
        max_relative_resolvent_residual=max(residual),leading_eps_t4_coefficient=final,quartic_invariant_dimension=1,root_matrix_modular_rank=len(basis),effective_Bdag_squared_coefficient=final/Q[sum(1<<i for i in quartet)],
        scope='leading degenerate effective off-diagonal vacuum to specified four-orbital bath state; full symmetry of identical 32-channel hopping and quartic invariant, no full Z4 slab spectrum')
if __name__=='__main__':print(json.dumps(run(),indent=2))
