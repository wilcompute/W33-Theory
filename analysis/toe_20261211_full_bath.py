"""Spin(10) x spin-SU2 symmetric full 32-orbital dynamical bath.
Exact charge-sector construction, sixth-order Rayleigh-Schrodinger response."""
import numpy as np
from itertools import combinations,product
from collections import defaultdict
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import cg,LinearOperator,eigsh
from scipy.linalg import eigh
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
    weights=np.array([[1-2*((k>>(4-a))&1) for a in range(5)]+[s] for s in (1,-1) for k in idx],int)
    wt=[sum(int(x)*32**i for i,x in enumerate(v)) for v in weights]
    # Pack exact doubled Cartan and spin charges, no collisions for <=5 particles.
    subs=[]
    for n in range(6):
        a=defaultdict(list)
        for occ in combinations(range(32),n):a[sum(wt[i] for i in occ)].append(sum(1<<i for i in occ))
        subs.append(a)
    terms=[[(i,16+j,M[a,i,j]) for i,j in product(range(16),repeat=2) if M[a,i,j]] for a in range(10)]
    def sign(mask,i):return (-1)**((mask&((1<<i)-1)).bit_count())
    def build(n):
        target=(n-4)*wt[0];bs=[]
        for nc in range(n+1):
            for q,cs in subs[nc].items():
                for c in cs:
                    for b in subs[n-nc].get(target-q,[]):bs.append(c|(b<<32))
        ix={x:i for i,x in enumerate(bs)};D=len(bs);r=[];c=[];v=[];ys={};dd=[]
        for j,x in enumerate(bs):
            nc=(x&0xffffffff).bit_count();dd.append(12000*(nc-4)**2+36083/4*(nc-4))
            for a,tt in enumerate(terms):
                for i,k,z in tt:
                    if x>>i&1 and x>>k&1:
                        y=x^(1<<i);sg=sign(x,i)*sign(y,k);y^=1<<k
                        r.append(ys.setdefault((a,y),len(ys)));c.append(j);v.append(sg*z)
        B=coo_matrix((v,(r,c)),shape=(len(ys),D)).tocsr()
        H=(diags(dd)-B.conj().T@B).real.tocsr()
        r=[];c=[];v=[]
        for j,x in enumerate(bs):
            diff=(x^(x>>32))&0xffffffff
            while diff:
                a=diff&-diff;i=a.bit_length()-1;diff^=a
                y=x^a^(a<<32);s=(-1)**((x&(((1<<(i+32))-1)^((1<<(i+1))-1))).bit_count())
                r.append(ix[y]);c.append(j);v.append(s)
        T=coo_matrix((v,(r,c)),shape=(D,D)).tocsr();assert (T-T.T).nnz==0
        b0=0 if n==4 else 1;inds=[j for j,x in enumerate(bs) if x>>32==b0]
        ev,V=eigh(H[inds][:,inds].toarray(),subset_by_index=[0,1]);assert np.allclose(ev,[-48,-28])
        g=np.zeros(D);g[inds]=V[:,0]
        assert np.linalg.norm(H@g+48*g)<1e-8
        return bs,H,T,g
    rows=[];systems=[]
    for n in (4,5):
        bs,H,T,g=build(n);D=len(bs);K=H+48*diags(np.ones(D));op=LinearOperator((D,D),matvec=lambda x:K@x+g*np.dot(g,x));pre=LinearOperator((D,D),matvec=lambda x:x/(K.diagonal()+g*g))
        ps=[g];es=[-48.];res=[]
        for j in range(1,7):
            e=float(g@(T@ps[j-1]));es.append(e)
            if j==6:break
            rhs=-T@ps[j-1]+sum(es[k]*ps[j-k] for k in range(1,j+1))
            rhs-=g*(g@rhs);x,info=cg(op,rhs,M=pre,rtol=1e-11,atol=1e-15,maxiter=3000)
            assert info==0;res.append(float(np.linalg.norm(op@x-rhs)));ps.append(x-g*(g@x))
        assert max(abs(es[j]) for j in (1,3,5))<1e-12
        rows.append(dict(N=n,dimension=D,ham_nnz=H.nnz,hopping_nnz=T.nnz,coefficients=es,solve_residuals=res))
        systems.append((bs,H,T,g))
    dif=np.array(rows[1]['coefficients'])-np.array(rows[0]['coefficients']);assert abs(dif[2])<1e-10
    scan=[]
    b4,H4,T4,g4=systems[0];b5,H5,T5,g5=systems[1];ix5={x:i for i,x in enumerate(b5)}
    ids=[j for j,x in enumerate(b4) if not x>>32&1];dst=[ix5[b4[j]|(1<<32)] for j in ids];sg=np.array([sign(b4[j],32) for j in ids])
    for t in (5.,15.,30.):
        aa=[]
        for bs,H,T,g in systems:
            e,V=eigsh(H+t*T,k=2,which='SA',v0=g,tol=1e-11,maxiter=3000);o=np.argsort(e);aa.append((e[o],V[:,o[0]]))
        ev,x=aa[0];ew,y=aa[1];gap=ew[0]-ev[0]
        residue=abs(y[dst]@(sg*x[ids]))**2
        scan.append(dict(t=t,addition_gap=float(gap),fourth=float(dif[4]*t**4),sixth=float(dif[4]*t**4+dif[6]*t**6),residue=float(residue),sector_gaps=[float(ev[1]-ev[0]),float(ew[1]-ew[0])]))
    return dict(symmetry='Spin10 x spin SU2, full 32 matching bath orbitals; number conserved',sectors=rows,addition_coefficients=dif.tolist(),scan=scan)
if __name__=='__main__':print(json.dumps(run(),indent=2))
