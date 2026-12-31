"""Native flat-torus slab entropy, modular energy and curvature discriminators."""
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

def birth(cells,n,P,z):
    oldn=n; nz=list(z)
    nc,nn,np_=refine(cells,n,P)
    for ids,p in cells:
        nz.append((z[ids[0]]-p[0,2]+p[:,2].mean())%3)
    assert len(nz)==nn and len(cells)+oldn==nn
    return nc,nn,np_,np.array(nz)
def gauss(cells,n,s,mass=.7):
    gi=sqroot(np.linalg.inv(G))
    h=np.diag([1.,-1.,0.])/np.sqrt(2)
    inv=gi@expm(-s*h)@gi
    metric=np.linalg.inv(inv)
    assert abs(np.linalg.det(metric)-np.linalg.det(G))<1e-12
    K,M,V=compose(cells,n,metric)
    K+=mass**2*M
    L=cholesky(M,lower=True)
    invL=solve_triangular(L,np.eye(n),lower=True)
    H=invL@K@invL.T
    w,U=eigh(H);w=np.sqrt(w)
    Q=invL.T@(U/(2*w))@U.T@invL
    P=L@(U*(w/2))@U.T@L.T
    assert np.linalg.norm(Q@P-np.eye(n)/4,ord=np.inf)<1e-7
    return Q,P,K,M,V
def reduce(Q,P,sub,mod=False):
    X=Q[np.ix_(sub,sub)];Y=P[np.ix_(sub,sub)]
    R=sqroot(X);mu,O=eigh(R@Y@R)
    assert min(mu)>.25-1e-8
    nu=np.sqrt(np.maximum(mu,.25))
    x=nu-.5
    from scipy.special import xlogy
    S=float(np.sum(xlogy(x+1,x+1)-xlogy(x,x)))
    if not mod:return S
    assert min(nu)>.5+1e-12,(len(sub),min(nu))
    eps=np.log1p(1/(nu-.5))
    invR=np.linalg.inv(R)
    hq=invR@((O*(eps*nu))@O.T)@invR
    hp=R@((O*(eps/nu))@O.T)@R
    return S,hq,hp,nu
def main():
    cells,n=seed();P=np.eye(n);z=np.arange(n)//7
    out=[]
    for layer in range(3):
        # Two fixed coordinate slabs of width 0.5 on a period-three circle.
        A=np.flatnonzero(np.abs((z+.0+1.5)%3-1.5)<.25-1e-9)
        B=np.flatnonzero(np.abs((z-1+1.5)%3-1.5)<.25-1e-9)
        AB=np.r_[A,B]
        Aw=np.flatnonzero(np.abs((z+1.5)%3-1.5)<.3-1e-9)
        Bw=np.flatnonzero(np.abs((z-1+1.5)%3-1.5)<.3-1e-9)
        ABw=np.r_[Aw,Bw]
        Q0,P0,K0,M0,V=gauss(cells,n,0)
        S0,hq,hp,nu=reduce(Q0,P0,A,True)
        KB=K0[np.ix_(A,A)];IB=np.linalg.inv(M0)[np.ix_(A,A)]
        gq=eigh(hq,KB,eigvals_only=True);gp=eigh(hp,IB,eigvals_only=True)
        # For coherent displacements supported on A: compare the modular
        # energy and ordinary total field energy, both exact quadratics.
        modes=[]
        for field,h,base in [('q',hq,KB),('p',hp,IB)]:
            lam,e=eigh(h,base)
            for j in (0,len(lam)-1):
                d=e[:,j];phys=float(d@base@d/2);mod=float(d@h@d/2)
                assert abs(mod/phys-lam[j])<1e-8
                modes.append(dict(field=field,index=j,physical_energy=phys,modular_energy=mod,effective_beta=mod/phys))
        samples=[]
        for s in [-.6,-.3,-.1,0,.1,.3,.6]:
            Q,Y,K,M,Vn=gauss(cells,n,s)
            SA=reduce(Q,Y,A);SB=reduce(Q,Y,B);SAB=reduce(Q,Y,AB)
            mutual=SA+SB-SAB
            dmod=float(np.trace(hq@(Q-Q0)[np.ix_(A,A)]+hp@(Y-P0)[np.ix_(A,A)])/2)
            rel=dmod-(SA-S0)
            assert rel>-1e-8 and mutual>-1e-8 and abs(Vn-V)<1e-9
            wide=reduce(Q,Y,Aw);wideB=reduce(Q,Y,Bw);wideAB=reduce(Q,Y,ABw)
            samples.append(dict(s=s,entropy_A=SA,entropy_B=SB,entropy_union=SAB,mutual=mutual,modular_energy_change=dmod,relative_entropy=rel,wide_entropy=wide,wide_mutual=wide+wideB-wideAB))
        out.append(dict(layer=layer,n=n,volume=V,slab_boundary_area=2*V/3,slab_volume=V/6,count_A=len(A),count_B=len(B),wide_count_A=len(Aw),wide_count_B=len(Bw),nu_min=float(min(nu)),min_q_beta=float(min(gq)),max_q_beta=float(max(gq)),min_p_beta=float(min(gp)),max_p_beta=float(max(gp)),coherent_comparators=modes,samples=samples))
        if layer<2:cells,n,P,z=birth(cells,n,P,z)
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
