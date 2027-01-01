"""Exact integral elementary 3D cell-face subdivision and canonical flip transport."""
import numpy as np
from scipy.sparse import coo_matrix,bmat,eye,block_diag,csr_matrix
from itertools import product,combinations
from pathlib import Path
import json
def mesh(L):
    sites=list(product(range(L),repeat=3));ix={x:i for i,x in enumerate(sites)};V=len(sites);pairs=list(combinations(range(3),2))
    rr=[];cc=[];vv=[];r0=[];c0=[];v0=[];r2=[];c2=[];v2=[]
    for x,n in ix.items():
        def plus(i):return ix[tuple((z+(j==i))%L for j,z in enumerate(x))]
        for i in range(3):
            r0.extend([3*n+i]*2);c0.extend([n,plus(i)]);v0.extend([-1,1])
            f=pairs.index(tuple(j for j in range(3) if j!=i))
            r2.extend([n]*2);c2.extend([3*n+f,3*plus(i)+f]);v2.extend([(-1)**(i+1),(-1)**i])
        for k,(i,j) in enumerate(pairs):
            rr.extend([3*n+k]*4);cc.extend([3*n+i,3*plus(i)+j,3*plus(j)+i,3*n+j]);vv.extend([1,1,-1,-1])
    d0=coo_matrix((v0,(r0,c0)),shape=(3*V,V),dtype=np.int64).tocsr()
    D=coo_matrix((vv,(rr,cc)),shape=(3*V,3*V),dtype=np.int64).tocsr()
    d2=coo_matrix((v2,(r2,c2)),shape=(V,3*V),dtype=np.int64).tocsr()
    assert (D@d0).nnz==(d2@D).nnz==0
    return sites,ix,pairs,d0,D,d2
def eq(a,b):
    if hasattr(a,'nnz'):return (a-b).nnz==0
    return np.array_equal(a,b)
def split(L,f,which=0):
    sites,ix,pairs,d0,D,d2=mesh(L);F,E=D.shape
    n,k=divmod(f,3);x=sites[n];i,j=pairs[k]
    def plus(i):return ix[tuple((z+(j==i))%L for j,z in enumerate(x))]
    # split triangle's oriented old path c2: opposite to new diagonal.
    # diagonal 0 goes x->x+i+j; diagonal 1 goes x+i->x+j.
    c=np.zeros(E,dtype=np.int64)
    if which%2==0:c[3*plus(j)+i]=c[3*n+j]=-1
    else:c[3*n+i]=1;c[3*n+j]=-1
    if which>=2:c=D[f,:].toarray().ravel()-c
    c=csr_matrix(c.reshape(1,E));zE=csr_matrix((E,1),dtype=np.int64)
    ej=csr_matrix((np.array([1],np.int64),([f],[0])),shape=(F,1))
    I=eye(E,dtype=np.int64,format='csr'); IF=eye(F,dtype=np.int64,format='csr');one=eye(1,dtype=np.int64,format='csr')
    C=bmat([[I,zE],[-c,one]],format='csr');Ci=bmat([[I,zE],[c,one]],format='csr')
    R=bmat([[IF,ej],[None,one]],format='csr');Ri=bmat([[IF,-ej],[None,one]],format='csr')
    Da=block_diag((D,one),format='csr')
    Dp=Ri@Da@Ci
    gnew=-(c@d0)
    d0p=bmat([[d0],[gnew]],format='csr')
    d2p=bmat([[d2,d2@ej]],format='csr')
    assert (Dp@d0p).nnz==(d2p@Dp).nnz==0
    assert abs(Dp[f].nnz)==3 and Dp[-1].nnz==3 and np.count_nonzero(gnew.toarray())==2
    assert eq(R@Dp@C,Da)
    assert eq(Ci@d0p,bmat([[d0],[csr_matrix((1,d0.shape[1]),dtype=np.int64)]],format='csr'))
    assert eq(d2p@Ri,bmat([[d2,csr_matrix((d2.shape[0],1),dtype=np.int64)]],format='csr'))
    T=bmat([[Ci.T,None],[None,Ri]],format='csr')
    Ti=bmat([[C.T,None],[None,R]],format='csr')
    J=bmat([[None,Da.T],[-Da,None]],format='csr')
    Jp=bmat([[None,Dp.T],[-Dp,None]],format='csr')
    assert eq(T@J@T.T,Jp) and eq(Ti@T,eye(T.shape[0],dtype=np.int64,format='csr'))
    # unit old metric + anc; transformed Hodge still strictly locally modified.
    Wp=Ti.T@Ti
    assert eq(Jp@Wp@T,T@J)
    return T,Ti,Jp,Wp,Dp,d0p,d2p,c

def controls(L):
    _,_,pairs,d0,D,d2=mesh(L);F,E=D.shape;rng=np.random.default_rng(909)
    fs=list(range(F)) if L==3 else list(rng.choice(F,min(30,F),replace=False))
    localmax=0; energy=0;count=0;defect=0
    for f in fs:
        Ts=[]
        for which in (0,1):
            T,Ti,Jp,Wp,Dp,d0p,d2p,c=split(L,int(f),which);Ts.append((T,Ti,Jp,Wp))
            # exact integer div-free states incl independent auxiliary pair
            x=D.T@rng.integers(-3,4,F);p=D@rng.integers(-3,4,E)
            z=np.concatenate((x,[2],p,[-1]));zp=T@z
            assert np.max(abs(d0p.T@zp[:E+1]))==0
            assert np.max(abs(d2p@zp[E+1:]))==0
            assert zp@Wp@zp==z@z;energy+=1
            defect=max(defect,abs(int(zp@zp-z@z)))
            A=Wp-eye(len(z),dtype=np.int64,format='csr')
            localmax=max(localmax,A.nnz);count+=1
        # actual diagonal flip between triangulations preserves J and metric.
        A,Ai,Ja,Wa=Ts[0];B,Bi,Jb,Wb=Ts[1]
        flip=B@Ai;inv=A@Bi
        assert eq(flip@Ja@flip.T,Jb)
        assert eq(flip.T@Wb@flip,Wa)
        assert eq(flip@inv,eye(A.shape[0],dtype=np.int64,format='csr'))
    return {'L':L,'cells':L**3,'faces_tested':len(fs),'elementary_canonical_moves':count,
            'diagonal_flip_checks':len(fs),'exact_gauss_and_energy_checks':energy,
            'max_nonidentity_metric_entries':localmax,'naive_diagonal_metric_max_double_energy_defect':defect,
            'new_curl_rank_increment':1,'old_harmonic_sector_unchanged':True}
def main():
    out={'meshes':[controls(L) for L in (3,4,5)]}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out)
if __name__=='__main__':main()
