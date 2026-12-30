"""Covariant mixed-record wave and local polar curvature comparator."""
import numpy as np, itertools,json
from scipy.spatial import ConvexHull
from scipy.linalg import null_space,eigh
from scipy.sparse import coo_matrix,eye
from numpy.linalg import norm
def sphere(N,seed):
    X=np.random.default_rng(seed).normal(size=(N,4))
    X/=norm(X,axis=1)[:,None]
    for _ in range(60):
        d=X[:,None]-X[None];r=(d*d).sum(2)+np.eye(N)
        X+=.3/N*(d/r[...,None]**2).sum(1)*N**(-2/3)
        X/=norm(X,axis=1)[:,None]
    return X
def polar(X):
    n=len(X);H=ConvexHull(X);assert H.equations[:,-1].max()<0
    T=H.simplices;Y=np.linalg.solve(X[T],np.ones((len(T),4,1)))[...,0]
    stars={}
    for k,t in enumerate(T):
        for i,j in itertools.combinations(sorted(t),2):stars.setdefault((i,j),[]).append(k)
    M=np.zeros((n,n))
    for (i,j),ids in stars.items():
        U=Y[ids];b=np.linalg.svd(U-U.mean(0),full_matrices=False)[2][:2].T
        area=ConvexHull(U@b).volume
        M[i,j]=M[j,i]=area/np.sqrt(1-(X[i]@X[j])**2)
    V=(M*(1-X@X.T)).sum(1)/3
    assert norm((np.diag(M.sum(1))-M)@X-3*V[:,None]*X)<1e-10
    return M,V
def rot(u,v):
    K=np.outer(u,v)-np.outer(v,u)
    return np.eye(4)+K+K@K/(1+u@v)
def frames(X):
    return [null_space(x.reshape(1,4)) for x in X]
pairs=list(itertools.combinations(range(5),2))
E=[]
for a,b in pairs:
    e=np.zeros((5,5));e[a,b]=1;e[b,a]=-1;E.append(e)
E=np.array(E)
def wedge(R):
    R5=np.eye(5);R5[:4,:4]=R
    return np.einsum('aij,bij->ab',E,R5@E@R5.T)/2
def tangent(X,M,V):
    n=len(X);F=frames(X);L=np.kron(np.diag(M.sum(1)),np.eye(3))
    B=np.zeros((n,4,4));rot_err=0
    for i,j in np.argwhere(M>0):
        c=X[i]@X[j];w=X[j]-c*X[i];R=rot(X[i],X[j])
        Q=F[i].T@R@F[j]
        L[3*i:3*i+3,3*j:3*j+3]=-M[i,j]*Q
        B[i]+=M[i,j]*np.outer(w,w)/(1+c)
        rot_err=max(rot_err,norm(R@X[j]-X[i]),norm(R.T@R-np.eye(4)))
    assert rot_err<1e-12
    Z=np.concatenate([F[i].T for i in range(n)],axis=0)
    Rhs=np.concatenate([F[i].T@B[i] for i in range(n)],axis=0)
    res=norm(L@Z-Rhs)/norm(Rhs)
    trace=np.max(abs(np.trace(B,axis1=1,axis2=2)/V-3))
    mean=np.trace(Z.T@L@Z)/np.sum(V*3)
    assert max(res,trace,abs(mean-1))<1e-10
    D=1/np.sqrt(np.repeat(V,3));Ls=L*D[:,None]*D[None,:]
    spec=eigh(Ls,subset_by_index=[0,min(13,3*n-1)],eigvals_only=True)
    anis=[norm(B[i]/V[i]-(np.eye(4)-np.outer(X[i],X[i]))) for i in range(n)]
    q=np.sqrt(np.repeat(V,3))[:,None]*Z
    ritz=eigh(q.T@Ls@q,q.T@q,eigvals_only=True)
    return {'n':n,'tangent_lowest':spec.tolist(),'gradient_Ritz':ritz.tolist(),'weighted_response':mean,'polar_trace_residual':trace,'covariant_identity_residual':res,'isotropy_max':max(anis),'isotropy_rms':np.sqrt(np.mean(np.square(anis)))},Ls
def mixed(X,M,V,flat=False):
    n=len(X);s=M.sum(1);P=M/s[:,None];h=(P*(1-X@X.T)/2).sum(1);eta=.45*min(h)
    P0=np.eye(n)-eta*(np.eye(n)-P)/h[:,None]
    pi=V/V.sum();arcs=np.argwhere(P0>1e-15);m=len(arcs);idx={tuple(a):i for i,a in enumerate(arcs)}
    Vmat=coo_matrix((np.repeat(np.sqrt(P0[tuple(arcs.T)]),10),(np.arange(m*10),np.repeat(arcs[:,0],10)*10+np.tile(np.arange(10),m))),shape=(m*10,n*10)).tocsc()
    sr=[];sc=[];sv=[]
    F=[np.column_stack([x,f]) for x,f in zip(X,frames(X))]
    for f in F:f[:,-1]*=np.linalg.det(f)
    for k,(i,j) in enumerate(arcs):
        A=np.eye(10) if i==j else wedge(F[j]@F[i].T if flat else rot(X[j],X[i]))
        a,b=np.nonzero(abs(A)>1e-15);rev=idx[j,i]
        sr.extend(rev*10+a);sc.extend(k*10+b);sv.extend(A[a,b])
    S=coo_matrix((sv,(sr,sc)),shape=(m*10,m*10)).tocsc()
    U=S@(2*Vmat@Vmat.T-eye(10*m,format='csc'))
    D=(Vmat.T@S@Vmat).toarray()
    assert norm(D-D.T)<1e-11
    assert abs((U.T@U-eye(10*m,format='csc')).data).max(initial=0)<1e-11
    L0=(np.diag(M.sum(1))-M)/np.sqrt(V[:,None]*V[None,:])
    _,Lt=tangent(X,M,V)
    actual=eigh((np.eye(10*n)-D)*(3/(2*eta)),eigvals_only=True)
    expected=np.sort(np.concatenate([eigh(L0,eigvals_only=True),np.tile(eigh(Lt,eigvals_only=True),3)]))
    if flat:expected=np.sort(np.tile(eigh(L0,eigvals_only=True),10))
    assert norm(actual-expected)<1e-9
    # Exact scalar injection line, even in full mixed walk.
    V0=np.zeros((m*10,n));q=np.array([[np.sum(e[:4,4]*(-x)) for e in E] for x in X])
    for i,(a,b) in enumerate(arcs):V0[10*i:10*i+10,a]=np.sqrt(P0[a,b])*q[a]
    qerr=norm(V0.T@U@V0-(np.sqrt(pi[:,None]/pi[None,:])*P0))
    r=np.random.default_rng(95).normal(size=10*n);p0=r;p1=D@r;psi=Vmat@r;cheb=0.
    for k in range(16):
        target=p0 if k==0 else p1
        cheb=max(cheb,norm(Vmat.T@psi-target))
        if k>0:p0,p1=p1,2*D@p1-p0
        psi=U@psi
    assert cheb<1e-10 and qerr<1e-10
    return dict(n=n,arcs=m,mixed_dimension=m*10,zero_injected_modes=int(sum(abs(actual)<1e-9)),lowest_positive=actual[actual>1e-9][:12].tolist(),spectrum_decomposition_residual=norm(actual-expected),pointer_scalar_return_residual=qerr,chebyshev_residual=cheb)
X=np.vstack([np.eye(4),-np.eye(4)]);M,V=polar(X)
reg,_=tangent(X,M,V); assert reg['isotropy_max']<1e-12
# e1 base loops e1 -> e2 -> e3 -> e1 and e1 -> e2 -> e4 -> e1.
def loop(ids):
    R=np.eye(4)
    for i,j in zip(ids[:-1],ids[1:]):R=rot(X[j],X[i])@R
    return R
A=loop([0,1,2,0]);B=loop([0,1,3,0])
assert np.max(abs(A@B-B@A))==1
# A and B fix clean base line, but there are no common fixed tangent vectors.
null=null_space(np.vstack([A-np.eye(4),B-np.eye(4)]))
assert null.shape[1]==1
G=wedge(A);H=wedge(B)
assert null_space(np.vstack([G-np.eye(10),H-np.eye(10)])).shape[1]==1
r={'regular_16_cell':reg,'regular_mixed':mixed(X,M,V),
   'holonomies':[A.tolist(),B.tolist()],'regular_flat_control':mixed(X,M,V,True),
   'holonomy_commutator_rank':int(np.linalg.matrix_rank(A@B-B@A)),
   'shared_mixed_invariant_dimension':1,
   'meshes':[],'mixed_mesh':[]}
for n in [24,60,100,200]:
    Y=sphere(n,1);W,S=polar(Y);y,_=tangent(Y,W,S);r['meshes'].append(y)
    if n<=60:r['mixed_mesh'].append(mixed(Y,W,S))
# Exact tangent spectrum via integer 2L matrix on signed coordinate axes.
import sympy as sy
coords=[list(np.flatnonzero(abs(x)<.5)) for x in X]
Z=np.zeros((24,24),dtype=int)
for i in range(8):
    Z[3*i:3*i+3,3*i:3*i+3]=6*np.eye(3,dtype=int)
    for j in np.flatnonzero(M[i]>0):
        Z[3*i:3*i+3,3*j:3*j+3]=-rot(X[i],X[j])[np.ix_(coords[i],coords[j])].astype(int)
z=sy.symbols('z')
poly=sy.factor(sy.Matrix(Z).charpoly(z).as_expr())
r['regular_tangent_integer_characteristic_polynomial']=str(poly)
# Exact order of generated tangent holonomy, from integer signed permutations.
Id=np.eye(4,dtype=int); todo=[Id];seen={Id.tobytes()}
for Q in todo:
    for g in [A.astype(int),B.astype(int)]:
        W=Q@g
        if W.tobytes() not in seen:seen.add(W.tobytes());todo.append(W)
assert len(seen)==24
r['holonomy_group_order']=len(seen)
# Active comparison on a hidden bivector from mixed sign-reversed clean collisions.
J0=-.25*E[pairs.index((0,1))]
a=G@np.array([np.sum(e*J0)/2 for e in E]);b=H@np.array([np.sum(e*J0)/2 for e in E])
ab=G@b;ba=H@a
passive=[pairs.index((i,4)) for i in range(4)]
assert np.max(abs(ab[passive]-ba[passive]))==0
b14=pairs.index((0,3))
pab=.5-ab[b14]/8;pba=.5-ba[b14]/8
assert abs(pab-pba)==1/32
r['hidden_record_order_witness']={'passive_values':[.5]*4,'active_ab':pab,'active_ba':pba,'contrast':abs(pab-pba)}
print(json.dumps(r,indent=2))

