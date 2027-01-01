"""Explicit three-slot causal Choi dilation with all two cut twirls inserted."""
import random,itertools as it,json
from pathlib import Path
import numpy as np
from memory_profile import support,profile,rank,sj,null,gram
q=3;omega=np.exp(2j*np.pi/q)

def labels(n):
    return np.array(list(it.product(range(q),repeat=n)),dtype=np.int64)

def monomial(w):
    w=np.array(w);n=len(w)//2
    a=labels(n);x=w[::2];z=w[1::2]
    power=(a@z+pow(2,-1,q)*int(x@z))%q
    tgt=(a+x)%q
    perm=tgt@(q**np.arange(n-1,-1,-1))
    return perm,omega**power

def weyl(w):
    p,amp=monomial(w)
    out=np.zeros((len(p),len(p)),complex);out[p,np.arange(len(p))]=amp
    return out

def projection(S):
    n=S.shape[1]//2;k=len(S);d=q**n
    P=np.zeros((d,d),complex);col=np.arange(d)
    for a in it.product(range(q),repeat=k):
        w=(np.asarray(a,dtype=np.int64)@S)%q
        p,v=monomial(w)
        P[p,col]+=v/q**k
    assert np.max(np.abs(P-P.conj().T))<1e-10
    return P

def extend_basis(S,L):
    B=S.copy();new=[]
    for x in L:
        E=np.vstack([B,x])
        if rank(E,q)>len(B):
            new.append(x);B=E
    return new

def twirl_mats(V,P,Sj):
    U=[];pull=0.;comm=0.;trace=0.
    for x in extend_basis(Sj,null(sj(P),q)):
        W=weyl(x)
        u=(V.conj().T@W@V).T
        assert np.linalg.norm(u.conj().T@u-np.eye(len(u)))<1e-10
        pull=max(pull,float(np.max(np.abs(W@V-V@u.T))))
        assert np.all(gram(P,x[None,:],q)==0)
        U.append(u)
    return U,pull

def make_step(Vprev,V):
    R=Vprev.shape[1];D=Vprev.shape[0];Rn=V.shape[1]
    psi=V.reshape(D,9,Rn)/np.sqrt(Rn)
    L=np.einsum('pa,pic->ica',Vprev.conj(),psi,optimize=True)*np.sqrt(R)
    err=float(np.max(abs(np.einsum('ica,icb->ab',L.conj(),L)-np.eye(R))))
    # actual physical data input isometry: Choi reference A next, physical B next
    W=(L.reshape(3,3,Rn,R).transpose(1,2,3,0)*np.sqrt(q)).reshape(3*Rn,3*R)
    err2=float(np.max(abs(W.conj().T@W-np.eye(3*R))))
    assert max(err,err2)<2e-10
    return L,err2

def step(r,L,last=False):
    # rho: past,E_in,past',E_in'; L: A B combined,E_out,E_in
    if last:
        out=np.einsum('paqb,ica,jcb->piqj',r,L,L.conj(),optimize=True)
        d=out.shape[0]*9
        return out.reshape(d,d)
    out=np.einsum('paqb,ica,jdb->picqjd',r,L,L.conj(),optimize=True)
    D=out.shape[0]*9;R=L.shape[1]
    return out.reshape(D,R,D,R)

def CE(r,U):
    for u in U:
        powers=[np.eye(len(u),dtype=complex),u,u@u]
        r=sum(np.einsum('ca,paqb,db->pcqd',w,r,w.conj(),optimize=True)
              for w in powers)/q
    return r

def CE_super(U,R):
    P=np.eye(R*R,dtype=complex)
    for u in U:
        P=(sum(np.kron(w.conj(),w)for w in (np.eye(R),u,u@u))/q)@P
    d=int(round(np.trace(P).real))
    err=max(float(np.max(abs(P@P-P))),float(np.max(abs(P-P.conj().T))))
    assert err<1e-10
    return d,err

def case(path,seed):
    S=support(path,q,random.Random(seed))
    final=projection(S);final/=np.trace(final).real
    Vprev=np.array([[1]],complex);r=np.ones((1,1,1,1),complex);rt=r.copy()
    info=[];k=0;p=profile(S,path,q)
    for j,dr in enumerate(path,1):
        k+=dr;Sj=S[:k,:4*j]
        P=projection(Sj)
        vals,V=np.linalg.eigh(P)
        V=V[:,vals>.5]
        assert V.shape[1]==q**(2*j-k) and np.max(np.abs(V@V.conj().T-P))<1e-10
        L,err=make_step(Vprev,V)
        r=step(r,L,last=j==len(path))
        rt=step(rt,L,last=j==len(path))
        if j<len(path):
            U,pull=twirl_mats(V,S[:,:4*j],Sj)
            dim,ce=CE_super(U,V.shape[1])
            e,c=p[j-1]
            assert dim==q**(2*e+c)
            rt=CE(rt,U)
            info.append(dict(cut=j,coherent=e,classical=c,prefix_purifier=V.shape[1],
                   compressed_dimension=q**(e+c),predictive_operator_dimension=dim,
                   twirl_generators=len(U),pullback_error=pull,conditional_expectation_error=ce,
                   physical_step_isometry_error=err))
        Vprev=V
    err0=float(np.max(abs(r-final)));err1=float(np.max(abs(rt-final)))
    assert max(err0,err1)<2e-10
    return dict(path=path,seed=seed,support=S.tolist(),cuts=info,target_trace=float(np.trace(final).real),
                uncompressed_error=err0,all_cut_twirl_error=err1,minimum_eigenvalue=float(np.linalg.eigvalsh(rt)[0]))

def main():
    controls=[]
    # Mixed rank paths and actual nontrivial memory compression on both cuts.
    for path,seed in [([1,1,2],79),([2,0,2],83),([1,2,1],96),([0,2,2],102),([1,1,1],111)]:
        x=case(path,seed);controls.append(x)
        print(path,[(r['coherent'],r['classical'],r['prefix_purifier'],r['compressed_dimension'])for r in x['cuts']],x['all_cut_twirl_error'],flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(controls,indent=2)+'\n',encoding='utf-8')
    print('PASS direct physical 729-dimensional Choi controls')
if __name__=='__main__':main()
