"""Exact sharp product front in locally twirled partial-SWAP circuits."""
from fractions import Fraction as F
import json,itertools
import numpy as np
from math import sqrt
def transition(d,t):
    q=d*d-1; h=2*t*(1-t)
    return [[1,0,0,0],[0,(1-t)**2,t*t,h],[0,t*t,(1-t)**2,h],[0,h/q,h/q,1-2*h/q]]
def pair(d):
    q=F(d*d-1,d*d);t=F(2,d*d+1);P=transition(d,t)
    a=1-P[2][2];b=(1-q)*a
    assert P[2][3]/a==q # front advances, old boundary becomes equilibrium
    out=[(1-q)*P[1][j]+q*P[3][j] for j in range(4)]
    assert out[2]==b and out[3]/(1-b)==q
    eq=[(1-q)**2,(1-q)*q,q*(1-q),q*q]
    assert [sum(eq[i]*P[i][j] for i in range(4)) for j in range(4)]==eq
    pO=(1-b)/(2-a-b);pI=1-pO
    v=pO*a-pI*b
    assert v==t
    lam2=(a+b+2*(a-b)*v-2*v*v)/(2-a-b)
    assert lam2-v*v==t*(1+t)
    return t,q,a,b
def basis(d):
    # Weyl orthonormal under normalized Hilbert-Schmidt.
    sh=np.roll(np.eye(d),1,axis=0);z=np.diag(np.exp(2j*np.pi*np.arange(d)/d))
    return [np.linalg.matrix_power(sh,x)@np.linalg.matrix_power(z,y) for x in range(d) for y in range(d)]
def test_matrix(d,t):
    B=basis(d);S=np.eye(d*d).reshape(d,d,d,d).transpose(1,0,2,3).reshape(d*d,d*d)
    U=sqrt(1-t)*np.eye(d*d)+1j*sqrt(t)*S
    flat=np.array([np.kron(a,b).reshape(-1) for a,b in itertools.product(B,B)])/d
    tags=np.array([2*(a!=0)+(b!=0) for a,b in itertools.product(range(d*d),repeat=2)])
    M=np.zeros((4,4))
    for k,b in enumerate(flat):
        op=b.reshape(d*d,d*d);v=(U.conj().T@op@U).reshape(-1)
        probs=abs(flat.conj()@v)**2
        for j in range(4):M[tags[k],j]+=sum(probs[tags==j])/sum(tags==tags[k])
    return float(np.max(abs(M-np.array(transition(d,t),float))))
def front_distribution(n,a,b):
    p=np.zeros((2,2*n+1));p[0,n]=1
    for _ in range(n):
        old=p;p=np.zeros_like(p)
        p[0,1:]+=a*old[0,:-1];p[1]+=(1-a)*old[0]
        p[0]+=(1-b)*old[1];p[1,:-1]+=b*old[1,1:]
    xs=np.arange(-n,n+1);m=float(p.sum(axis=0)@xs)
    return m/n,float(p.sum(axis=0)@(xs-m)**2/n),float(p.sum())
def full_support(d,n=12,layers=4):
    t,q,a,b=pair(d);P=np.array(transition(d,float(t)));q=float(q);a=float(a);b=float(b)
    # indexing bit i as site i; reference half-space i<r independent.
    r0=5;N=2**n;idx=np.arange(N)
    def shock(r):
        out=np.zeros(N)
        for i in range(2**r):out[(1<<r)|i]=q**i.bit_count()*(1-q)**(r-i.bit_count())
        return out
    s=shock(r0);ref={r0:1.}
    err=0.
    for step in range(layers):
        start=(r0+step)%2
        for i in range(start,n-1,2):
            tags=((idx>>i)&1)*2+((idx>>(i+1))&1);base=idx&~((1<<i)|(1<<(i+1)));ns=np.zeros(N)
            for tag in range(4):
                dest=base|((tag>>1)<<i)|((tag&1)<<(i+1))
                np.add.at(ns,dest,s*P[tags,tag])
            s=ns
        nr={}
        for r,w in ref.items():
            if r%2==start: pairs=[(r+1,a),(r,1-a)]
            else:pairs=[(r-1,b),(r,1-b)]
            for j,v in pairs:nr[j]=nr.get(j,0)+w*v
        ref=nr;exp=sum(w*shock(r) for r,w in ref.items());err=max(err,float(np.max(abs(exp-s))))
    assert err<1e-12
    return err
def main():
    rows=[];merr=0
    for d in (2,3,4,5,7):
        t,q,a,b=pair(d)
        drift,var,norm=front_distribution(1000,float(a),float(b))
        rows.append(dict(d=d,t=str(t),advance=str(a),retreat=str(b),asymptotic_drift=str(t),asymptotic_variance_per_layer=str(t*(1+t)),finite_drift=drift,finite_variance_per_layer=var,normalization=norm,full_support_error=full_support(d)))
        if d<=4:
            for x in (float(t),.75,.12,1.):merr=max(merr,test_matrix(d,x))
    assert merr<1e-12
    # Native order-three t=3/4 fails the exact sharp product-front condition.
    P=transition(3,F(3,4));behind=P[2][3]/(1-P[2][2])
    assert behind==F(2,5)
    print(json.dumps(dict(results=rows,matrix_error=merr,native_qutrit_behind_after_advance=str(behind),stationary_qutrit_density='8/9',scope='ensemble-averaged locally twirled partial SWAP; equilibrium half-space input, not microscopic light speed'),indent=2))
if __name__=='__main__':main()
