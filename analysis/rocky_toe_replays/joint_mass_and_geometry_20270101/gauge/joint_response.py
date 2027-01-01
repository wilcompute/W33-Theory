"""Joint matter/ring Matsubara Ward identities and finite-frequency twist bounds."""
from pathlib import Path
import itertools as it,json
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,LinearOperator,cg
from light_link import setup

def deriv(M,D,k):
    X=M.tocoo()
    data=X.data* (-(D[X.row]-D[X.col]) if k==1 else -(D[X.row]-D[X.col])**2)
    return coo_matrix((data,(X.row,X.col)),shape=X.shape).tocsr()

def run(shape,lam,mass):
    T,P,configs,occs,start,faces,_,meta=setup(shape)
    P=lam*P;ref=int(occs[start]);H=T+P+mass*diags([(int(n)&~ref).bit_count()for n in occs],dtype=float)
    n=H.shape[0]
    if n<500:
        ev,V=np.linalg.eigh(H.toarray());e=ev[0];g=V[:,0]
    else:
        ev,V=eigsh(H,k=1,which='SA',tol=1e-11,v0=np.sin(np.arange(n)*.421+.14));e=ev[0];g=V[:,0]
    xyz=list(it.product(*(range(w)for w in shape)));ix={p:i for i,p in enumerate(xyz)}
    a=[]
    for p in xyz:
        for k in range(3):
            q=tuple(x+int(j==k)for j,x in enumerate(p))
            if q in ix:a.append(p[0]/(shape[0]-1) if k==1 else 0)
    a=np.array(a,float);a/=np.linalg.norm(a)
    curls=[sum(a[k]*s for k,s in zip(f,(1,1,-1,-1)))for f in faces]
    D=np.array([sum(x*(s>>j&1)for j,x in enumerate(a))for s in configs]);D-=float((g*g)@D)
    d=D*g;L=lambda v:H@v-e*v
    js=np.stack([deriv(M,D,1)@g for M in (T,P)])
    assert np.linalg.norm(js.sum(axis=0)-L(d))<1e-8
    di=np.array([float(g@(deriv(M,D,2)@g))for M in (T,P)])
    assert max(abs(di-2*(js@d)))<1e-8
    # exact static source Hessian via reduced inverse
    Lop=LinearOperator((n,n),matvec=lambda x:L(x)+g*(g@x),dtype=float)
    static=[]
    for j in js:
        x,info=cg(Lop,j,rtol=1e-11,atol=1e-13,maxiter=20000);assert info==0
        static.append(2*js@x)
    K0=np.diag(di)-np.array(static).T
    assert np.linalg.norm(K0@np.ones(2))<1e-7
    B=abs(lam)*sum(x*x for x in curls);assert K0[1,1]<=B+1e-8
    var=float(d@d);rows=[]
    for nu in (.03,.1,.3,1.):
        op=LinearOperator((n,n),matvec=lambda v:L(L(v))+nu*nu*v,dtype=float)
        W=[]
        for j in js:
            x,info=cg(op,j,rtol=1e-11,atol=1e-13,maxiter=20000);assert info==0
            W.append(2*js@L(x))
        K=np.diag(di)-np.array(W).T
        x,info=cg(op,d,rtol=1e-11,atol=1e-13,maxiter=20000);assert info==0
        wards=2*nu*nu*(js@x)
        err=float(max(abs(K@np.ones(2)-wards)))
        assert err<1e-7
        kc=float(K.sum());assert kc<=nu*var+1e-8 and kc>=-1e-8
        cauchy=abs(float(K[1,:].sum()))**2
        bound2=max(0,kc)*max(0,float(K[1,1]-K0[1,1]))
        assert cauchy<=bound2+1e-8
        stable=K0[1,1]>=-1e-9
        upper=(np.sqrt(B)+np.sqrt(nu*var))**2
        if stable:assert K[0,0]<=upper+1e-8
        rows.append(dict(nu_over_t=nu,K_over_t=K.tolist(),Ward_error=err,common_kernel_over_t=kc,common_upper_over_t=nu*var,cauchy_squared_left=cauchy,cauchy_squared_upper=bound2,positive_static_stable_upper_over_t=upper if stable else None))
    return dict(shape=shape,states=n,ring_over_t=lam,delta_over_t=mass,static_K_over_t=K0.tolist(),curl_bound_over_t=B,electric_variance=var,rows=rows)

if __name__=='__main__':
    out=dict(scope='Projected exact CAR light + supplied pure ring + supplied staggered gap; two jointly rephasable probes, not internal photon stiffness.',controls=[run(shape,lam,m)for shape,lam,m in [((2,2,2),.001,0),((2,2,2),.01,1),((2,2,2),.1,4),((3,2,2),.01,0),((3,2,2),.01,2)]])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS joint response',[(r['states'],r['delta_over_t'],r['static_K_over_t'][1][1],max(s['Ward_error']for s in r['rows']))for r in out['controls']])
