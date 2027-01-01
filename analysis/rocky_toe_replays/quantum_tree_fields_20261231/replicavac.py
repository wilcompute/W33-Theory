"""Four identical qutrit triple records; exact finite bosonic comparison Hamiltonian."""
import itertools as it, math, json
from collections import Counter
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import LinearOperator,eigsh

N=4
def sign(p):return (-1)**sum(p[i]>p[j] for i,j in it.combinations(range(len(p)),2))
def construct(pure_left=False):
    # local axes F,L,R (L omitted for pure branch)
    dims=(3,1,3) if pure_left else (3,3,3)
    d=np.prod(dims); shape=dims*N
    # sorted occupation normalized basis over d modes
    basis=np.array(list(it.combinations_with_replacement(range(d),N)))
    dim=len(basis)
    def enc(x):return x@d**np.arange(N-1,-1,-1)
    indices=np.arange(d**N)
    slots=np.array(np.unravel_index(indices,(d,)*N)).T
    rankmap=np.zeros(d**N,dtype=np.int32);rankmap[enc(basis)]=np.arange(dim)
    lab=rankmap[enc(np.sort(slots,axis=1))]
    norms=np.sqrt(np.bincount(lab,minlength=dim))
    def extend(v):return v[lab]/norms[lab]
    def compress(v):return np.bincount(lab,weights=v,minlength=dim)/norms
    # transformed full vectors: apply permutation separately on designated subsystem
    def perm(v,axis,p):
        order=list(range(3*N))
        for j,k in enumerate(p):order[3*j+axis]=3*k+axis
        return v.reshape(shape).transpose(order).ravel()
    def swap(v,axis,i,j):
        p=list(range(N));p[i],p[j]=j,i
        return perm(v,axis,p)
    def anti2(v,a,i=0,j=1):return (v-swap(v,a,i,j))/2
    def anti3(v,a):return sum(sign(p)*perm(v,a,tuple(p)+(3,)) for p in it.permutations(range(3)))/6
    sub=np.array(np.unravel_index(indices,shape))
    bal=(sub[0]==sub[3])-1/3
    # phase operator X_0 X_1^dag; real symmetric part
    def phase(v):
        V=v.reshape(shape)
        return (np.roll(V,(1,-1),(0,3)).ravel()+np.roll(V,(-1,1),(0,3)).ravel())/2
    def terms(v):
        x=extend(v)
        L=anti2(x,1);R=anti2(x,2)
        return [compress(t) for t in (L,R,anti3(x,1),anti3(x,2),anti2(L,2,2,3),bal*x,phase(x))]
    def matvec(v):
        L,R,LL,RR,LR,B,P=terms(v)
        return L+R-3*(LL+RR)-5*LR-B-P
    def product(H):
        h=H.ravel()
        return np.prod(h[basis],axis=1)*norms
    def marginal(v,axis):
        full=np.moveaxis(extend(v).reshape(shape),axis,0).reshape(dims[axis],-1)
        return np.linalg.eigvalsh(full@full.conj().T).tolist()
    return dim,matvec,terms,product,basis,norms,marginal

def test():
    out={}
    w=np.exp(2j*np.pi/3);h=w**(np.arange(3)**2)/np.sqrt(3)
    _,_,v=np.linalg.svd(h.conj()[None,:],full_matrices=True);b=v[1:].conj().T
    for pure in (True,False):
        dim,m,t,product,basis,norms,marginal=construct(pure)
        label='pure_left' if pure else 'unrestricted'
        # validate independent product expectation and symmetric operator
        H=np.zeros((3,1 if pure else 3,3),complex);H[:,0,:2]=b/np.sqrt(2)
        P=product(H); prod=float((np.vdot(P.real,m(P.real))+np.vdot(P.imag,m(P.imag))).real)
        assert abs(prod-.25)<1e-10
        rnd=np.random.default_rng(31);a=rnd.normal(size=dim); a/=np.linalg.norm(a);c=rnd.normal(size=dim);c/=np.linalg.norm(c)
        assert abs(a@m(c)-c@m(a))<1e-10
        op=LinearOperator((dim,dim),matvec=m,dtype=np.float64)
        eig,vec=eigsh(op,k=3,which='LA',v0=a,tol=1e-9)
        z=vec[:,-1]; assert eig[-1]>.25
        quantities=[float(z@q) for q in t(z)]
        # Determinant-square symmetric pure-left entangled witness: explicit rank-two F,R orbit
        if pure:
            modes=[]
            for i,j in it.product(range(2),repeat=2):
                hmode=np.zeros((3,1,3),complex); hmode[:,0,j]=b[:,i]; modes.append(hmode.ravel())
            def term(ids):
                return norms*sum(np.prod(np.stack([modes[ids[p[j]]][basis[:,j]] for j in range(4)],axis=1),axis=1) for p in it.permutations(range(4)))/math.factorial(4)
            witness=term([0,0,3,3])-2*term([0,1,2,3])+term([1,1,2,2])
            # creator-polynomial mapping to first-quantized symmetric tensor: no extra factorials
            witness/=np.linalg.norm(witness)
            witness_score=float((np.vdot(witness.real,m(witness.real))+np.vdot(witness.imag,m(witness.imag))).real)
            assert witness_score>.25
        else:witness_score=None
        residual=float(np.linalg.norm(m(z)-eig[-1]*z))
        assert residual<1e-7
        assert abs(eig[-1]-(5/6 if pure else 11/12))<1e-8
        out[label]=dict(dimension=dim,product_score=prod,highest_observed_eigenvalue=round(float(eig[-1]),12),residual_pass=True,terms=[round(x,12) for x in quantities],one_body_full_rank=[bool(min(marginal(z,i))>1e-6) for i in range(3)],casimirs_LR=[round(28/3-12*quantities[i],12) for i in (0,1)],determinant_square_witness=witness_score)
        print(label,out[label],flush=True)
    return out
if __name__=='__main__':
    out=test();Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
