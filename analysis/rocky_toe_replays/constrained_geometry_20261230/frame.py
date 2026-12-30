"""Conjugate SU6 order and local spin-two constraint tests."""
import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
import scipy.sparse.linalg as sla
from itertools import combinations
from math import sqrt,ceil,prod
import json
rng=np.random.default_rng(13147)
n=6; pairs=list(combinations(range(n),2)); d=len(pairs)
def Ef():
    E=np.zeros((n,n,d,d))
    for a in range(n):
      for b in range(n):
       for j,p in enumerate(pairs):
        if b not in p:continue
        k=p.index(b);q=list(p);q.pop(k);sg=(-1)**k
        if a in q:continue
        k=sum(x<a for x in q);q.insert(k,a);sg*=(-1)**k
        E[a,b,pairs.index(tuple(q)),j]=sg
    return E
def rep2(E):
    pp=list(combinations(range(d),2))+[(i,i) for i in range(d)]
    S=np.zeros((d*d,len(pp)))
    W=np.zeros((len(list(combinations(range(n),4))),len(pp)))
    quads=list(combinations(range(n),4))
    for k,(i,j) in enumerate(pp):
        S[d*i+j,k]=1 if i==j else 1/sqrt(2)
        S[d*j+i,k]=1 if i==j else 1/sqrt(2)
        p=pairs[i]+pairs[j]
        if len(set(p))==4:
            sg=(-1)**sum(p[a]>p[b] for a in range(4) for b in range(a+1,4))
            W[quads.index(tuple(sorted(p))),k]=sqrt(2)*sg
    U=S@la.null_space(W)
    E2=np.array([[U.T@(np.kron(E[a,b],np.eye(d))+np.kron(np.eye(d),E[a,b]))@U for b in range(n)] for a in range(n)])
    v=U.T@np.eye(d*d)[:,0]
    assert len(v)==105 and abs(np.linalg.norm(v)-1)<1e-12
    return E2,v
def crep(E,v,m):
    dd=len(v);C=sum(E[a,b]@E[b,a] for a in range(n) for b in range(n))
    c=2*m*m+8*m
    assert np.max(abs(C-c*np.eye(dd)))<1e-10
    highest=max(np.linalg.norm(E[a,b]@v) for a in range(n) for b in range(a+1,n))
    assert highest<1e-10
    e=np.einsum('i,abij,j->ab',v,E,v)
    assert np.max(abs(e-np.diag([m,m,0,0,0,0])))<1e-10
    def same(X):return sum(E[a,b]@X@E[b,a].T for a in range(n) for b in range(n))
    def cross(X):return sum(E[a,b]@X@E[a,b].T for a in range(n) for b in range(n))
    V=np.outer(v,v);I=np.eye(dd)/sqrt(dd)
    sr=np.linalg.norm(same(V)-2*m*m*V);cr=np.linalg.norm(cross(I)-c*I)
    assert max(sr,cr)<1e-9
    # The adjoint excitation is exact in R tensor R*: Q eigenvalue C-6.
    X=E[0,1];ar=np.linalg.norm(cross(X)-(c-n)*X)
    assert ar<1e-9
    return dict(m=m,dimension=dd,casimir=c,collective_projected_gap_over_g=n/m,collective_singlet_order=4/3+8/m,casimir_residual=float(np.max(abs(C-c*np.eye(dd)))),highest_residual=float(highest),product_same_residual=float(sr),singlet_residual=float(cr),adjoint_residual=float(ar))
def pair_spectra(E):
    A=sum(np.kron(E[a,b],E[b,a]) for a in range(n) for b in range(n))
    B=sum(np.kron(E[a,b],E[a,b]) for a in range(n) for b in range(n))
    def mult(H):
        u,c=np.unique(np.rint(la.eigvalsh(H)).astype(int),return_counts=True)
        return dict(zip(map(str,u),map(int,c)))
    sa=mult(2*np.eye(d*d)-A);sb=mult(10*np.eye(d*d)-B)
    assert sa=={'0':105,'2':105,'6':15}
    assert sb=={'0':1,'6':35,'10':189}
    return sa,sb
def mg(n):
    A=np.zeros((n*n,n*n))
    for x in range(n):
      for y in range(n):
       i=x*n+y
       for s in [-1,1]:
        for xx,yy in [((x+s*2*y)%n,y),((x+s*(2*y+1))%n,y),(x,(y+s*2*x)%n),(x,(y+s*(2*x+1))%n)]:
         A[i,xx*n+yy]+=1
    assert np.max(abs(A-A.T))==0
    return 8*np.eye(n*n)-A,float(np.trace(A)/(n*n))
def gcheck():
    rows=[]
    boundgap=8-5*sqrt(2)
    for n0 in [3,4,5,7,11,17,23]:
      L,loops=mg(n0);lam=la.eigvalsh(L)[1];assert lam>=boundgap-1e-10
      gap=min(lam,2)
      z=8-loops
      for m in [32,64,100]:
        b=4/3+8/m-8*(z+1)/(m*gap)
        rows.append(dict(side=n0,sites=n0*n0,m=m,spectral_gap=lam,duplex_gap=gap,bound=b))
      # independently test arbitrary Hilbert-valued vectors (including nonreal ones)
      h=2*len(L);vec=rng.normal(size=(h,8))+1j*rng.normal(size=(h,8))
      M=np.block([[L+np.eye(len(L)),-np.eye(len(L))],[-np.eye(len(L)),L+np.eye(len(L))]])
      energy=np.real(np.vdot(vec,M@vec));var=np.linalg.norm(vec-vec.mean(axis=0))**2
      assert energy+1e-8>=gap*var
    for L in [8,32,128]:
      gap=min(4*np.sin(np.pi/L)**2,2)
      m=ceil(120/gap)
      rows.append(dict(cubic_side=L,m=m,duplex_gap=gap,bound=4/3+8/m-56/(m*gap)))
    return rows,4/3+8/64-72/(64*boundgap),4/3+8/100-72/(100*boundgap)
def spin(j):
    m=np.arange(-j,j+1);P=np.zeros((len(m),len(m)),complex)
    for i in range(len(m)-1):P[i+1,i]=sqrt(j*(j+1)-m[i]*(m[i]+1))
    return [(P+P.T)/2,(P-P.T)/(2j),np.diag(m)]
def tangent():
    J=[np.kron(A,np.eye(2))-np.kron(np.eye(4),B.T) for A,B in zip(spin(1.5),spin(.5))]
    C=sum(a@a for a in J)
    ev=la.eigvalsh(C)
    assert np.max(abs(ev-np.array([2]*3+[6]*5)))<1e-12
    return ev.tolist()
# Orthogonal symmetric tensor basis; first five tracefree, sixth trace.
e=np.eye(3);sym=lambda a,b:(np.outer(a,b)+np.outer(b,a))/sqrt(2)
B=np.array([np.diag([1,-1,0])/sqrt(2),np.diag([1,1,-2])/sqrt(6),sym(e[0],e[1]),sym(e[0],e[2]),sym(e[1],e[2]),np.eye(3)/sqrt(3)])
def maps(k):
    k2=k@k
    P=np.eye(3)-np.outer(k,k)/k2
    mat=lambda X:np.einsum('aij,bij->ab',B,X)
    G=np.array([np.outer(k,u)+np.outer(u,k) for u in e])
    D=mat(G)
    tt=mat(np.array([P@h@P-P*np.trace(P@h)/2 for h in B]))
    V=np.array([h@k for h in B]).T
    tr=np.trace(B,axis1=1,axis2=2)
    U=np.array([k@h@k for h in B])
    # Fierz-Pauli gradient energy and DeWitt momentum matrix
    K=k2*np.eye(6)-2*V.T@V-k2*np.outer(tr,tr)+np.outer(tr,U)+np.outer(U,tr)
    T=np.eye(6)-np.outer(tr,tr)/2
    R=U-k2*tr
    C=np.block([[np.zeros((3,6)),D.T],[R[None,:],np.zeros((1,6))]])
    J=np.block([[np.zeros((6,6)),np.eye(6)],[-np.eye(6),np.zeros((6,6))]])
    H=la.block_diag(K,T)
    # Gauge invariance: H flow preserves constraint subspace
    Y=C@J@H;closure=np.linalg.norm(Y-Y@np.linalg.pinv(C)@C)
    assert np.linalg.matrix_rank(C)==4 and np.linalg.norm(C@J@C.T)<1e-10
    assert np.linalg.norm(K@D)<1e-10 and closure<1e-10
    assert np.linalg.norm(K@tt-k2*tt)<1e-10 and np.linalg.norm(T@tt-tt)<1e-10
    assert np.max(abs(la.eigvalsh(K)/k2-np.array([-1,0,0,0,1,1])))<1e-10
    assert np.max(abs(la.eigvalsh(T)-np.array([-.5,1,1,1,1,1])))<1e-10
    # tracefree quadratic stiffness is a k² identity plus b V^T V. gauge map D5
    D5=D[:5]; I5=np.eye(5);V5=V[:,:5]
    stack=np.stack([(k2*I5@D5).ravel(),(V5.T@V5@D5).ravel()],axis=1)
    assert np.linalg.matrix_rank(stack)==2
    # local fourth-order transverse-traceless projector can be written without division
    N=k2*np.eye(3)-np.outer(k,k)
    loc=mat(np.array([N@h@N-N*np.trace(N@h)/2 for h in B]))
    assert np.linalg.norm(loc-k2*k2*tt)<1e-9
    assert np.linalg.norm(loc@D)<1e-8
    return max(closure,np.linalg.norm(C@J@C.T),np.linalg.norm(K@D)),float(np.linalg.svd(stack,compute_uv=False)[-1]/(k2**1.5))
def main():
    E=Ef();E2,v=rep2(E)
    rep=[crep(E,np.eye(d)[:,0],1),crep(E2,v,2)]
    pa=pair_spectra(E);go,b64,b100=gcheck();spins=tangent()
    rows=[maps(k) for k in [np.array([0.,0.,1.]),np.array([1.,2.,3.])]+[rng.normal(size=3) for _ in range(64)]]
    out=dict(representations=rep,pair_penalties=pa,expander_bound_m64=b64,expander_bound_m100=b100,graph_rows=go,tangent_casimir=spins,constraint_tests=len(rows),max_constraint_error=max(a for a,b in rows),min_tf_gauge_rank_singular=min(b for a,b in rows))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
