"""Five-front research controls: spin recovery, exceptional invariant codes, Spin(10), Fisher scalar, Z3 gauge QCA."""
import numpy as np
from itertools import combinations,product,permutations
from math import sqrt,comb
from scipy.linalg import expm
from scipy.sparse import csr_matrix,eye

def mult(n,j):
    if j<0 or j>n or (n-j)%2:return 0
    k=(n-j)//2
    return comb(n,k)-(comb(n,k-1) if k else 0)

def bound(n,t):
    z=mult(n+1,0)
    return sum(sum(sqrt((J+1)*mult(t,j)*mult(n-t,J)/(2*(j+1)*z)) for J in (j-1,j+1) if J>=0)**2 for j in range(t%2,t+1,2))

def affine(n):
    m=(n-1)//2;A=np.zeros((2,)*n+(2,),complex)
    for a in range(2):
        for x in product((0,1),repeat=m):
            A[(a,)+sum(((b,1-b) for b in x),())+(a,)]=(-1)**sum(x)/sqrt(2**m)
    g=next(a for a in range(1,n) if len({pow(a,i,n) for i in range(n-1)})==n-1)
    for l in range(n-1):
        B=sum(np.exp(-2j*np.pi*l*j/(n-1))*A.transpose(tuple((pow(g,j,n)*i+b)%n for i in range(n))+(n,)) for j in range(n-1) for b in range(n))/(n*(n-1))
        z=np.linalg.norm(B)/sqrt(2)
        if z>1e-8:break
    else:return dict(n=n,seed_projection_nonzero=False)
    B/=z;V=B.reshape(-1,2);assert np.allclose(V.conj().T@V,np.eye(2))
    for h in [np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]:
        HV=sum(np.moveaxis(np.tensordot(h,B,axes=(1,k)),0,k) for k in range(n)).reshape(-1,2)
        assert np.allclose(HV,V@h)
    rho=None;err=0.;p0=(n+3)/(4*n);p3=(n-3)/(2*n)
    for i,j in combinations(range(n),2):
        W=B.transpose((n,i,j)+tuple(k for k in range(n) if k not in (i,j))).reshape(8,-1);R=W@W.conj().T/2
        if rho is None:rho=R
        err=max(err,float(np.max(abs(R-rho))))
        assert np.allclose(np.linalg.eigvalsh(R),sorted([p0/2]*4+[p3/4]*4))
    assert err<1e-10
    f=p0+(sqrt(p0/3)+sqrt(2*p3/3))**2
    assert abs(f-bound(n,2))<1e-12
    return dict(n=n,character=l,projection_norm=z,pair_residual=err,F2=f,F1=bound(n,1),all_t_upper=[bound(n,t) for t in range(n+1)])

def orthogonal_codes():
    out=[]
    for d in (3,8,27,78,248):
        for phase in (0,1):
            c=1 if phase==0 else -.5;den=3*d+6*c
            a=(d+4*c)/den;b=2*c/den;g=2/den
            ev=[a+(b+g)/d,(b+g)/d,(g-b)/d];ranks=[1,d*(d+1)//2-1,d*(d-1)//2]
            assert min(ev)>=-1e-12 and abs(sum(x*y for x,y in zip(ev,ranks))-1)<1e-12 and abs(a-b-1/3)<1e-12
            if d<=8:
                w=np.exp(2j*np.pi*phase/3);I=np.eye(d)
                V=(np.einsum('ia,jk->ijka',I,I)+w*np.einsum('ja,ik->ijka',I,I)+w*w*np.einsum('ka,ij->ijka',I,I))/sqrt(den)
                assert np.allclose(V.reshape(-1,d).conj().T@V.reshape(-1,d),I)
                for site in range(3):
                    W=np.moveaxis(V,site,0).reshape(d,-1,d);C=np.einsum('ira,jrb->ijab',W,W.conj())
                    assert np.allclose(C,a*np.einsum('ia,jb->ijab',I,I)+b*np.einsum('ib,ja->ijab',I,I)+g*np.einsum('ij,ab->ijab',I,I))
            out.append(dict(d=d,phase=phase,F=(sum(r*sqrt(max(0,x)) for r,x in zip(ranks,ev))/d)**2,alpha=a,beta=b,gamma=g))
    return out

def e6():
    d=27;D=np.zeros((d,d,d),dtype=np.int64);terms=[]
    for b in range(3):
        for p in permutations(range(3)):
            s=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
            terms.append((tuple(b*9+3*i+p[i] for i in range(3)),s))
    for i,j,k in product(range(3),repeat=3):terms.append(((3*i+j,9+3*j+k,18+3*k+i),-1))
    for t,s in terms:
        for p in permutations(t):D[p]=s
    assert np.sum(D*D)==270 and np.array_equal(np.einsum('ikl,jkl->ij',D,D),10*np.eye(d,dtype=int))
    A=csr_matrix(np.einsum('ibl,jal->iajb',D,D).reshape(d*d,d*d));I=eye(d*d,dtype=np.int64,format='csr')
    assert ((A+5*I)@(A-I)@(A-10*I)).nnz==0
    assert np.array_equal(A@np.eye(d,dtype=int).ravel(),10*np.eye(d,dtype=int).ravel())
    # exact multiplicities from trace moments
    assert A.diagonal().sum()==270 and (A@A).diagonal().sum()==2700
    ranks=[1,78,650];assert sum(ranks)==729 and 10-5*78+650==270 and 100+25*78+650==2700
    out=[]
    for phase,e in [(0,[5/18,0,1/900]),(1,[13/54,1/702,7/7020])]:
        assert abs(sum(x*y for x,y in zip(ranks,e))-1)<1e-12
        out.append(dict(phase=phase,F=(sum(r*sqrt(x) for r,x in zip(ranks,e))/d)**2,eigenvalues=e,multiplicities=ranks))
    return dict(cubic_terms=len(terms),integer_matrix_nnz=A.nnz,integer_spectrum=[10,-5,1],codes=out)

def rankmod(A,p=1009):
    A=np.array(A,dtype=np.int64)%p;r=0
    for j in range(A.shape[1]):
        idx=np.flatnonzero(A[r:,j])
        if not len(idx):continue
        i=r+idx[0];A[[i,r]]=A[[r,i]];A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
        A[r+1:]=(A[r+1:]-A[r+1:,j,None]*A[r])%p;r+=1
        if r==A.shape[0]:break
    return r

def spinor():
    states=[x for x in range(32) if x.bit_count()%2==0];weights=np.array([[1-2*((x>>i)&1) for i in range(5)] for x in states])
    def op(x,i,create):
        if bool(x>>i&1)==create:return None
        return x^(1<<i),(-1)**((x&((1<<i)-1)).bit_count())
    roots=[]
    for i,j,ci,cj in [(i,i+1,True,False) for i in range(4)]+[(3,4,True,True)]:
        rr={}
        for a,x in enumerate(states):
            z=op(x,j,cj)
            if z:
                y=op(z[0],i,ci)
                if y:rr[a]=(states.index(y[0]),z[1]*y[1])
        roots.append(rr)
    out=[]
    for k in range(17):
        basis=[c for c in combinations(range(16),k) if np.all(weights[list(c)].reshape(-1,5).sum(axis=0)==0)];rows={}
        for j,c in enumerate(basis):
            for r,rr in enumerate(roots):
                for a in c:
                    if a not in rr:continue
                    b,s=rr[a]
                    if b in c:continue
                    new=tuple(sorted(b if x==a else x for x in c));sign=(-1)**sum(min(a,b)<x<max(a,b) for x in c)
                    rows.setdefault((r,new),np.zeros(len(basis),int))[j]+=s*sign
        M=np.array(list(rows.values())).reshape(-1,len(basis)) if rows else np.zeros((0,len(basis)),int)
        rank=rankmod(M);assert len(basis)-rank==int(k in (0,16))
        out.append(dict(k=k,zero_weights=len(basis),rank_mod_1009=rank,singlets=len(basis)-rank))
    return out

def metric():
    out=[]
    for J in (.25,1.,4.):
        n=16;L=2*np.eye(n)-np.roll(np.eye(n),1,axis=0)-np.roll(np.eye(n),-1,axis=0)
        eig=np.linalg.eigvalsh(J*L);assert np.allclose(eig,sorted(4*J*np.sin(np.pi*np.arange(n)/n)**2))
        out.append(dict(stiffness=J,linear_speed=sqrt(J),first_frequency=sqrt(eig[1])))
    return out

def gauge():
    out=[];q=3
    for L in (4,6):
        bg=tuple(i%2 for i in range(L));basis=[]
        for n in product((0,1),repeat=L):
            if sum(n)!=sum(bg):continue
            for e0 in range(q):
                e=[];v=e0
                for i in range(L):v=(v+n[i]-bg[i])%q;e.append(v)
                assert e[-1]==e0;basis.append((n,tuple(e)))
        D=len(basis);idx={b:i for i,b in enumerate(basis)};Hs=[]
        for i in range(L):
            j=(i+1)%L;H=np.zeros((D,D))
            for a,(n,e) in enumerate(basis):
                if n[i]==1 and n[j]==0:
                    nn=list(n);nn[i]=0;nn[j]=1;ee=list(e);ee[i]=(ee[i]-1)%q
                    b=idx[tuple(nn),tuple(ee)];H[a,b]=H[b,a]=1
            assert np.max(np.sum(abs(H),axis=0))<=1;Hs.append(H)
        H0=np.diag([.4*sum(((-1)**i)*v for i,v in enumerate(n))+.7*sum(min(x,q-x)**2 for x in e) for n,e in basis]);A=sum(Hs[::2]);B=sum(Hs[1::2]);H=H0+A+B
        for i in range(L):
            for j in range(i+1,L):
                if (j-i)%L not in (1,L-1):assert np.allclose(Hs[i]@Hs[j],Hs[j]@Hs[i])
        errs=[]
        for dt in (.2,.1,.05,.025):
            U=expm(-1j*dt*H0/2)@expm(-1j*dt*A/2)@expm(-1j*dt*B)@expm(-1j*dt*A/2)@expm(-1j*dt*H0/2)
            assert np.max(abs(U.conj().T@U-np.eye(D)))<1e-12
            errs.append(float(np.linalg.norm(U-expm(-1j*dt*H),2)))
        assert all(a/b>7.5 for a,b in zip(errs,errs[1:]))
        out.append(dict(L=L,physical_dimension=D,dt=[.2,.1,.05,.025],errors=errs,noncommuting_electric=float(np.linalg.norm(H0@A-A@H0,2))))
    return out

if __name__=='__main__':
    import json
    print(json.dumps(dict(spin_recovery=[affine(n) for n in (3,5,7,11)],orthogonal=orthogonal_codes(),e6=e6(),spinor=spinor(),metric=metric(),gauge=gauge(),bounds={str(n):[bound(n,t) for t in range(n+1)] for n in (5,7,11,21,101)}),indent=2))
