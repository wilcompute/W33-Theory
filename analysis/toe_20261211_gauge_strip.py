"""Full-intertwiner periodic doubled-link gauge strip, exact local contractions."""
from itertools import product
from fractions import Fraction as F
from math import sqrt,pi
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
import toe_20261211_e8_full_intertwiner_optimal as net
from toe_20261211_multichannel_dipole import raw,remap,contract
import json

def run_group(name,dims,cs,sg):
    d=dims[1];m=len(dims)
    net.d=d;net.DIMS=dims;net.CS=cs;net.SIGNS=sg
    net.REF=[net.tracegraph(n,t) for n in (3,4) for t in (False,True)];net.reduce.cache_clear()
    P=raw(dims,cs)
    occ=[s for s in product((0,1),repeat=4) if sum(s)!=1]
    def tensors(s,slots,off):
        a=[x for x,y in zip(slots,s) if y];n=len(a)
        if n==0:return [([(F(1),[],[])],1)]
        if n==2:return [([(F(1),[tuple(a)],[])],d)]
        if n==3:return [([(F(1),[],[tuple(a)])],d)]
        return [(remap(t,a,off),v) for t,v in zip(P,dims)]
    local={}
    for e in ((0,1),(2,3)):
        for old,new in product(occ,repeat=2):
            if any(old[k]!=new[k] for k in range(4) if k not in e) or any(not(old[k] or new[k]) for k in e):continue
            a=tensors(old,list(range(4)),10);b=tensors(new,list(range(4,8)),20);delta=[];fs=[]
            for k in range(4):
                if k not in e:
                    if old[k]:delta.append((k,k+4))
                elif old[k] and new[k]:fs.append((8,k,k+4))
                elif old[k]:delta.append((8,k))
                else:delta.append((8,k+4))
            local[e,old,new]=np.array([[float(contract(t,u,delta,fs))/sqrt(v*w) for t,v in a] for u,w in b])
    out=[]
    for L in (3,4,5):
        # bundle i from vertex i to i+1, vertex legs left then right.
        def at(s,i):return s[(i-1)%L]+s[i]
        def mul(s,i):return m if sum(at(s,i))==4 else 1
        bases=[]
        for ss in product(list(product((0,1),repeat=2)),repeat=L):
            if any(sum(at(ss,i))==1 for i in range(L)):continue
            for ch in product(*(range(mul(ss,i)) for i in range(L))):bases.append((ss,ch))
        ix={v:i for i,v in enumerate(bases)};N=len(bases);rr=[];cc=[];vv=[]
        energy=np.array([sum(map(sum,s)) for s,ch in bases],float)
        for col,(s,ch) in enumerate(bases):
            for i in range(L):
                j=(i+1)%L
                for b in product((0,1),repeat=2):
                    t=s[:i]+(b,)+s[i+1:]
                    a=local.get(((2,3),at(s,i),at(t,i)));q=local.get(((0,1),at(s,j),at(t,j)))
                    if a is None or q is None:continue
                    for u,v in product(range(a.shape[0]),range(q.shape[0])):
                        z=a[u,ch[i]]*q[v,ch[j]]/d
                        if abs(z)<1e-14:continue
                        y=list(ch);y[i]=u;y[j]=v
                        rr.append(ix[(t,tuple(y))]);cc.append(col);vv.append(z)
        W=coo_matrix((vv,(rr,cc)),shape=(N,N)).tocsr();err=W-W.T;assert np.linalg.norm(err.data)<1e-10
        # Exact vacuum-connected product block: all bundles 00 or 11,
        # with four-valent channel singlet x singlet at every vertex.
        inds=[]
        for b in product((0,1),repeat=L):inds.append(ix[(tuple((x,x) for x in b),(0,)*L)])
        drop=sorted(set(range(N))-set(inds));assert np.linalg.norm(W[drop][:,inds].data)<1e-12
        w=W[inds][:,inds].toarray();want=np.zeros_like(w)
        for i,b in enumerate(product((0,1),repeat=L)):
            want[i,i]=sum(b)/d
            for j in range(L):want[i,i^(1<<j)]=1
        assert np.allclose(w,want,atol=1e-13)
        perm=np.array([ix[(s[-1:]+s[:-1],ch[-1:]+ch[:-1])] for s,ch in bases])
        assert np.max(abs(energy[perm]-energy))==0
        diff=W[perm][:,perm]-W;assert np.linalg.norm(diff.data)<1e-10
        # orbit Fourier basis
        seen=set();orbs=[]
        for i in range(N):
            if i in seen:continue
            orb=[i];k=perm[i]
            while k!=i:orb.append(int(k));k=perm[k]
            seen.update(orb);orbs.append(orb)
        scan=[]
        for g in (.1,.5,1.):
            H=diags(energy)-g*W;vals=[];dims_k=[]
            for k in range(L):
                r=[];c=[];v=[];count=0
                for orb in orbs:
                    if k*len(orb)%L:continue
                    for a,i in enumerate(orb):r.append(i);c.append(count);v.append(np.exp(-2j*pi*k*a/L)/sqrt(len(orb)))
                    count+=1
                V=coo_matrix((v,(r,c)),shape=(N,count)).tocsr()
                Hk=V.conj().T@H@V
                ev=np.sort(eigsh(Hk,k=2,which='SA',tol=1e-10,return_eigenvectors=False))
                vals.append(ev.tolist());dims_k.append(count)
            assert sum(dims_k)==N and all(np.allclose(vals[k],vals[-k]) for k in range(1,L))
            E=vals[0][0];band=[vals[0][1]-E]+[v[0]-E for v in vals[1:]]
            gap=sqrt((2-g/d)**2+4*g*g);ground=L*(2-g/d-gap)/2
            assert np.allclose(band,gap) and abs(E-ground)<1e-9
            scan.append(dict(g=g,ground=E,momentum_dimensions=dims_k,lowest_nonvacuum_by_momentum=band,bandwidth=max(band)-min(band),product_exact_gap=gap))
        out.append(dict(L=L,physical_dimension=N,nnz=W.nnz,scan=scan))
    return dict(group=name,rows=out)
def connected_loop_band():
    # Gauge-invariant composite W_i W_(i+1), where individual loops
    # commute on this product block. Local range three vertices.
    # This supplied interaction breaks the independent-bundle dynamics.
    from scipy.sparse import csr_matrix,kron,eye
    from scipy.linalg import eigh
    out=[]
    for d in (3,78,248):
        W=np.array([[0.,1.],[1.,1/d]]);h=np.diag([0.,2.])-W
        ev,U=eigh(h);gap=ev[1]-ev[0];a=U.T@W@U
        assert abs(abs(a[0,1])-2/gap)<1e-12
        L=8;N=1<<L;I=eye(2,format='csr')
        def op(i,x):
            A=csr_matrix([[1.]])
            for j in range(L):A=kron(A,csr_matrix(x) if j==i else I,format='csr')
            return A
        ws=[op(i,W) for i in range(L)];H0=sum(op(i,h) for i in range(L));V=-sum(ws[i]@ws[(i+1)%L] for i in range(L))
        idx=np.arange(N);perm=(idx>>1)|((idx&1)<<(L-1));seen=set();orbs=[]
        for i in range(N):
            if i in seen:continue
            orb=[i];k=perm[i]
            while k!=i:orb.append(int(k));k=perm[k]
            seen.update(orb);orbs.append(orb)
        scan=[]
        for J in (.001,.005,.02):
            H=H0+J*V;vals=[]
            for k in range(L):
                rr=[];cc=[];vv=[];count=0
                for orb in orbs:
                    if k*len(orb)%L:continue
                    for t,i in enumerate(orb):rr.append(i);cc.append(count);vv.append(np.exp(-2j*pi*k*t/L)/sqrt(len(orb)))
                    count+=1
                B=coo_matrix((vv,(rr,cc)),shape=(N,count)).tocsr()
                vals.append(np.sort(eigsh(B.conj().T@H@B,k=2,which='SA',return_eigenvectors=False,tol=1e-11)))
            ground=vals[0][0];band=np.array([vals[0][1]-ground]+[x[0]-ground for x in vals[1:]])
            predicted=gap-2*J*a[0,0]*(a[1,1]-a[0,0])-2*J*a[0,1]**2*np.cos(2*pi*np.arange(L)/L)
            error=float(np.max(abs(band-predicted)));assert error<30*J**2
            scan.append(dict(J=J,band=band.tolist(),first_order=predicted.tolist(),bandwidth=float(np.ptp(band)),perturbative_bandwidth=16*J/gap**2,max_error=error))
        out.append(dict(adjoint_dimension=d,gap=gap,scan=scan))
    return out

def static_sources():
    # For adjoint external matter, vertex singlet exists iff n_active>=1.
    # 2..5 adjoint factors have invariants from metric and bracket products.
    # For no source, n_active in {0,2,3,4}. Min electric link number by DP.
    def solve(L,r):
        best=10**9
        for start in range(3):
            dp={start:0}
            for i in range(L):
                nxt={}
                for a,v in dp.items():
                    for b in range(3):
                        if i==L-1 and b!=start:continue
                        n=a+b
                        if (i in (0,r) and n==0) or (i not in (0,r) and n==1):continue
                        nxt[b]=min(nxt.get(b,10**9),v+b)
                dp=nxt
            best=min(best,dp.get(start,10**9))
        return best
    count=0
    for L in range(3,31):
        for r in range(1,L):
            assert solve(L,r)==min(r,L-r,4);count+=1
    return dict(ring_sizes=[3,30],exact_source_separations=count,adjoint_electric_energy='min(distance,4)',single_charge_screening_cost=2,
        E6_fundamental_with_adjoint_links='no local singlet by Z3 center charge')
if __name__=='__main__':
    configs=[('SU2',(1,3,5),(F(1),F(1,2),F(-1,2)),(1,-1,1)),('E6',(1,78,650,2430,2925),(F(1),F(1,2),F(1,4),F(-1,12),F(0)),(1,-1,1,1,-1)),('E8',(1,248,3875,27000,30380),(F(1),F(1,2),F(1,5),F(-1,30),F(0)),(1,-1,1,1,-1))]
    print(json.dumps(dict(groups=[run_group(*x) for x in configs],static_sources=static_sources(),connected_loop_band=connected_loop_band()),indent=2))
