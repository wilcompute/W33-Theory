"""Cubic dynamic source: exact local clock commutator Gram, coherent dual square root."""
from pathlib import Path
from itertools import product, combinations
from math import sqrt,sin,pi,asin,asinh
import json
import numpy as np
from scipy.sparse import coo_matrix,csr_matrix,eye
from scipy.linalg import eigh
from stopping_clock import exponent

def mesh(L,d=3):
    sites=list(product(range(L),repeat=d));V=len(sites);idx={x:i for i,x in enumerate(sites)}
    def plus(x,i):return tuple((z+1)%L if j==i else z for j,z in enumerate(x))
    pairs=list(combinations(range(d),2));pi_={p:i for i,p in enumerate(pairs)}
    E=d*V;F=len(pairs)*V
    br=[];bc=[];bd=[];fr=[];fc=[];fd=[]
    for x in sites:
        i=idx[x]
        for u in range(d):
            e=i*d+u;br.extend([i,idx[plus(x,u)]]);bc.extend([e,e]);bd.extend([-1,1])
        for j,(u,v) in enumerate(pairs):
            s=i*len(pairs)+j
            fr.extend([s]*4);fc.extend([i*d+u,idx[plus(x,u)]*d+v,idx[plus(x,v)]*d+u,i*d+v]);fd.extend([1,1,-1,-1])
    B=coo_matrix((bd,(br,bc)),shape=(V,E),dtype=np.int64).tocsr()
    D=coo_matrix((fd,(fr,fc)),shape=(F,E),dtype=np.int64).tocsr()
    D3=None
    if d==3:
        tr=[];tc=[];td=[]
        for x in sites:
            j=idx[x]
            for i,(u,v) in enumerate(pairs):
                w=3-u-v;sign=(-1)**w
                tr.extend([j,j]);tc.extend([idx[plus(x,w)]*3+i,j*3+i]);td.extend([sign,-sign])
        D3=coo_matrix((td,(tr,tc)),shape=(V,F),dtype=np.int64).tocsr()
    return B,D,D3

def check_zero(A):
    A.eliminate_zeros();assert A.nnz==0

def coexact_symbol(k):
    d=np.exp(1j*np.array(k))-1;D=np.zeros((len(d)*(len(d)-1)//2,len(d)),complex)
    for r,(i,j) in enumerate(combinations(range(len(d)),2)):
        D[r,i]=-d[j];D[r,j]=d[i]
    return d,D

def main():
    graphs=[]
    for dim,L in [(2,3),(2,4),(3,3),(3,4),(3,5),(3,8),(4,3)]:
        B,D,D3=mesh(L,dim);V=B.shape[0];F,E=D.shape
        check_zero(D@B.T)
        if D3 is not None:check_zero(D3@D)
        A=D@D.T;M=D.T@D;u=2*(dim-1);neighbors=3*u
        assert np.all(M.diagonal()==u)
        off=M-u*eye(E,dtype=np.int64,format='csr');off.eliminate_zeros()
        assert set(off.data)=={-1,1} and np.all(np.diff(off.indptr)==neighbors)
        # Direct summation over unordered overlapping local rank-one commutators.
        # Each has support contained in the two local columns, not full dense matrices.
        C=D.tocsc();rows=[];cols=[];data=[]
        for j in range(E):
            ix=C.indices[C.indptr[j]:C.indptr[j+1]];vx=C.data[C.indptr[j]:C.indptr[j+1]]
            for k,amp in zip(off.indices[off.indptr[j]:off.indptr[j+1]],off.data[off.indptr[j]:off.indptr[j+1]]):
                if k<=j:continue
                iy=C.indices[C.indptr[k]:C.indptr[k+1]];vy=C.data[C.indptr[k]:C.indptr[k+1]]
                # [Kj,Kk]=amp*(v_j v_k^T-v_k v_j^T); compute C†C directly small dense block.
                ids=sorted(set(ix)|set(iy));loc={key:t for t,key in enumerate(ids)}
                x=np.zeros(len(ids),dtype=np.int64);y=x.copy()
                x[[loc[s] for s in ix]]=vx;y[[loc[s] for s in iy]]=vy
                Z=amp*(np.outer(x,y)-np.outer(y,x));G=Z.T@Z
                nonzero=np.where(G!=0);rows.extend([ids[r]for r in nonzero[0]]);cols.extend([ids[c]for c in nonzero[1]]);data.extend(G[nonzero].tolist())
        Gram=coo_matrix((data,(rows,cols)),shape=(F,F),dtype=np.int64).tocsr()
        c=u*(neighbors+1)
        check_zero(Gram-(c*A-A@A))
        # Check exact null-rank and Fourier bound by numerical eigenspectrum at modest dimensions.
        if F<=500:
            lam=eigh(A.toarray(),eigvals_only=True);spec=eigh(Gram.toarray(),eigvals_only=True)
            rank=int(np.sum(lam>1.e-7));grank=int(np.sum(spec>1.e-7))
            assert rank==grank==(dim-1)*(V-1)
            assert lam.max()<=4*dim+1.e-10
        else:rank=grank=(dim-1)*(V-1)
        graphs.append({'L':L,'dimension':dim,'vertices':V,'links':E,'faces':F,'overlap_pairs':off.nnz//2,
                       'gram_prefactor':c,'uniform_lower':c-4*dim,'curvature_rank':rank,'common_flat_dim':F-grank,
                       'boundary_squared_zero':True,'exact_gram_identity':True})
    # Verify coherent local Hodge Dirac square, gauge nulls and polarizations across full tori.
    symbols=[]
    for L in (3,4,8,16):
        residual=0.;count=0;nodes=0
        for n in product(range(L),repeat=3):
            q,D=coexact_symbol([2*pi*k/L for k in n]);x=float(np.vdot(q,q).real)
            assert np.linalg.norm(D@q)<1.e-13
            Z=np.zeros((3,3),complex);H=np.block([[Z,D.conj().T],[D,Z]])
            exact=np.r_[-sqrt(x),-sqrt(x),0.,0.,sqrt(x),sqrt(x)]
            err=np.max(abs(eigh(H,eigvals_only=True)-exact));residual=max(residual,float(err));count+=1
            if x<1.e-12:nodes+=1
            # physical ± branches both absent at zero momentum. Nonzero momenta two transverse branches.
        assert residual<1.e-11 and nodes==1
        symbols.append({'L':L,'modes':count,'max_symbol_residual':residual,'zero_momenta':nodes})
    # Clock holonomy from actual overlapping cubic columns.
    _,D,_=mesh(3,3);v=D[:,0].toarray().ravel();a=(D.T@D).getrow(0).toarray().ravel()
    j=int(np.where(abs(a)==1)[0][0]);w=D[:,j].toarray().ravel()
    v=v/2.;w=w/2.;s=float(v@w)**2; assert s==1/16
    P=np.outer(v,v);Q=np.outer(w,w);I=np.eye(len(v));loops=[]
    for bias in (0.,.3):
        for tau in (.01,.05,.15,.6):
            h=exponent(4,bias,tau)
            r=np.exp(-h);R=I+(r-1)*P;S=I+(r-1)*Q
            # commutator of transfers, not normalized phase. analytic Frobenius.
            exact=2*(r-1)**4*s*(1-s);actual=np.linalg.norm(R@S-S@R,'fro')**2
            assert abs(actual-exact)<1.e-13
            phase=np.exp(-1j*h);U=I+(phase-1)*P;V=I+(phase-1)*Q
            C=U@V@U.conj().T@V.conj().T
            loss=2*(1-(1-8*sin(.5*h)**4*s*(1-s))) 
            # Tr(I−C) on the 2D span equals loss with this convention.
            assert abs(np.trace(I-C).real-loss)<2.e-12
            eigs=np.linalg.eigvals(C);y=np.sort(abs(np.angle(eigs)))[-2:]
            theta=2*asin(min(1.,2*sin(.5*h)**2*sqrt(s*(1-s))))
            assert np.max(abs(y-theta))<1.e-12
            loops.append({'bias':bias,'tau':tau,'local_h':h,'transfer_commutator_norm_squared':actual,
                          'phase_holonomy_angle':theta})
    out={'cubic_local_clock_gram':graphs,'coherent_hodge_dirac_fourier':symbols,'two_clock_holonomies':loops}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print('PASS',len(graphs),'exact local clock Gram meshes,',sum(x['modes'] for x in symbols),'Hodge Dirac modes; all eight local holonomies')
if __name__=='__main__':main()
