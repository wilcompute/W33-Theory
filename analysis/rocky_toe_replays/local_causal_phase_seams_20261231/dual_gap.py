"""Graph-selected dual color, exact gap and weak link breakdown."""
import itertools as it, math,json,numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
def lap(n,E):
    L=np.zeros((n,n))
    for i,j,g in E:
        L[i,i]+=g; L[j,j]+=g; L[i,j]-=g; L[j,i]-=g
    return L
def path(n,g=1.,J=1.):
    return [(i,i+1,g if i==0 else J) for i in range(n-1)]
def perms(n,E):
    V=list(it.permutations(range(n)));ix={v:i for i,v in enumerate(V)}
    rows=[];cols=[];vals=[]
    for a,v in enumerate(V):
        rows.append(a);cols.append(a);vals.append(sum(e[2] for e in E))
        for i,j,g in E:
            q=list(v);q[i],q[j]=q[j],q[i]
            rows.append(a);cols.append(ix[tuple(q)]);vals.append(g) # antiferro sign
    A=coo_matrix((vals,(rows,cols)),shape=(len(V),len(V))).tocsr()
    return np.sort(eigsh(A,k=2,which='SA',tol=1e-10,v0=np.random.default_rng(3).normal(size=len(V)))[0]) if n>=3 else np.linalg.eigvalsh(A.toarray())
def physical(d,n,E):
    N=d**n;v=np.arange(N).reshape((d,)*n)
    row=np.arange(N);rows=[row];cols=[row];vals=[np.full(N,sum(e[2] for e in E))]
    for i,j,g in E:rows.append(row);cols.append(v.swapaxes(i,j).ravel());vals.append(np.full(N,g))
    A=coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(N,N)).toarray()
    return np.linalg.eigvalsh(A)
def main():
    rng=np.random.default_rng(105); checks=[];specerr=0.
    for n in range(2,8):
        for E in [path(n),path(n,g=.13),path(n)+[(0,n-1,.7)] if n>2 else path(n)]:
            expected=np.linalg.eigvalsh(lap(n,E))[1]; es=perms(n,E);r=max(abs(es[0]),abs(es[1]-expected));specerr=max(specerr,r);checks.append({'n':n,'edges':E,'gap':expected,'permutation_replay':float(es[1])})
    sectors=[]
    for d in range(3,6):
        for n in [d-1,d]:
            es=physical(d,n,path(n,.35));rank=int(np.sum(abs(es)<1e-9));gap=float(es[rank])
            true=math.comb(d,n);expected=np.linalg.eigvalsh(lap(n,path(n,.35)))[1]
            assert rank==true and abs(gap-expected)<1e-10
            sectors.append({'d':d,'sites':n,'dimension':d**n,'ground_rank':rank,'gap':gap})
    curves=[];err=0.
    for d in [3,4,5,7,12,20,40]:
        n=d-1;coef=(n-1)*(2*n-1)/(6*n)
        for g in [1e-5,.001,.01,.1,1.]:
            L=lap(d,path(d,g));ev,Q=np.linalg.eigh(L);lam=ev[1]
            w=np.array([np.sqrt(n/d)]+[-1/np.sqrt(n*d)]*n)
            overlap=float(abs(Q[:,1]@w)**2);estimate=d/n*g*(1-g*coef)
            if g==1e-5:err=max(err,abs(lam-estimate)/g)
            curves.append({'d':d,'g':g,'gap':float(lam),'first_order':d/n*g,'second_order':estimate,'dual_adjoint_overlap':overlap})
    thermal=[]
    for d in [3,4,7,12,20,40,80]:
        n=d-1;gap=2*(1-np.cos(np.pi/n))
        deg_ratio=(d+1)*(d-2)/2
        beta=float(np.log(99*deg_ratio)/gap)
        thermal.append({'d':d,'path_gap':float(gap),'minimum_beta_for_99pct':beta})
    assert specerr<1e-9 and err<2e-7,(specerr,err)
    print(json.dumps({'status':'pass','regular_checks':checks,'max_gap_error':specerr,'full_tensor_checks':sectors,'weak_link_expansion':curves,'weak_link_relative_residual':err,'necessary_thermal_betas':thermal},indent=2))
if __name__=='__main__':main()
