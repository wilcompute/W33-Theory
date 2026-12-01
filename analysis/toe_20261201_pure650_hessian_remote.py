"""Pure 650 projected Hermitian mediator, unrestricted Schur Hessian."""
import json, os
from pathlib import Path
os.environ.setdefault('OPENBLAS_NUM_THREADS','2')
os.environ.setdefault('OMP_NUM_THREADS','2')
import numpy as np
ROOT=Path(__file__).resolve().parent.parent
C=json.loads((ROOT/'data/toe_20261130_signed_e6_cubic.json').read_text())
W=np.array(C['weights']);R=np.array(C['simple_roots']);inv=np.linalg.inv(R.T);cart=R@R.T/4
idx={tuple(w):i for i,w in enumerate(W)}
roots=sorted({tuple(a-b) for a in W for b in W if (a-b)@(a-b)==8})
def eps(a,b):
    x=np.rint(inv@a).astype(int);y=np.rint(inv@b).astype(int)
    return (-1)**int(x@np.tril(cart,-1)@y+x@y)
G=[]
for r in roots:
    if next(v for v in r if v)!=abs(next(v for v in r if v)):continue
    A=np.zeros((27,27))
    for j,w in enumerate(W):
        i=idx.get(tuple(w+r))
        if i is not None:A[i,j]=eps(r,w)
    G.extend([(A+A.T)/np.sqrt(2),1j*(A-A.T)/np.sqrt(2)])
G.extend([np.diag(W[:,j]/2) for j in range(5)]+[np.diag(W[:,5:].sum(1)/(2*np.sqrt(3)))])
G=np.array(G,complex)
assert len(G)==78
F=np.concatenate([np.eye(27)[None,:,:]/np.sqrt(27),G/np.sqrt(6)])
assert np.max(abs(np.einsum('aij,bij->ab',G.conj(),G)-6*np.eye(78)))<1e-10
H=np.zeros((27,27,27))
for row in C['triples']:
    t=row['t'];s=row['sign']
    for k in t:
        i,j=[v for v in t if v!=k];H[k,i,j]=H[k,j,i]=s
g=.1;lam=1.
def unpack(z):
    x=z[:27]+1j*z[27:54];y=z[54:81]+1j*z[81:108];A=np.einsum('a,aij->ij',z[108:],G)
    return x,y,A
def pack(x,y,A):
    return np.r_[2*x.real,2*x.imag,2*y.real,2*y.imag,np.einsum('aij,ij->a',G.conj(),A).real]
def tr(A):return np.trace(A).real
def norm(x):return np.vdot(x,x).real
def evaluate(z,kappa,c):
    x,y,A=unpack(z)
    X=np.einsum('a,aij->ij',x,H);Y=np.einsum('a,aij->ij',y,H)
    fx=X@x/2;fy=Y@y/2;xy=X@y;ax=A@x;ay=A@y
    rx=norm(x)-1;ry=norm(y)-1;inner=np.vdot(x,y);ra=tr(A@A)/6-30
    base=rx**2+ry**2+abs(inner)**2+norm(fx)+norm(fy)+norm(xy)+norm(ax)+norm(ay)+ra**2
    gx=2*rx*x+inner.conjugate()*y+X.conj().T@fx+Y.conj().T@xy+A@ax
    gy=2*ry*y+inner*x+Y.conj().T@fy+X.conj().T@xy+A@ay
    R=np.outer(x,x.conj())+np.outer(y,y.conj());D=A@R+R@A+(2*ra/3)*A
    M=np.eye(27)+lam*(X.conj().T@X+Y.conj().T@Y);mu,U=np.linalg.eigh(M)
    A2=A@A;invmass=2/(mu[:,None]+mu[None,:]);Frot=U.conj().T@F@U
    Fflat=Frot.reshape(79,-1);Lflat=(Frot*invmass).reshape(79,-1)
    target=g*invmass*(U.conj().T@A2@U)
    gram=(Fflat.conj()@Lflat.T).real
    lag=np.linalg.solve(gram,(Fflat.conj()@target.ravel()).real)
    S=U@(target-np.einsum('a,aij->ij',lag,Frot)*invmass)@U.conj().T
    assert np.max(abs(np.einsum('aij,ij->a',F.conj(),S)))<1e-9
    S2=S@S;eff=-g*tr(S@A2)
    gx=kappa*gx+lam*np.einsum('aij,ij->a',H,X@S2)
    gy=kappa*gy+lam*np.einsum('aij,ij->a',H,Y@S2)
    D=kappa*D-2*g*(A@S+S@A)
    invariants=np.array([rx,ry,ra,np.vdot(x,ax).real,np.vdot(y,ay).real])
    gx+=c[0]*x+c[3]*ax;gy+=c[1]*y+c[4]*ay
    D+=c[2]*A/3+c[3]*np.outer(x,x.conj())+c[4]*np.outer(y,y.conj())
    return kappa*base+eff+c@invariants,pack(gx,gy,D),S
def run():
    x=np.eye(27)[10];y=np.eye(27)[11]
    A=np.diag(W@np.array([2,2,2,-3,-3,0,0,0])/2)
    z=np.r_[x,np.zeros(27),y,np.zeros(27),np.einsum('aij,ij->a',G.conj(),A).real/6]
    assert np.max(abs(unpack(z)[2]-A))<1e-12
    zero=np.zeros(5);_,grad,_=evaluate(z,0,zero)
    J=np.array([evaluate(z,0,c)[1]-grad for c in np.eye(5)]).T
    c=np.linalg.lstsq(J,-grad,rcond=None)[0]
    stationary=float(np.linalg.norm(evaluate(z,1,c)[1]));print('stationarity',stationary,'matching',c.tolist(),'residual',[(int(i),float(v)) for i,v in enumerate(evaluate(z,1,c)[1]) if abs(v)>1e-9],flush=True);assert stationary<1e-9
    rng=np.random.default_rng(42);v=rng.normal(size=186);v/=np.linalg.norm(v)
    zz=z+.03*v;val,grad,_=evaluate(zz,10,c)
    fd=(evaluate(zz+1e-6*v,10,c)[0]-evaluate(zz-1e-6*v,10,c)[0])/2e-6
    grad_check=abs(fd-grad@v);assert grad_check<1e-6
    V=np.array([np.r_[(-1j*T@x).real,(-1j*T@x).imag,(-1j*T@y).real,(-1j*T@y).imag,np.einsum('aij,ij->a',G.conj(),-1j*(T@A-A@T)).real/6] for T in G]).T
    Q,s,_=np.linalg.svd(V,full_matrices=True);rank=sum(s>1e-8);assert rank==66
    results=[]
    for k in [1,10]:
        h=1e-5;D=np.eye(186)*h
        B=np.array([(evaluate(z+d,k,c)[1]-evaluate(z-d,k,c)[1])/(2*h) for d in D]).T
        sym=float(np.max(abs(B-B.T)));B=(B+B.T)/2
        ev=np.linalg.eigvalsh(Q[:,rank:].T@B@Q[:,rank:])
        null=float(np.max(abs(B@Q[:,:rank])))
        results.append(dict(stiffness=k,positive=int(sum(ev>1e-6)),negative=int(sum(ev<-1e-6)),min=float(ev[0]),max=float(ev[-1]),gauge_null_residual=null,symmetry_residual=sym))
    result=dict(tadpoles=c.tolist(),stationarity=stationary,gradient_check=float(grad_check),gauge_rank=int(rank),rows=results)
    print(json.dumps(result),flush=True)
    (ROOT/'data/toe_20261201_pure650_hessian_remote.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':run()
