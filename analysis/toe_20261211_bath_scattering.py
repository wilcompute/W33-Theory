"""All Spin10 x SU2 two-bath-particle scattering channels through fourth order.
Use full charge sectors and project the entire degenerate cluster-ground subspace."""
import numpy as np
from itertools import combinations,product
from collections import defaultdict
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import cg,LinearOperator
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
    subs=[]
    for n in range(7):
        a=defaultdict(list)
        for occ in combinations(range(32),n):a[sum(wt[i] for i in occ)].append(sum(1<<i for i in occ))
        subs.append(a)
    terms=[[(i,16+j,M[a,i,j]) for i,j in product(range(16),repeat=2) if M[a,i,j]] for a in range(10)]
    def sign(mask,i):return (-1)**((mask&((1<<i)-1)).bit_count())
    # cluster ground vector from exact quartic
    Q=defaultdict(complex)
    for tt in terms:
        for (i,j,z),(k,l,v) in product(tt,repeat=2):
            a=(i,j,k,l)
            if len(set(a))!=4:continue
            Q[sum(1<<x for x in a)]+=(-1)**sum(a[u]>a[v] for u,v in combinations(range(4),2))*(z*v).conjugate()
    Q={x:float(z.real)/np.sqrt(7680) for x,z in Q.items() if z}
    assert abs(sum(z*z for z in Q.values())-1)<1e-12
    def build(n,target,U):
        bs=[]
        for nc in range(n+1):
            for q,cs in subs[nc].items():
                for c in cs:
                    for b in subs[n-nc].get(target-q,[]):bs.append(c|(b<<32))
        ix={x:i for i,x in enumerate(bs)};D=len(bs);r=[];c=[];v=[];ys={};dd=[]
        for j,x in enumerate(bs):
            nc=(x&0xffffffff).bit_count();dd.append(U*(nc-4)**2+(3*U+83)/4*(nc-4)+48)
            occ=[i for i in range(32) if x>>i&1]
            for i,k in combinations(occ,2):
                if i>=16 or k<16:continue
                for a in range(10):
                    z=M[a,i,k-16]
                    if z:
                        y=x^(1<<i);sg=sign(x,i)*sign(y,k);y^=1<<k
                        r.append(ys.setdefault((a,y),len(ys)));c.append(j);v.append(sg*z)
        B=coo_matrix((v,(r,c)),shape=(len(ys),D)).tocsr()
        K0=(diags(dd)-B.conj().T@B).tocsr();K0.sum_duplicates();K0.sort_indices();K0.eliminate_zeros()
        assert not np.any(K0.data.imag)
        K=K0.real.tocsr()
        r=[];c=[];v=[]
        for j,x in enumerate(bs):
            diff=(x^(x>>32))&0xffffffff
            while diff:
                a=diff&-diff;i=a.bit_length()-1;diff^=a
                y=x^a^(a<<32);s=(-1)**((x&(((1<<(i+32))-1)^((1<<(i+1))-1))).bit_count())
                r.append(ix[y]);c.append(j);v.append(s)
        T=coo_matrix((v,(r,c)),shape=(D,D)).tocsr();assert (T-T.T).nnz==0
        baths=subs[n-4][target];P=np.zeros((D,len(baths)))
        for j,b in enumerate(baths):
            for c,z in Q.items():P[ix[c|(b<<32)],j]=z
        assert np.linalg.norm(K@P)<1e-10 and np.allclose(P.T@P,np.eye(len(baths)))
        op=LinearOperator((D,D),matvec=lambda x:K@x+P@(P.T@x))
        diag=K.diagonal()+np.sum(P*P,axis=1);pre=LinearOperator((D,D),matvec=lambda x:x/diag)
        def solve(v):
            v=v-P@(P.T@v);x,info=cg(op,v,M=pre,rtol=2e-12,atol=1e-15,maxiter=4000);assert info==0
            return x-P@(P.T@x),float(np.linalg.norm(op@x-v))
        A=T@P;R=np.column_stack([solve(v)[0] for v in A.T])
        E2=-A.T@R;assert np.allclose(E2,-32/(2*(U+13))*np.eye(len(baths)),atol=1e-10)
        Z=T@R;Y=[];errs=[]
        for z in Z.T:
            y,e=solve(z);Y.append(y);errs.append(e)
        Y=np.column_stack(Y)
        E4=-Z.T@Y-(R.T@R)@E2
        assert np.allclose(E4,E4.T,atol=1e-10)
        def cert(v):
            from fractions import Fraction as F
            p0=np.rint(P*np.sqrt(7680)).astype(np.int64);p=p0@v
            nrm=int(p@p);den=7*(U+13);ki=K.copy()
            assert np.array_equal(4*ki.data,np.rint(4*ki.data))
            ki.data=np.rint(4*ki.data).astype(np.int64)
            Ti=T.astype(np.int64)
            av=Ti@p;occ=np.array([(x&0xffffffff).bit_count() for x in bs])
            assert not np.any(av[(occ!=3)&(occ!=5)])
            r0=av*np.where(occ==3,7,1)
            assert np.array_equal(ki@r0,den*av)
            z=4*(Ti@r0)-112*p
            assert not np.any(p0.T@z)
            y,_=solve(z.astype(float));m=2**30;y=np.rint(y*m/4).astype(np.int64)
            # Integer sparse multiplication is certified not to overflow.
            assert int(np.max(np.asarray(abs(ki).sum(axis=1))))*int(np.max(abs(y)))<2**62
            ky=ki@y;res=m*z-ky
            dot=lambda a,b:sum(int(x)*int(y) for x,y in zip(a,b))
            l=F(2*dot(z,y),m)-F(dot(y,ky),m*m)
            u=l+F(dot(res,res),80*m*m)
            const=F(16,U+13)*F(16*dot(r0,r0),den*den*nrm)
            lo=const-4*u/(den*den*nrm);hi=const-4*l/(den*den*nrm)
            expected=float(v@E4@v/(v@v))
            assert float(lo)-1e-12<=expected<=float(hi)+1e-12
            return [str(lo),str(hi)]
        return dict(D=D,ground_multiplicity=len(baths),bath_masks=baths,E4=E4,residual=max(errs),E2=float(E2[0,0]),certificate=cert)
    # vector irrep weight: M0/M1 pair; select a nonzero pair and its weight.
    i,j=np.argwhere(M[0])[0];target=wt[int(i)]+wt[16+int(j)]
    rows=[]
    for U in (99,250):
        a=build(4,0,U);b=build(5,wt[0],U);c=build(6,target,U);d=build(6,wt[0]+wt[1],U)
        # projection onto vector in spin singlet weight subspace via pair tensor coefficients
        V=np.zeros((len(c['bath_masks']),10),complex)
        for r,mask in enumerate(c['bath_masks']):
            i,j=[x for x in range(32) if mask>>x&1]
            if i<16<=j:V[r]=M[:,i,j-16].conjugate()
        u,s,_=np.linalg.svd(V,full_matrices=False);assert sum(s>1e-10)==1
        v=u[:,0];e10=float(np.vdot(v,c['E4']@v).real);assert np.linalg.norm(c['E4']@v-e10*v)<1e-9
        e120=float(d['E4'][0,0]);assert np.allclose(d['E4'],e120*np.eye(d['ground_multiplicity']))
        # remaining mixed-spin weight subspace contains triplet and 126. Split by exchange of spin indices.
        masks=c['bath_masks'];swap=np.zeros_like(c['E4'])
        for r,mask in enumerate(masks):
            i,j=[x for x in range(32) if mask>>x&1];assert i<16<=j
            swap[masks.index((1<<(j-16))|(1<<(i+16))),r]=1
        ev,V=np.linalg.eigh(swap);sym=V[:,ev>0];anti=V[:,ev<0]
        assert np.linalg.norm(anti.T@c['E4']@anti-e120*np.eye(anti.shape[1]))<1e-9
        e126=float((np.trace(sym.T@c['E4']@sym)-e10)/(sym.shape[1]-1))
        assert np.linalg.norm(c['E4']-(e120*anti@anti.T+e126*sym@sym.T+(e10-e126)*np.outer(v,v.conj())))<1e-9
        from fractions import Fraction as F
        def cert1(a):return list(map(F,a['certificate'](np.ones(a['ground_multiplicity'],dtype=np.int64))))
        aa,bb=cert1(a),cert1(b)
        # Reconstruct the nonzero vector-pair weight column, pure real or imaginary.
        vv=np.array([M[0,*[i if i<16 else i-16 for i in range(32) if mask>>i&1]] for mask in masks])
        if not np.any(vv.real):vv=vv.imag
        assert np.array_equal(vv,np.rint(vv.real)) and np.any(vv)
        q10=list(map(F,c['certificate'](vv.real.astype(np.int64))))
        q120=cert1(d)
        f=build(6,wt[0]+wt[16],U);assert f['ground_multiplicity']==1
        q126=cert1(f);assert abs(float(f['E4'][0,0])-e126)<1e-10
        intervals={}
        for k,q in [(10,q10),(120,q120),(126,q126)]:
            lo=q[0]-2*bb[1]+aa[0];hi=q[1]-2*bb[0]+aa[1]
            assert hi-lo<F(1,10**10)
            intervals[str(k)]=[str(lo),str(hi)]
        base=float(2*b['E4'][0,0]-a['E4'][0,0]);rows.append(dict(U=U,E2=a['E2'],vacuum_E4=float(a['E4'][0,0]),one_E4=float(b['E4'][0,0]),channels={str(k):float(e-base) for k,e in [(10,e10),(120,e120),(126,e126)]},exact_channel_intervals=intervals,vacuum_interval=list(map(str,aa)),one_particle_interval=list(map(str,bb)),dimensions=[z['D'] for z in (a,b,c,d,f)],max_residual=max(z['residual'] for z in (a,b,c,d,f))))
    return rows
if __name__=='__main__':print(json.dumps(run(),indent=2))
