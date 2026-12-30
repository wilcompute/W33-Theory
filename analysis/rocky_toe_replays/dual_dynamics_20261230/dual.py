"""Exact permutohedral circumcentric Hodge weights; native shared wave cone."""
import itertools as it
from math import factorial,comb,sqrt
from fractions import Fraction
import numpy as np,json
from scipy.linalg import null_space,orth
from scipy.spatial import ConvexHull

def types(d,k):
    out=[]
    for code in it.product(range(k+1),repeat=d):
        if set(range(1,k+1))<=set(code):
            p=[(0,)*d]
            for j in range(1,k+1): p.append(tuple(a+int(c==j) for a,c in zip(p[-1],code)))
            out.append(tuple(p))
    return sorted(out)
def blocks(p):
    d=len(p[0]);return tuple(sum(a-b for a,b in zip(p[i],p[i-1])) for i in range(1,len(p)))+(d+1-sum(p[-1]),)
def coeff(p):
    return int(np.prod([b**max(0,b-2) for b in blocks(p)],dtype='int64'))
def matrices(d,k,T):
    B=np.zeros((len(T[k-1]),len(T[k])),dtype=np.int64)
    F=np.zeros((d,*B.shape),dtype=np.int64)
    idx={x:i for i,x in enumerate(T[k-1])}
    for j,p in enumerate(T[k]):
        for l in range(k+1):
            f=p[:l]+p[l+1:];v=f[0];fs=tuple(tuple(a-b for a,b in zip(x,v)) for x in f)
            i=idx[fs];B[i,j]+=(-1)**l;F[:,i,j]+=(-1)**l*np.array(v)
    return B,F
def determinants(d,k,T):
    inds=list(it.combinations(range(d),k))
    A=np.zeros((len(T[k]),len(inds)),dtype='int64')
    for row,p in enumerate(T[k]):
        steps=np.diff(np.array(p),axis=0)
        for col,I in enumerate(inds):
            A[row,col]=round(np.linalg.det(steps[:,I])) if k else 1
    H=np.eye(d,dtype=int)+np.ones((d,d),dtype=int)
    minors=np.array([[round(np.linalg.det(H[np.ix_(I,J)])) if k else 1 for J in inds] for I in inds],dtype='int64')
    return A,minors

rows=[]
for d in range(1,7):
    n=d+1;T=[types(d,k) for k in range(d+1)]
    M=[];G=[];N=[];gram_checks=0;harm_checks=0;norm_error=0.;spec=[]
    for k in range(d+1):
        a=np.array([factorial(k)*coeff(p) for p in T[k]],dtype=np.int64)
        A,minor=determinants(d,k,T);G.append(A);N.append(a)
        W=a*sqrt(n)/n**(d-k);M.append(W)
        # Exact integer Gram of determinant-coordinate cochains:
        # G^T W G = (k!)^2 / sqrt(n) times the metric minor matrix.
        lhs=n*(A.T@(a[:,None]*A));rhs=factorial(k)**2*n**(d-k)*minor
        assert np.array_equal(lhs,rhs)
        gram_checks+=lhs.size
        # All barycentric circumcenter coefficients (cyclic neighbors) >0.
        for p in T[k]:
            b=blocks(p)
            if k:
                al=np.array([b[i-1]+b[i] for i in range(k+1)])
                assert al.sum()==2*n and min(al)>0
                c=(al@np.array(p))/(2*n)
                g=np.eye(d)-np.ones((d,d))/n
                ds=np.einsum('ij,jk,ik->i',np.array(p)-c,g,np.array(p)-c)
                norm_error=max(norm_error,float(np.ptp(ds)))
    for k in range(1,d+1):
        B,F=matrices(d,k,T)
        assert np.all(B.T@G[k-1]==0)
        assert np.all(B@(N[k][:,None]*G[k])==0)
        harm_checks+=len(T[k])*len(G[k-1][0])+len(T[k-1])*len(G[k][0])
        if d<=5:
            a=B*np.sqrt(M[k])[None,:]/np.sqrt(M[k-1])[:,None]
            L=null_space(a.T);R=null_space(a)
            v=np.arange(1,d+1)
            f=np.tensordot(v,F,axes=1)*np.sqrt(M[k])[None,:]/np.sqrt(M[k-1])[:,None]
            s=np.linalg.svd(L.T@f@R,compute_uv=False)**2
            s=s[s>1e-10]; expected=v@v+sum(v)**2
            assert len(s)==comb(d-1,k-1)
            err=float(np.max(np.abs(s/expected-1)))
            assert err<1e-9
            spec.append({'degree':k,'multiplicity':len(s),'relative_error':err})
    rows.append({'d':d,'types':list(map(len,T)),'gram_checks':gram_checks,'harmonic_checks':harm_checks,
                 'circumcenter_equidistance_max':norm_error,'symbolic_weight_classes':[sorted(set(map(int,a))) for a in N],'slope_checks':spec})
# Independent Voronoi dual volume from actual permutohedra.
vol=[]
for b in range(2,7):
    n=b
    v=np.array(list(it.permutations(np.arange(b,dtype=float))))
    v-=v.mean(axis=1)[:,None]
    u=null_space(np.ones((1,b)))
    x=v@u
    actual=ConvexHull(x).volume if b>2 else np.ptp(x[:,0])
    expected=sqrt(b)*b**(b-2)
    assert abs(actual/expected-1)<1e-9
    vol.append([b,actual,expected])
print(json.dumps({'dimensions':rows,'dual_permutohedra':vol},indent=2))
