"""Actual curved four-simplex star: local mass-lumped positive wave comparator."""
import sys,json,math
from collections import deque
import numpy as np
from scipy.sparse import csr_matrix,diags,eye
from scipy.special import jv,roots_legendre
from scipy.optimize import minimize_scalar

def mindist(A,L,R):
    ind=A.indices;ptr=A.indptr
    right=set(np.flatnonzero(R))
    d={i:0 for i in np.flatnonzero(L)};q=deque(d)
    while q:
        i=q.popleft()
        if i in right:return d[i]
        for j in ind[ptr[i]:ptr[i+1]]:
            if j not in d:d[j]=d[i]+1;q.append(j)
    return math.inf

def tail(t,r,d):
    if math.isinf(d):return -math.inf
    if d==0:return math.log(t)
    def f(a):return math.log(2*t)+t*r*math.sinh(a)-2*d*a-math.log(-math.expm1(-2*a))
    return min(math.log(t),minimize_scalar(f,bounds=(.002,6),method='bounded').fun)

def evaluate(A,L,R,ts,d):
    hi=np.asarray(abs(A).sum(axis=1)).max()
    w=math.sqrt(hi)
    kmax=math.ceil(w*max(ts)*.7+35)
    T0=L;T1=L-2*(A@L)/hi
    coeff=[R@T0,R@T1]
    for _ in range(2,kmax+1):
        T2=2*(T1-2*(A@T1)/hi)-T0
        coeff.append(R@T2);T0,T1=T1,T2
    x,p=roots_legendre(max(96,kmax+10))
    y=[]
    for t in ts:
        c=jv(2*np.arange(len(coeff))[:,None],(.5*t*w*(x+1))[None,:])@(.5*t*p); c[1:]*=2
        y.append(c@coeff)
    y=np.array(y)
    logs=np.array([tail(t,w,d) for t in ts])
    assert np.all(np.abs(y)<=np.exp(logs)+1e-11)
    return y,hi,logs


def bump(x,a,b):
    z=(x-a)/(b-a)
    q=np.zeros_like(x)
    good=(z>0)&(z<1)
    q[good]=np.exp(4-1/(z[good]*(1-z[good])))
    return q

def run(row):
    m=row["m"];N=len(row["masses"])
    ptr=np.cumsum([0]+[len(i) for i in row["rows"]])
    jj,aa=zip(*(e for r in row["rows"] for e in r))
    K=csr_matrix((aa,jj,ptr),(N,N))
    M=np.array(row["masses"]);X=np.array(row["coords"])
    P=diags(M**-.5)
    H=(P@K@P).tocsr()
    assert np.max(abs((H-H.T).data),initial=0)<1e-8
    H=(H+H.T)*.5
    A=H+eye(N); F=H/m**2+eye(N)
    D=np.array(row["ports"])
    assert sum(row["defCounts"])==14*m*m
    L,R=(D[:2]+D[2:])*M**-.5
    S=np.sqrt(M)*bump(X,.06,.30)
    raw=[.005,.01,.02,.04,.07,.1,.15,.2,.3,.5]
    p,z=roots_legendre(24)
    bins=[(.01,.03),(.07,.12),(.14,.22),(.22,.42)]
    tsp=[a+(b-a)*(p+1)/2 for a,b in bins]
    W=z*bump((p+1)/2,0,1);W/=W.sum()
    ts=np.r_[raw,*tsp]
    expected=np.array(row["restDensity"])
    residual=(D[2:]).sum(axis=1)-expected
    print(f"m={m} n={N} bg={expected.tolist()} area_sum_bc_loss={residual.tolist()}")
    for i,(c,d) in enumerate(zip(D[:2],D[2:])):
        a,b=[(.06,.30),(.62,.88)][i]
        u=(X>max(0.,a-1/m-1e-8)) & (X<min(1.01,b+1/m+1e-8))
        print(" weak_plateau",i,[float(f@(u*X**j)) for f in (c,d) for j in range(2)])
        if a>1/m: assert abs(c@u)<1e-8
    for tag,Left,Right in [("smoothToCurv",S,R),("curvToCurv",L,R),("smoothToDef",S,D[1]*M**-.5),("smoothToArea",S,D[3]*M**-.5)]:
        ln,rn=np.linalg.norm(Left),np.linalg.norm(Right)
        if not min(ln,rn):
            print(tag,"zero port",flush=True)
            continue
        l,r=Left/ln,Right/rn
        dist=mindist(H,l,r)
        fixed,*_=evaluate(A,l,r,ts,dist)
        freeze,*_=evaluate(F,l,r,ts,dist)
        if m==4:
            ev,Q=np.linalg.eigh(A.toarray())
            exact=((Left@Q)*(Right@Q))@(np.sin(np.sqrt(ev)[:,None]*ts)/np.sqrt(ev)[:,None])
            np.testing.assert_allclose(ln*rn*fixed,exact,atol=1e-11)
        print(tag,"norms",ln,rn,"graphd",dist,"lb",max(0,min(X[r!=0])-max(X[l!=0]))/row["maxgrad"])
        print(" fixed",['%.9g'%y for y in ln*rn*fixed[:len(raw)]])
        print(" unit ",['%.9g'%y for y in ln*rn*freeze[:len(raw)]])
        print(" timeavg",['%.9g'%y for y in ln*rn*(fixed[len(raw):].reshape(-1,len(p))@W)],
              ['%.9g'%y for y in ln*rn*(freeze[len(raw):].reshape(-1,len(p))@W)],flush=True)
if __name__=="__main__":
    for line in open(sys.argv[1]):run(json.loads(line))
