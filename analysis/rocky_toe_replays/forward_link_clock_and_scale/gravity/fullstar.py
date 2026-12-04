"""Actual curved four-simplex star: local mass-lumped positive wave comparator."""
import sys,json,math
from collections import deque
import numpy as np
from scipy.sparse import csr_matrix,diags,eye
from scipy.sparse.linalg import spsolve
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

def run(row):
    m=row["m"];N=len(row["masses"])
    ptr=np.cumsum([0]+[len(i) for i in row["rows"]])
    jj,aa=zip(*(e for r in row["rows"] for e in r))
    K=csr_matrix((aa,jj,ptr),(N,N))
    M=np.array(row["masses"]);X=np.array(row["coords"])
    P=diags(M**-.5)
    H=(P@K@P).tocsr()
    assert np.max(abs((H-H.T).data),initial=0)<1e-9
    H=(H+H.T)*.5
    L,R=np.array(row["ports"])*M**-.5
    # remove only roundoff-level cancellations inside Schlaefli-zero elements.
    L[abs(L)<1e-13*max(abs(L))]=0
    R[abs(R)<1e-13*max(abs(R))]=0
    support=(min(X[L!=0]),max(X[L!=0]),min(X[R!=0]),max(X[R!=0]))
    ln,rn=np.linalg.norm(L),np.linalg.norm(R);L/=ln;R/=rn
    d=mindist(H,L,R)
    nnn=np.array([.005,.01,.02,.03,.04,.1,.2,.3,.5,.7,1.,1.35,1.7,2.,2.4])
    fixed,hi,bound=evaluate(H+eye(N),L,R,nnn,d)
    frozen,hiz,bz=evaluate(H/m**2+eye(N),L,R,nnn,d)
    eu=R@spsolve((2*eye(N)+H).tocsc(),L)
    if m<=4:
        J=H.toarray()+np.eye(N)
        eig,Q=np.linalg.eigh(J)
        assert np.min(eig)>1
        ev=((L@Q)*(R@Q))@(np.sin(np.sqrt(eig)[:,None]*nnn)/np.sqrt(eig)[:,None])
        np.testing.assert_allclose(fixed,ev,rtol=1e-10,atol=1e-12)
    print(f"m={m} simplices={row['count']} free_vertices={N} nnz={H.nnz} support={support} graph_d={d}")
    print(f" geodesic_lb={max(0,support[2]-support[1])/row['maxgrad']:.8g} asymptotic_lb={.32/row['maxgrad']:.8g} "
          f"port_norms=({ln:.8g},{rn:.8g}) rho_fixed={hi:.8g} rho_unit={hiz:.8g} fixed_laplace={eu:+.8e}")
    for t,y,z,a,b in zip(nnn,fixed,frozen,bound,bz):
        print(f" t={t:5.3f} fixed={y:+.8e} unit={z:+.8e} logtail_fixed={a:.5f} logtail_unit={b:.5f}",flush=True)
if __name__=="__main__":
    for line in open(sys.argv[1]):run(json.loads(line))
