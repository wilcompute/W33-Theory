"""Simultaneous optimal classical+quantum memory for causal qutrit stabilizer combs.
Exact GF(3) decoder, future encoder and link products.
"""
import numpy as np
from finitefield import basis,rank,rr,null,meet_zero,eq,iso,form,J,causal,sample
from collections import Counter
from pathlib import Path
import json

def split_basis(L,cut):
    W=L.copy();pairs=[]
    while True:
        f=form(W[:,:cut],W[:,:cut]);loc=np.argwhere(f)
        if len(loc)==0:break
        i,j=loc[0];a=W[i].copy();b=W[j]*pow(int(f[i,j]),-1,3)%3
        pairs.extend([a,b])
        W=np.delete(W,[i,j],axis=0)
        W=basis((W-form(W[:,:cut],b[None,:cut])*a+form(W[:,:cut],a[None,:cut])*b)%3)
    Z=np.array(pairs,int).reshape(-1,L.shape[1]);R=W
    assert eq(np.vstack((Z,R)),L)
    return Z,R

def extend(U,V):
    """Return rows of V completing U to its sum with V."""
    W=basis(U);out=[]
    for v in V:
        N=basis(np.vstack((W,v)))
        if len(N)>len(W):out.append(v);W=N
    return np.array(out,int).reshape(len(out),V.shape[1])

def solve_rows(W,X):
    """For independent row basis W, return coefficients of rows X."""
    R,piv=rr(W); assert len(R)==len(W)
    aug=np.column_stack((W[:,piv].T,X[:,piv].T))
    s,p=rr(aug)
    assert p==list(range(len(W)))
    ans=s[:,len(W):].T
    assert not np.any((ans@W-X)%3)
    return ans

def compress(L,Bmap,memmap,tail):
    """Apply future decoder to last tail coordinates: retain only image of Bmap."""
    n=L.shape[1]
    # solve x L_tail = y Bmap
    T=np.vstack((L[:,n-tail:] if tail else L[:,n:],(-Bmap)%3))
    ker=null(T.T)
    assert ker.shape[1]==len(L)+len(Bmap)
    left=ker[:,:len(L)]@L[:,:n-tail]%3
    right=ker[:,len(L):]@memmap%3
    return basis(np.column_stack((left,right)))

def cut(L,k):
    N=L.shape[1];a=4*k;b=N-a
    Z,R=split_basis(L,a);e=len(Z)//2
    LA=meet_zero(L,list(range(a,N))); LB=meet_zero(L,list(range(a)))
    RB=R[:,a:]; localB=LB[:,a:]
    G=extend(localB,RB);c=len(G);m=2*(e+c)
    assert c==len(L)-len(LA)-len(LB)-2*e
    # Accessible decoder observables: Bell B axes (sign-corrected)
    # plus only the Z axis of each classical label.
    Q=Z[:,a:]*np.tile([1,-1],e)[:,None]%3
    Bmap=np.vstack((Q,G))
    memmap=np.zeros((2*e+c,m),int);memmap[:2*e,:2*e]=np.eye(2*e,dtype=int)
    for j in range(c):memmap[2*e+j,2*e+2*j+1]=1
    assert rank(Bmap)==len(Bmap)
    assert np.array_equal(form(Bmap,Bmap),form(memmap,memmap))
    past=compress(L,Bmap,memmap,b)
    # Encode the entire future directly: find B coordinate modulo B-only,
    # then match transpose pairing in the normalized Choi link.
    W=np.vstack((Bmap,localB));assert rank(W)==len(W)
    coeff=solve_rows(W,L[:,a:])
    lam=coeff[:,:len(Bmap)]@memmap%3
    flip=np.tile([1,-1],e+c)
    future=basis(np.column_stack((lam*flip,L[:,a:])))
    assert iso(past) and iso(future)
    assert causal(future,(N-a)//4,extra=m) if b else not len(future)
    assert len(past)==len(L)-len(LB);assert len(future)==len(L)-len(LA)
    return dict(e=e,c=c,m=m,past=past,future=future,Bmap=Bmap,memmap=memmap)

def link(P,T,a,m):
    """Contract last m coordinates of P with first m of T."""
    P=P.copy();P[:,a:]=P[:,a:]*np.tile([1,-1],m//2)%3
    V=np.vstack((P[:,a:],-T[:,:m]%3));K=null(V.T)
    return basis(np.column_stack((K[:,:len(P)]@P[:,:a]%3,K[:,len(P):]@T[:,m:]%3)))

def main():
    rng=np.random.default_rng(5012027); stats={};maxq=maxc=0;total=0;worst=0
    for n,number in [(2,250),(3,250),(4,180),(5,120),(6,80),(8,30)]:
        counts=Counter()
        for i in range(number):
            L=sample(n,rng);past=np.zeros((0,0),int);prev=cut(L,0)
            for k in range(n):
                new=cut(L,k+1)
                T=compress(prev['future'],new['Bmap'],new['memmap'],4*(n-k-1))
                m=prev['m'];mnew=new['m']
                assert iso(T)
                # ordinary CPTP from previous memory+new input to next output+new memory
                assert not len(meet_zero(T,list(range(m+2,m+4+mnew))))
                # old classical Pauli X directions absent; new flags dephased
                assert not np.any(T[:,[2*prev['e']+2*j for j in range(prev['c'])]])
                assert not np.any(T[:,[m+4+2*new['e']+2*j for j in range(new['c'])]])
                past=link(past,T,4*k,m)
                assert eq(past,new['past'])
                counts[(new['e'],new['c'])]+=1
                maxq=max(maxq,new['e']);maxc=max(maxc,new['c']);total+=1
                worst=max(worst,rank(T))
                prev=new
            assert eq(past,L)
        stats[str(n)]={','.join(map(str,k)):v for k,v in sorted(counts.items())}
    out=dict(transition_checks=total,maximum_quantum_exponent=maxq,maximum_classical_exponent=maxc,maximum_transition_stabilizer_rank=worst,counts=stats)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='counts'}))
if __name__=='__main__':main()
