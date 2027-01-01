"""Induced quotient metric on the actual Life 13197 rational rank-four bundle."""
import os,sys,json,itertools as it
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
from pathlib import Path
import numpy as np,sympy as sp
p=Path(__file__).resolve().parent
src=p.parent/'causal_holonomy_20270101/matter'
sys.path.insert(0,str(p.parent/'full_reciprocal_20270101/matter'))
from metric import samples
from rational import run,x
data,cubics,quintic,bas,ch=run(2)
Z=sp.symbols('z0:5')
scale=[(129148/float(quintic.coeff(u,5)))**.2 for u in x]
sub=dict(zip(x,[a*b for a,b in zip(scale,Z[1:])]))
F=sp.Matrix([[a.subs(sub) for a in cubics]+[Z[0]]])
g=sp.Matrix([sub[a] for a in x]+[Z[0],-F[0,4]])
bd=np.array([0]*5+[2])
bc=[0,1,2,3,-1,0]
reps=[[(0,(0,)+sp.Poly(m,*x).monoms()[0]) for m in bas[t]] for t in range(5)]
def lamb(M):
    f=sp.lambdify(Z,list(M),'numpy')
    return lambda z:np.column_stack(np.broadcast_arrays(z[:,0],*f(*z.T))[1:]).reshape((len(z),)+M.shape)
ff=lamb(F);gg=lamb(g);grad=[lamb(F.diff(x)) for x in Z]
def adj(a):return a.conj().swapaxes(-1,-2)
def geom(z,J,s,G,WO,WF):
    f=ff(z)
    roots=s[:,None]**(bd/2)
    a=f*roots[:,None,:]
    b=gg(z)/roots[:,:,None]
    b/=np.linalg.norm(b,axis=1,keepdims=True)
    R=np.linalg.inv(a@adj(a))
    P=np.eye(6)-adj(a)@R@a-b@adj(b)
    assert np.max(abs(P@P-P))<1e-7 and np.max(abs(P@b))<1e-7
    df=np.einsum('nxij,nxk->nkij',np.stack([v(z) for v in grad],axis=1),J)
    ds=np.einsum('na,nai->ni',z,J.conj())/s[:,None]
    q=adj(df)*roots[:,None,:,None]+(bd[None,None,:,None]*ds[:,:,None,None])*adj(a)[:,None]
    L=P[:,None]@q@R[:,None]
    return f,roots,P,L,ds,np.linalg.cholesky(np.linalg.inv(G).conj())
def prod(z,idx):
    return np.prod(z[:,idx],axis=-1)
def gram(sample,t):
    idx=[(j,m,c) for j,d in enumerate(bd) for m in it.combinations_with_replacement(range(5),d+1) for c in range(5) if (sum(m)-c-bc[j])%5==t]
    j=np.array([r[0] for r in idx])
    c=np.array([r[2] for r in idx])
    d=len(reps[t])
    assert len(idx)==60
    mats=np.zeros((2,d+len(j),d+len(j)),complex)
    for a in range(0,len(sample[0]),96):
        part=[x[a:a+96] for x in sample]
        z,J,s,G,WO,WF=part
        f,r,P,L,ds,W=geom(*part)
        sec=np.zeros((len(z),1,d),complex)
        for u,(i,m) in enumerate(reps[t]):sec[:,i,u]=np.prod((z*np.array([1]+scale))**np.array(m),axis=1)
        raw=L@sec[:,None]
        h=np.column_stack([np.prod(z[:,m],axis=1) for _,m,_ in idx])/s[:,None]
        b=h*z[:,c].conj()
        db=(J[:,c,:].conj()-z[:,c,None].conj()*ds[:,None])*h[:,:,None]
        ex=P[:,None,:,j]*(db.transpose(0,2,1)/r[:,None,j])[:,:,None,:]-(L@f[:,None,:,:,][:,:,:,j])*b[:,None,None,:]
        allv=np.einsum('nkij,nkl->nlij',np.concatenate([raw,ex],axis=-1),W,optimize=True)
        for u,w in enumerate([WO,WF]):
            y=(allv*np.sqrt(w)[:,None,None,None]).reshape(-1,d+len(j))
            mats[u]+=adj(y)@y
    return mats/np.array([sum(sample[4]),sum(sample[5])])[:,None,None]
def pack(A):return [[str(complex(x)) for x in row] for row in A]
def check():
    z,J,s,G,WO,WF=[x[:4] for x in samples(5,419)]
    f,r,P,L,ds,W=geom(z,J,s,G,WO,WF)
    def lift(z):
        f=ff(z)
        rinv=np.sum(abs(z)**2,1)[:,None]**bd
        q=adj(f)*rinv[:,:,None]
        return q@np.linalg.inv(f@q)
    h=2.e-6
    errors=[]
    for i in range(3):
        v=h*J[:,:,i]
        d=(lift(z+v)-lift(z-v)+1j*(lift(z+1j*v)-lift(z-1j*v)))/(4*h)
        errors.append(float(np.linalg.norm(P@(d/r[:,:,None])-L[:,i])/np.linalg.norm(L[:,i])))
    print('derivative',errors)
    assert max(errors)<1.e-5
    (p/'derivative4.json').write_text(json.dumps(errors)+'\n')
check()
out=[]
for n in (7,9,10):
    ss=[samples(n,k) for k in (157,224)]
    for t in range(5):
        d=len(reps[t])
        for u,(A,B) in enumerate(zip(*[gram(sample,t) for sample in ss])):
            norm=np.sqrt(np.maximum(A.diagonal().real,1e-30))
            K=A/norm[:,None]/norm[None,:]
            w,V=np.linalg.eigh(K[d:,d:])
            sel=w>w.max()*1e-10
            tmp=V[:,sel]
            X=-(tmp/w[sel])@(adj(tmp)@K[d:,:d])
            T=np.vstack([np.eye(d),X*norm[None,:d]/norm[d:,None]])
            fitted=adj(T)@A@T
            held=adj(T)@B@T
            assert np.linalg.eigvalsh(held).min()>0 and np.linalg.eigvalsh(fitted).min()>0
            out.append(dict(n=n,t=t,measure=u,rank=int(sel.sum()),held=pack(held),train=pack(fitted),raw=pack(B[:d,:d])))
        print(n,t,sel.sum(),np.linalg.eigvalsh(held),flush=True)
(p/'metric4.json').write_text(json.dumps(out,indent=1)+'\n')
