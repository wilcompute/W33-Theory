"""Static force, ground-state information and induced inertia: actual flat torus."""
import json,itertools as it,math
import numpy as np, sympy as sp
from scipy.linalg import eigh
from collections import Counter,defaultdict
G=np.array([[1.,-.5,0],[-.5,1.,0],[0,0,1.]])
Dxy={0:(0,0),1:(1,0),2:(0,1),3:(1,1),4:(-1,-1),5:(0,-1),6:(-1,0)}
def w0(i,j):return np.array([*Dxy[(j-i)%7],(j//7-i//7+1)%3-1],float)
def seed():
 fs={tuple(sorted((i,(i+1)%7,(i+j)%7)))for i in range(7)for j in (3,5)}
 cells=[]
 for l in range(3):
  for f in sorted(fs):
   lo=[7*l+i for i in f];hi=[7*((l+1)%3)+i for i in f]
   for j in range(3):
    ids=tuple(sorted(lo[:j+1]+hi[j:]));p=np.array([w0(ids[0],k)for k in ids])
    cells.append((ids,p))
 assert len(cells)==126
 return cells,21
def local(p,metric=G):
 A=np.c_[np.ones(4),p];grad=np.linalg.inv(A)[1:,:]
 V=abs(np.linalg.det(A))*np.sqrt(np.linalg.det(metric))/6
 K=V*grad.T@np.linalg.inv(metric)@grad;M=V*(np.eye(4)+np.ones((4,4)))/20
 return K,M,V
def compose(cells,n,metric=G):
 K=np.zeros((n,n));M=K.copy();V=0.
 for ids,p in cells:
  k,m,v=local(p,metric)
  K[np.ix_(ids,ids)]+=k;M[np.ix_(ids,ids)]+=m;V+=v
 return K,M,V
def refine(cells,n,P):
 new=[];P0=[x for x in P]
 for ids,p in cells:
  x=n;n+=1;mid=p.mean(axis=0);P0.append(P[list(ids)].mean(axis=0))
  for j in range(4):
   k=[i for i in range(4)if i!=j]
   new.append((tuple(ids[i]for i in k)+(x,),np.vstack([p[k],mid])))
 return new,n,np.array(P0)


from scipy.linalg import expm
from scipy.linalg import cholesky,solve_triangular
def sqroot(A):
    l,U=eigh(A);assert min(l)>0
    return (U*np.sqrt(l))@U.T
def response(cells,n,level):
    # Strain is in a fixed orthonormal frame, trace-free preserves volume.
    gi=sqroot(np.linalg.inv(G))
    H=[np.diag([1.,-1.,0.])/np.sqrt(2),np.array([[0,1,0],[1,0,0],[0,0,0.]])/np.sqrt(2),np.diag([1.,1.,-2.])/np.sqrt(6)]
    K,M,V=compose(cells,n); L=cholesky(M,lower=True)
    def whiten(D):
        return solve_triangular(L,solve_triangular(L,D,lower=True).T,lower=True).T
    def mat(P):
        # P is the inverse spatial metric perturbation; fixed determinant volume.
        D=np.zeros((n,n))
        for ids,p in cells:
            grad=np.linalg.inv(np.c_[np.ones(4),p])[1:]
            vv=abs(np.linalg.det(np.c_[np.ones(4),p]))*np.sqrt(np.linalg.det(G))/6
            D[np.ix_(ids,ids)]+=vv*grad.T@P@grad
        return whiten(D)
    m=.7;K0=whiten(K)+m*m*np.eye(n);l,U=eigh(K0);w=np.sqrt(l)
    assert min(l)>.48
    Ds=[mat(-gi@h@gi) for h in H]
    DD=[[mat(gi@(a@b+b@a)/2@gi) for b in H] for a in H]
    X=np.array([U.T@d@U for d in Ds])
    # Ordered pair convention: each offdiagonal unordered transition counted twice.
    amp=X/np.sqrt(8*w[None,:,None]*w[None,None,:])
    freq=w[:,None]+w[None,:]
    A=amp.reshape(3,-1); f=freq.ravel()
    # M_k is positive spectral moment of the actual two-phonon stress transitions.
    def mom(k):return (A*f**k)@A.T
    S=2*mom(-1);Q=mom(-2);I=2*mom(-3)
    assert min(eigh(np.block([[S/2,Q],[Q,I/2]]),eigvals_only=True))>-1e-9
    bound=I-4*Q@np.linalg.pinv(S)@Q
    assert min(eigh(bound,eigvals_only=True))>-1e-9
    direct=np.array([[np.sum(np.diag(U.T@d@U)/(4*w)) for d in row] for row in DD])
    Hess=direct-S
    def energy(h):
        k=mat(gi@expm(-sum(x*y for x,y in zip(h,H)))@gi)+m*m*np.eye(n)
        return float(np.sqrt(eigh(k,eigvals_only=True)).sum()/2),k
    # Three independent direction checks, exact Gaussian fidelity formula.
    E0=float(w.sum()/2); R0=sqroot(K0); ld0=np.linalg.slogdet(R0)[1]
    finite=[]
    directions=[np.eye(3)[i] for i in range(3)]+[np.array([1.,-2.,.5])/np.sqrt(5.25)]
    for v in directions:
        eps=.001
        e1,k1=energy(eps*v);e2,k2=energy(-eps*v)
        cur=(e1+e2-2*E0)/eps**2; expect=float(v@Hess@v)
        r1=sqroot(k1)
        logF=n*np.log(2)+.5*(ld0+np.linalg.slogdet(r1)[1])-np.linalg.slogdet(R0+r1)[1]
        qnum=-logF/eps**2; qexp=float(v@Q@v)
        assert abs(cur-expect)<.001*max(1,abs(expect))
        assert abs(qnum-qexp)<.001*max(1,abs(qexp))
        finite.append(dict(direction=v.tolist(),hessian=expect,hessian_fd=cur,metric=qexp,metric_overlap=qnum))
    # Rigorous lower bound on imaginary-frequency force response in every direction.
    tests=[];matrix_tests=[]
    for nu in (.1,1.,3.,10.,30.):
        dyn=(A*(2*f/(f*f+nu*nu)))@A.T
        lower=S@np.linalg.pinv(S+nu*nu*I)@S
        residues=eigh(dyn-lower,eigvals_only=True)
        assert min(residues)>-1e-9 and min(eigh(S-dyn,eigvals_only=True))>-1e-9
        matrix_tests.append(dict(nu=nu,minimum_lower_gap=float(min(residues)),lower=lower.tolist(),response=dyn.tolist()))
    for v in directions:
        sv=float(v@S@v);iv=float(v@I@v);q=float(v@Q@v)
        for nu in (.1,1.,3.,10.,30.):
            av=v@A; val=float(np.sum(2*f*av**2/(f*f+nu*nu)))
            lower=sv/(1+nu*nu*iv/sv)
            assert lower<=val+1e-9 and val<=sv+1e-9
            tests.append(dict(direction=v.tolist(),nu=nu,lower=lower,exact=val,upper=sv))
        assert sv*iv>=4*q*q-1e-9
    return dict(level=level,n=n,tetrahedra=len(cells),volume=V,vacuum_energy=E0,
                force_softening=S.tolist(),metric=Q.tolist(),induced_inertia=I.tolist(),full_vacuum_hessian=Hess.tolist(),direct_hessian=direct.tolist(),
                bound_min_eigenvalue=float(min(eigh(bound,eigvals_only=True))),scaling=dict(trace_S=float(np.trace(S)),trace_Q=float(np.trace(Q)),trace_I=float(np.trace(I))),finite_checks=finite,dynamic_checks=tests,matrix_dynamic_checks=matrix_tests)
def isospectral():
    # tiny exact two-qubit controls: identical energy, metric, response but opposite orientation.
    # H = x X + y Y + z Z; complex conjugation preserves real response and flips Berry orientation.
    X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1.,-1.]);h=[X,Y,Z]
    rows=[]
    for v in ([.3,.4,1.],[.5,-.2,.7],[1.,.1,-.4]):
        for c in (1,-1):
            hs=[X,c*Y,Z]
            e,u=eigh(sum(a*d for a,d in zip(v,hs))); a=np.array([np.vdot(u[:,1],d@u[:,0]) for d in hs]);gap=e[1]-e[0]
            q=np.outer(a.conj(),a)/gap**2;S=2*gap*q.real;I=2*q.real/gap
            assert np.max(np.abs(S@np.linalg.pinv(S)@S-S))<1e-10
            assert np.max(np.abs(I-4*q.real@np.linalg.pinv(S)@q.real))<1e-10
            rows.append(dict(v=v,orientation=c,energy=float(e[0]),metric=q.real.tolist(),berry=(-2*q.imag).tolist(),S=S.tolist(),I=I.tolist()))
    for i in range(0,len(rows),2):
        for k in ('metric','S','I'):assert np.allclose(rows[i][k],rows[i+1][k],atol=1e-12)
        assert np.allclose(rows[i]['berry'],-np.array(rows[i+1]['berry']),atol=1e-12)
    return rows
def main():
    cells,n=seed();P=np.eye(n);out=[]
    for level in range(3):
        out.append(response(cells,n,level))
        if level<2:cells,n,P=refine(cells,n,P)
    print(json.dumps(dict(torus=out,orientation=isospectral()),indent=2))
if __name__=='__main__':main()
