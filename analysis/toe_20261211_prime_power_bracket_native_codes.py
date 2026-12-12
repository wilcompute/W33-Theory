"""Odd prime-power affine code existence and bracket-native E8 encoding."""
import numpy as np
from itertools import product,combinations
from math import comb,sqrt
from fractions import Fraction as F
from toe_20261211_exceptional_casimir_recovery_bound import ceiling

def gf9():
    n=9
    def add(x,y):return (x%3+y%3)%3+3*((x//3+y//3)%3)
    def mul(x,y):return (x%3*(y%3)-x//3*(y//3))%3+3*((x%3*(y//3)+x//3*(y%3))%3)
    G=[tuple(add(mul(a,i),b) for i in range(n)) for a in range(1,n) for b in range(n)]
    assert len(set(G))==72 and len({(g[0],g[1]) for g in G})==72
    seed=(0,1,3,2,4,5,6,7,8);A=np.zeros((2,)*n+(2,),dtype=np.int64)
    for a in range(2):
        for x in product((0,1),repeat=4):
            v=(a,)+sum(((b,1-b) for b in x),());bits=[0]*n
            for j,s in enumerate(seed):bits[s]=v[j]
            A[tuple(bits)+(a,)]=(-1)**sum(x)
    B=sum(A.transpose(g+(n,)) for g in G);V=B.reshape(-1,2)
    norm=int((V.T@V)[0,0]);assert norm==1728 and np.array_equal(V.T@V,norm*np.eye(2,dtype=int))
    for g in G:assert np.array_equal(B.transpose(g+(n,)),B)
    for h in [np.array([[0,1],[1,0]]),np.array([[0,-1],[1,0]]),np.diag([1,-1])]:
        HV=sum(np.moveaxis(np.tensordot(h,B,axes=(1,k)),0,k) for k in range(n)).reshape(-1,2)
        assert np.array_equal(HV,V@h)
    rho=None
    for i,j in combinations(range(n),2):
        W=B.transpose((n,i,j)+tuple(k for k in range(n) if k not in (i,j))).reshape(8,-1);R=W@W.T
        if rho is None:rho=R
        assert np.array_equal(rho,R)
        assert np.array_equal((R-576*np.eye(8,dtype=int))@(R-288*np.eye(8,dtype=int)),np.zeros((8,8),int))
    a=F(1,3);b=F(1,3)
    return dict(N=9,group_order=72,norm_squared=norm,exact_pair_checks=36,F2=float(a)+(sqrt(float(a/3))+sqrt(float(2*b/3)))**2)

def prime_powers():
    rows=[]
    for p in (3,5,7,11,13):
        for r in (1,2,3):
            n=p**r;m=(n-1)//2
            f=comb(n,m)-comb(n,m-1)
            char=lambda k:comb(n//p,k//p) if k%p==0 else 0
            dim,rem=divmod(f+(n-1)*(char(m)-char(m-1)),n)
            assert rem==0 and (dim>0)==(n>=5)
            rows.append(dict(p=p,r=r,N=n,translation_invariants_positive=dim>0,decimal_digits=len(str(dim))))
    return rows

def bracket(d,dim,C,Cs,signs):
    c=[1-F(x)/(2*C) for x in Cs];out=[]
    for k in (2,-6):
        Z=4+F(2*k,d)
        if not Z:continue
        ev=[(3-k*s*x)/d**2/Z for s,x in zip(signs,c)]
        ev[0]+=(1+F(k,d))/Z
        p=[x*y for x,y in zip(dim,ev)]
        assert min(ev)>=0 and sum(p)==1 and sum(a*b for a,b in zip(p,c))==F(1,4)
        out.append(dict(cross_coefficient=k,normalization=str(Z),eigenvalues=list(map(str,ev)),F=(sum(r*sqrt(float(x)) for r,x in zip(dim,ev))/d)**2))
    return out

def su3_direct():
    # Hermitian orthonormal Gell-Mann generators with Tr(Ta Tb)=delta/2.
    d=8;Ts=[]
    for i,j in combinations(range(3),2):
        X=np.zeros((3,3),complex);X[i,j]=X[j,i]=.5;Ts.append(X)
        Y=np.zeros((3,3),complex);Y[i,j]=-.5j;Y[j,i]=.5j;Ts.append(Y)
    Ts.extend([np.diag([.5,-.5,0]),np.diag([1,1,-2])/(2*sqrt(3))])
    f=np.array([[[(-2j*np.trace((a@b-b@a)@c)).real for c in Ts] for b in Ts] for a in Ts])
    assert np.allclose(np.einsum('ikl,jkl->ij',f,f),3*np.eye(d))
    D=f/sqrt(3*d);I=np.eye(d);P=np.outer(I.ravel(),I.ravel())
    A=np.einsum('ibl,jal->iajb',D,D).reshape(d*d,d*d)
    Vs=[np.moveaxis(np.einsum('ia,jkl->ijkla',I,D),0,r) for r in range(4)]
    for phase in range(4):
        z=1j**phase;k=-6 if phase==2 else 2;Z=4+2*k/d
        V=sum(z**r*Vs[r] for r in range(4))/sqrt(Z)
        assert np.allclose(V.reshape(-1,d).conj().T@V.reshape(-1,d),I)
        expected=((1+k/d)*P+k*A+3/d*np.eye(d*d))/Z
        for r in range(4):
            W=V.transpose((r,4)+tuple(j for j in range(4) if j!=r)).reshape(d*d,-1)
            assert np.allclose(W@W.conj().T,expected)
    return dict(d=8,direct_site_channel_checks=16)

if __name__=='__main__':
    import json
    print(json.dumps(dict(gf9=gf9(),prime_powers=prime_powers(),su3_direct=su3_direct(),E8_bracket=bracket(248,[1,248,3875,27000,30380],F(30),[0,30,48,62,60],[1,-1,1,1,-1]),E8_four_carrier_ceiling=ceiling(248,[1,248,3875,27000,30380],F(30),[0,30,48,62,60],4)),indent=2))
