"""Exact perturbative check: a shared gauge-preserving charge triplet.
Q_i = x_i - x_(i-1) for the oriented square, and 9 denotes the vacuum.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product
import sympy as sp
import numpy as np

d=4
vac=(9,)*d
def toggle(a,q):
    if a==9:return q
    if a==-q:return 9
    return None
def edges(st):
    x,m=st
    for i in range(d):
        j=(i+1)%d
        for q in (-1,0,1):
            w=toggle(m[i],q); z=toggle(m[j],-q)
            if w is None or z is None: continue
            xx=list(x); mm=list(m); xx[i]+=q; mm[i]=w;mm[j]=z
            assert all((0 if mm[k]==9 else mm[k])==xx[k]-xx[k-1] for k in range(d))
            yield (tuple(xx),tuple(mm)),i,q
def gap(st):return sum(z!=9 for z in st[1])
def effective(p,amplitude):
    def step(src,den=1,end=False):
        dst=defaultdict(lambda:0)
        for s,c in src.items():
            for r,i,q in edges(s):
                coef=amplitude(s[0][i],q)
                if coef and (r[1]==vac)==end:
                    dst[r]+=c*coef/(1 if end else gap(r)**den)
        return {key:sp.expand(v) for key,v in dst.items()}
    v={p:sp.Integer(1)}
    A=step(step(v),end=True);B=step(step(v,2),end=True)
    C=step(step(step(step(v))),end=True)
    return A,B,C
def algebra():
    m,u,h=sp.symbols('m u h')
    p=((0,)*4,vac)
    def amp(k,q):return 1 if q==1 else 1-u*(m+k)*(m+k-1) if q==-1 else h*(m+k)
    A,B,C=effective(p,amp)
    def neutral(f):
        pp=sp.Poly(f,h)
        assert all(n%2==0 for (n,),c in pp.terms())
        return sp.factor(sum(c*(2*u)**(n//2) for (n,),c in pp.terms()))
    assert neutral(A[p])==4 and neutral(B[p])==2
    assert neutral(C[((1,)*4,vac)])==sp.Rational(5,2)
    H4=sp.expand(neutral(8-C[p]))
    print('symbolic H2 = -4; upward ring coefficient = -5/2')
    print('symbolic H4 diagonal =',H4)
    return m,u,H4

def physical(S):
    K=S*(S+1)
    states=[]
    vrange=range(-S,S+1)
    for x in product(vrange,repeat=4):
        Q=[x[i]-x[i-1] for i in range(4)]
        if max(map(abs,Q))<=1:
            states.extend((x,a) for a in product(*[(0,9) if v==0 else (v,) for v in Q]))
    ids={t:i for i,t in enumerate(states)}
    n=len(states);V=np.zeros((n,n));E=np.array([gap(t) for t in states])
    def amp(m,q):return m*np.sqrt(2./K) if not q else np.sqrt(max(0.,1-m*(m+q)/K))
    for a,s in enumerate(states):
        for t,i,q in edges(s):
            aa=amp(s[0][i],q)
            if aa:V[ids[t],a]-=aa
    assert np.max(abs(V-V.T))<1e-14
    return n,V,E
if __name__=='__main__':
    m,u,H4=algebra()
    for S in (1,2,3,5,10,20,40):
        K=S*(S+1)
        for j in range(-S,S+1):
            p=((j,)*4,vac)
            def a(x,q):
                if q==1:return sp.Rational(S-x,K)
                if q==-1:return sp.Integer(S+x)
                return sp.sqrt(sp.Rational(2,K))*x
            A,B,C=effective(p,a)
            assert A[p]==4 and B[p]==2
            assert sp.simplify(8-C[p]-H4.subs({m:j,u:sp.Rational(1,K)}))==0
            if j<S:
                assert sp.factor(C[((j+1,)*4,vac)]/sp.Rational(S-j,K)**4)==sp.Rational(5,2)
        print('S',S,'exact finite spin agreement')
    for S in (1,2):
        n,V,E=physical(S);K=S*(S+1)
        H=np.diag([float(H4.subs({m:j,u:sp.Rational(1,K)})) for j in range(-S,S+1)])
        for j in range(-S,S):
            H[j+S,j+S+1]=H[j+S+1,j+S]=-2.5*(1-j*(j+1)/K)**2
        w=np.linalg.eigvalsh(H)
        errs=[]
        for p in (.04,.02,.01):
            EV=np.linalg.eigvalsh(np.diag(E)+p*V)[:2*S+1]
            err=np.max(abs((EV+4*p*p)/p**4-w));errs.append(err)
            print('ED spin',S,'physical dim',n,'h',p,'max H4 eigenvalue error',err)
        assert errs[0]>3.8*errs[1]>14*errs[2]
