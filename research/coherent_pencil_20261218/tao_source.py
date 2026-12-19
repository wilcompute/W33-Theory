"""Passive event-ready qutrit pair via four tapped photons, active routing and vacuum filters."""
import itertools,math,json
import numpy as np
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
T=np.array([[0,0,0,0,0,0],[0,0,1,1,2,2],[0,1,0,2,2,1],[0,1,2,0,1,2],[0,2,2,1,0,1],[0,2,1,2,1,0]])
omega=np.exp(2j*np.pi/3)
U=omega**T/np.sqrt(6)
assert np.allclose(U@U.conj().T,np.eye(6))
Z=np.kron([[0,1],[1,0]],np.eye(3))
V=(np.eye(6)+Z+1j*(np.eye(6)-Z))/2
assert np.allclose(V@V.T,Z)
def cof(r):
    # unnormalized minors in Z[omega], omitting 1/36
    A=np.zeros((6,6),int);B=A.copy()
    for i,j in itertools.combinations(range(6),2):
        n=Counter(sum(T[x,y] for x,y in zip(r,c))%3 for c in itertools.permutations(set(range(6))-{i,j}))
        A[i,j]=A[j,i]=n[0]-n[2];B[i,j]=B[j,i]=n[1]-n[2]
    return A,B
def filter_for(M):
    # Realification of M conjugate(u) = s u
    D=np.block([[M.real,M.imag],[M.imag,-M.real]])
    w,Q=np.linalg.eigh(D);s=w[6:]
    if s[0]<1e-9:return None
    L=Q[:6,6:]+1j*Q[6:,6:]
    assert np.allclose(L.conj().T@L,np.eye(6)) and np.allclose((L*s)@L.T,M)
    K=(V*np.sqrt(s[0]/s))@L.conj().T
    assert np.allclose(K@M@K.T,s[0]*Z)
    return K
def patterns():
    global weighted
    hist=Counter();weighted=np.zeros(3);total=F();success=F()
    for r in itertools.combinations_with_replacement(range(6),4):
        A,B=cof(r);M=A+omega*B
        # Exact Gram matrix C+omega D. Record exact polynomial checks.
        C=A@A.T+B@B.T-A@B.T
        D=B@A.T-A@B.T
        den=36**2*math.prod(math.factorial(x) for x in Counter(r).values())
        val=np.linalg.eigvalsh(M@M.conj().T)
        key=tuple(map(round,val))
        # Six integer power sums uniquely determine the six eigenvalues.
        X,Y=np.eye(6,dtype=object),np.zeros((6,6),dtype=object)
        for h in range(1,7):
            X,Y=X@C-Y@D,X@D+Y@C-Y@D
            assert np.trace(Y)==0 and np.trace(X)==sum(int(j)**h for j in key)
        hist[key]+=1
        total+=F(int(np.trace(C)),2*den)
        K=filter_for(M)
        if K is None:continue
        low=round(val[0])
        assert abs(low-val[0])<1e-7
        success+=F(3*low,den)
        weighted+=np.array([np.linalg.norm(M)**2,np.linalg.norm(K@M)**2,np.linalg.norm(K@M@K.T)**2])/(2*den*15)
    assert total==15 and success/15==F(3,10)
    return {str(k):v for k,v in hist.items()}
def rates(tap,eta,limit,filter_eta=1,storage=1):
    # n remaining, d recorded. Unobserved losses commute through uniform taps.
    live={(6,0):1.};stop=np.zeros(3)
    for _ in range(limit):
        nxt=Counter()
        for (n,d),p in live.items():
            for j in range(min(n,4-d)+1):
                for m in range(n-j+1):
                    a=tap*eta;b=(1-tap)*storage
                    w=p*math.comb(n,j)*math.comb(n-j,m)*a**j*b**m*max(0.,1-a-b)**(n-j-m)
                    if d+j==4:stop[m]+=w
                    elif m>=4-d-j:nxt[m,d+j]+=w
        live=nxt
    e=filter_eta
    accept=stop@np.array([weighted[0],(1-e)*weighted[0]+e*weighted[1],
        (1-e)**2*weighted[0]+2*e*(1-e)*weighted[1]+e*e*weighted[2]])
    good=stop[2]*weighted[2]
    return dict(tap=tap,eta=eta,rounds=limit,filter_eta=e,storage=storage,
        herald=accept,usable=good,conditional_fidelity=good/accept)
if __name__=='__main__':
    h=patterns()
    cases=[rates(2/3,1,1),rates(.05,1,100),rates(.005,1,1500),rates(.05,.95,100,.95),rates(.05,.95,100,.95,.998)]
    print(json.dumps(dict(hist=h,conditional=weighted.tolist(),cases=cases),indent=2))
