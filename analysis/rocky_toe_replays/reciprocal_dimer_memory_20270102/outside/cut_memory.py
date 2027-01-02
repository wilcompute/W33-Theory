"""Exact finite-field fixed-cut memory factorization for qutrit stabilizer combs."""
import numpy as np
import json
from pathlib import Path
from collections import Counter
P=3

def rr(a):
    a=np.array(a,dtype=int).copy()%P
    r=0; piv=[]
    for c in range(a.shape[1]):
        nz=np.flatnonzero(a[r:,c])
        if not len(nz): continue
        k=r+nz[0]; a[[r,k]]=a[[k,r]]; a[r]=a[r]*pow(int(a[r,c]),-1,P)%P
        for i in range(len(a)):
            if i!=r: a[i]=(a[i]-a[i,c]*a[r])%P
        piv.append(c); r+=1
        if r==len(a): break
    return a[:r],piv

def basis(a): return rr(a)[0]
def rank(a): return len(basis(a))
def null(a):
    a=np.asarray(a,dtype=int); z,piv=rr(a)
    free=[j for j in range(a.shape[1]) if j not in piv]
    out=np.zeros((len(free),a.shape[1]),int)
    for i,j in enumerate(free):
        out[i,j]=1
        out[i,piv]=-z[:,j]%P
    return out

def eq(a,b): return np.array_equal(basis(a),basis(b))
def meet_zero(L,cols): return basis(null(L[:,cols].T)@L%P)
def J(d): return np.kron(np.eye(d//2,dtype=int),np.array([[0,1],[-1,0]]))
def form(a,b): return a@J(a.shape[-1])@b.T%P
def iso(a): return not np.any(form(a,a))
def causal(L,n,extra=0):
    # extra=2: persistent memory input added before I1; include in first slot.
    for j in range(1,n+1):
        end=extra+4*j
        z=meet_zero(L,list(range(end,L.shape[1])))
        z=meet_zero(z,[end-2,end-1])
        prev=0 if j==1 else end-4
        if not eq(z,meet_zero(L,list(range(prev,L.shape[1])))): return False
    return True

def sample(n,rng):
    L=np.zeros((0,4*n),int)
    for j in range(n):
        r=int(rng.integers(3)); end=4*(j+1)
        for i in range(r):
            # target restriction (output basis i), orthogonal to L
            old=L[:,:end-2]
            coeff=old@J(end-2)
            out=np.eye(2,dtype=int)[i]
            rhs=-(L[:,end-2:end]@J(2)@out)%P
            aug=np.column_stack((coeff,rhs))
            R,pi=rr(aug)
            if end-2 in pi: return sample(n,rng)
            ns=null(coeff)
            y=np.zeros(end-2,int); y[pi]=R[:,-1]
            if len(ns): y=(y+rng.integers(0,3,len(ns))@ns)%P
            x=np.r_[y,out,np.zeros(4*n-end,int)]
            L=np.vstack((L,x))
    assert iso(L) and causal(L,n)
    return basis(L)

def split(L,k):
    cut=4*k; W=L.copy(); pairs=[]
    while True:
        f=form(W[:,:cut],W[:,:cut]); loc=np.argwhere(f)
        if len(loc)==0: break
        i,j=loc[0]; a=W[i].copy(); b=W[j]*pow(int(f[i,j]),-1,P)%P
        pairs.extend([a,b])
        W=np.delete(W,[i,j],axis=0)
        W=(W-form(W[:,:cut],b[None,:cut])*a+form(W[:,:cut],a[None,:cut])*b)%P
        W=basis(W)
    e=len(pairs)//2; Z=np.array(pairs,int).reshape(-1,L.shape[1]); R=W
    assert eq(np.vstack((Z,R)),L)
    assert np.array_equal(form(Z[:,:cut],Z[:,:cut]),J(2*e)%P)
    assert np.array_equal(form(Z[:,cut:],Z[:,cut:]),-J(2*e)%P)
    assert not np.any(form(R[:,:cut],Z[:,:cut]))
    assert not np.any(form(R[:,cut:],Z[:,cut:]))
    # Factor Bell links with memory coordinate transposed on past side:
    # (a_i, X) (a'_i,-Z); future (X,b_i),(Z,b'_i).
    trans=np.tile([1,-1],e)
    A=np.vstack((np.column_stack((Z[:,:cut],np.diag(trans))),np.column_stack((basis(R[:,:cut]),np.zeros((rank(R[:,:cut]),2*e),int)))))%P
    B=np.vstack((np.column_stack((np.eye(2*e,dtype=int),Z[:,cut:])),np.column_stack((np.zeros((rank(R[:,cut:]),2*e),int),basis(R[:,cut:])))))%P
    assert iso(A) and iso(B)
    # complete future process on first input + memory input.
    assert causal(B,(L.shape[1]-cut)//4,extra=2*e)
    # summing instrument over allowed classical A-remainder chars leaves precisely previous prefix.
    Aonly=meet_zero(R,list(range(cut,L.shape[1])))
    LA=meet_zero(L,list(range(cut,L.shape[1])))
    assert eq(Aonly,LA)
    assert rank(R[:,:cut])>=rank(LA)
    LB=meet_zero(L,list(range(cut)))
    classical=rank(R[:,:cut])-rank(LA)
    assert classical==len(R)-len(LA)-len(LB)
    # coefficient matrix in paired Pauli bases: block-diagonal rank one
    # blocks indexed by L/(L_A+L_B); exact number of nonzero blocks.
    assert len(L)-len(LA)-len(LB)==2*e+classical
    # matching memory via transpose gives global stabilizers and consistency of group dimensions.
    assert len(Z)+rank(R)==len(L)
    # Quotient to future conditional stabilizer group: all later cut forms
    # pull back exactly under replacement of past by the Bell-memory labels.
    pull=np.vstack((np.column_stack((np.eye(2*e,dtype=int),Z[:,cut:])),
                    np.column_stack((np.zeros((len(R),2*e),int),R[:,cut:]))))
    assert eq(pull,B)
    for d in range(4,L.shape[1]-cut,4):
        assert np.array_equal(form(pull[:,:2*e+d],pull[:,:2*e+d]),form(np.vstack((Z,R))[:,:cut+d],np.vstack((Z,R))[:,:cut+d]))
    # Matching local rank is preserved by any spanning basis after quotient.
    return e,classical,2*e+classical

def main():
    rng=np.random.default_rng(20270102); counts={}; allclass={}; cases=0; maxe=0
    for n,num in [(2,1600),(3,900),(4,600),(5,300),(6,160)]:
        ct=Counter(); nc=0
        for _ in range(num):
            L=sample(n,rng); ee=[]
            for k in range(1,n):
                e,c,r=split(L,k); ct[(k,e,c)]+=1; ee.append(e); cases+=1; maxe=max(maxe,e)
            # all cuts zero implies every single-slot restriction commutes
            if not any(ee):
                nc+=1
                assert all(iso(L[:,4*j:4*j+4]) for j in range(n))
        counts[str(n)]={','.join(map(str,k)):v for k,v in sorted(ct.items())}
        allclass[str(n)]=nc
    result={'seed':20270102,'cut_tests':cases,'max_bell_pairs':maxe,'cut_counts_k_e_classical_exponent':counts,'all_classical_processes':allclass}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='cut_counts_k_e_classical_exponent'}))
if __name__=='__main__':main()
