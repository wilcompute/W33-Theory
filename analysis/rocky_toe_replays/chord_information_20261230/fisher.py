"""Local and reciprocal tight frames from native spherical chord-record Fisher information."""
import json,itertools
import numpy as np
from scipy.spatial import ConvexHull
from scipy.linalg import null_space
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,hstack,eye,vstack
rng=np.random.default_rng(13154)
def unit(x):return x/np.linalg.norm(x,axis=-1,keepdims=True)
def cell600():
    phi=(1+np.sqrt(5))/2
    X=[]
    for i in range(4):
        for s in [-1,1]:
            a=np.zeros(4);a[i]=s;X.append(a)
    X += [np.array(x)/2 for x in itertools.product([-1.,1.],repeat=4)]
    for perm in itertools.permutations(range(4)):
        if sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))%2:continue
        for x in itertools.product([-1.,1.],repeat=3):
            a=np.array([0.,x[0],x[1]*phi,x[2]*(phi-1)])/2
            X.append(a[list(perm)])
    X=np.unique(np.round(X,14),axis=0);assert len(X)==120
    return unit(X)
def vec(M):return np.r_[np.diag(M),M[0,1],M[0,2],M[1,2]]
target=vec(np.eye(3))
def solve(A,b):
    # Minimize uniform entrywise residual, nonnegative weights. Signed solutions separately.
    A=coo_matrix(A).tocsc();n=A.shape[0]
    M=vstack([hstack([A,-np.ones((n,1))]),hstack([-A,-np.ones((n,1))])]).tocsc()
    c=np.r_[np.zeros(A.shape[1]),1.]
    opt=linprog(c,A_ub=M,b_ub=np.r_[b,-b],bounds=(0,None),method='highs')
    assert opt.success
    y=-opt.ineqlin.marginals[:n]+opt.ineqlin.marginals[n:]
    y0=(b!=0).astype(float)
    # Trace direction has positive coefficient for every edge. Repair numerical
    # dual feasibility with a deliberately conservative positive margin.
    baseline=np.asarray(A.T@y0).ravel();assert min(baseline)>.9
    eps=max(0.,-float(np.min(A.T@y))/min(baseline))+1e-10
    y+=eps*y0;y/=max(1.,np.sum(abs(y)))
    assert np.min(A.T@y)>0 and np.sum(abs(y))<1+1e-12
    lower=float(-b@y)
    assert lower<=opt.fun+1e-8 and opt.fun-lower<1e-5
    return opt.fun, float(np.max(abs(A@opt.x[:-1]-b))),lower,float(np.min(A.T@y))
def run(X,name):
    T=ConvexHull(X).simplices;edges=sorted(set(tuple(sorted((i,j))) for f in T for i,j in itertools.combinations(f,2)))
    N=len(X);rows=[];cols=[];values=[];local=[[] for _ in X];Fs=[];B=[null_space(x.reshape(1,4)) for x in X]
    for e,(i,j) in enumerate(edges):
        for a,b in [(i,j),(j,i)]:
            d=X[a]@X[b];v=B[a].T@(X[b]-d*X[a])/np.sqrt(1-d*d)
            assert abs(v@v-1)<1e-10
            M=np.outer(v,v);c=vec(M);local[a].append(c)
            for k,z in enumerate(c):rows.append(6*a+k);cols.append(e);values.append(z)
    A=coo_matrix((values,(rows,cols)),shape=(6*N,len(edges))).tocsc()
    b=np.tile(target,N)
    err,res,lower,dual_margin=solve(A,b)
    # Independent local positivity tests. Isotropy under uniform weights =3/degree.
    loc=[];aniso=[]
    for L in local:
        C=np.array(L).T
        w,r,_,_=solve(C,target);loc.append(w)
        a=3*C.mean(1);M=np.diag(a[:3]);M[0,1]=M[1,0]=a[3];M[0,2]=M[2,0]=a[4];M[1,2]=M[2,1]=a[5]
        e=np.linalg.eigvalsh(M);aniso.append(float(e[-1]/e[0]))
    return dict(name=name,sites=N,edges=len(edges),constraints=6*N,global_positive_reciprocal_inf_error=err,global_actual_error=res,dual_lower_bound=lower,dual_margin=dual_margin,local_feasible_count=sum(x<1e-8 for x in loc),worst_local_inf_error=max(loc),mean_uniform_anisotropy=float(np.mean(aniso)),max_uniform_anisotropy=max(aniso))
def derivative():
    residual=0
    for _ in range(512):
        n=unit(rng.normal(size=4));m=unit(rng.normal(size=4));a=rng.normal(size=4);a-=n*(n@a);a=unit(a)
        d=n@m;v=(m-d*n)/np.sqrt(1-d*d);eps=1e-5
        pp=(1+unit(n+eps*a)@m)/2;pm=(1+unit(n-eps*a)@m)/2
        p=(1+d)/2
        F=((pp-pm)/(2*eps))**2/(p*(1-p))
        residual=max(residual,abs(F-(v@a)**2))
    return residual
if __name__=='__main__':
    X=cell600();rows=[run(X,'regular_600cell')]
    assert rows[0]['global_positive_reciprocal_inf_error']<1e-8
    for n in [18,24,40,80,120]:
        rows.append(run(unit(rng.normal(size=(n,4))),f'random_{n}'))
    for epsilon in [.001,.01,.05]:
        rows.append(run(unit(X+epsilon*rng.normal(size=X.shape)),f'perturbed_600cell_{epsilon}'))
    print(json.dumps(dict(derivative_residual=derivative(),rows=rows),indent=2))
