"""All form degrees of native binary Freudenthal complexes, exact Gram and harmonic certificates through d=5."""
import itertools as it,json,numpy as np
from scipy.linalg import null_space
import sympy as sp
def types(d,k):
    out=[]
    for code in it.product(range(k+1),repeat=d):
        if set(range(1,k+1))<=set(code):
            p=[(0,)*d]
            for j in range(1,k+1): p.append(tuple(a+int(c==j) for a,c in zip(p[-1],code)))
            out.append(tuple(p))
    return sorted(out)
def BF(T,k):
    d=len(T[0][0][0])
    B=np.zeros((len(T[k-1]),len(T[k])),dtype=int)
    F=np.zeros((d,*B.shape),dtype=int)
    idx={x:i for i,x in enumerate(T[k-1])}
    for j,p in enumerate(T[k]):
        for l in range(k+1):
            f=p[:l]+p[l+1:]; v=f[0]; fs=tuple(tuple(a-b for a,b in zip(x,v)) for x in f)
            i=idx[fs]; B[i,j]+=(-1)**l; F[:,i,j]+=(-1)**l*np.array(v)
    return B,F
from math import comb, factorial
from fractions import Fraction
rows=[]
for d in range(1,6):
    T=[types(d,k) for k in range(d+1)]
    S=2**(d-2)*(np.eye(d)+np.ones((d,d))) if d>=2 else np.eye(1)
    # d=2 formula should 2^0*(I+J), yes.
    R=[]
    G=[]
    for k in range(d+1):
        inds=list(it.combinations(range(d),k))
        A=np.zeros((len(T[k]),len(inds)),dtype=np.int64)
        for row,p in enumerate(T[k]):
            steps=np.diff(np.array(p),axis=0)
            for col,I in enumerate(inds):
                A[row,col]=round(np.linalg.det(steps[:,I])) if k else 1
        G.append(A)
        base=np.eye(d,dtype=int)+np.ones((d,d),dtype=int)
        compound=np.array([[round(np.linalg.det(base[np.ix_(I,J)])) if k else 1 for J in inds] for I in inds])
        coef=Fraction(factorial(k))*Fraction(k+1)**(d-k-1)
        assert np.all(A.T@A*coef.denominator==compound*coef.numerator)
    for k in range(1,d+1):
        B,F=BF(T,k)
        assert not np.any(B@G[k])
        assert not np.any(B.T@G[k-1])
        L=null_space(B.T); Rr=null_space(B)
        vals=[]
        for v in [np.eye(d)[0],np.ones(d),np.arange(1,d+1)]:
            A=L.T@np.tensordot(v,F,axes=1)@Rr
            s=np.linalg.svd(A,compute_uv=False)**2
            s=s[s>1e-10]
            assert len(s)==comb(d-1,k-1)
            vals.extend(s/(v@S@v))
        rate=float(np.mean(vals))
        pred=Fraction(k+1)**(d-k-1)/Fraction(k)**(d-k+1)/Fraction(2)**(d-2)
        err=max(abs(np.array(vals)-rate))
        assert abs(rate-float(pred))<1e-10 and err<1e-10
        R.append({'degree':k,'ratio':str(pred),'ratio_inverse':str(1/pred),'multiplicity':comb(d-1,k-1),'nullities':[L.shape[1],Rr.shape[1]],'direction_error':float(err)})
    rows.append({'d':d,'types':list(map(len,T)),'results':R})
# Positive anisotropic face weight leaves the graph scalar propagator unchanged.
# Change one face family, compensate in the volume boundary to retain d^2=0.
T=[types(3,k) for k in range(4)]
B,F=BF(T,2); W=np.eye(12); W[0,0]=2
B3,F3=BF(T,3); A= B@W; A3=np.linalg.inv(W)@B3
assert np.allclose(A@A3,0)
L=null_space(A.T); R=null_space(A)
v=np.array([1,2,3]); t=np.tensordot(v,F,axes=1)@W
s=np.linalg.svd(L.T@t@R,compute_uv=False)**2
s=s[s>1e-10]
assert len(s)==2 and abs(s[0]-s[1])>1e-3
# Output one JSON object rather than multiple documents.
print(json.dumps({'dimensions':rows,'anisotropic_counterexample':{'face_weight':2,'direction':v.tolist(),'squared_slopes':s.tolist(),'ratio':float(max(s)/min(s))}},indent=2))
