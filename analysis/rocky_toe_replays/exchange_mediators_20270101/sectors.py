"""Five-character Galerkin calculation on the original two-term bundle only."""
from pathlib import Path
import sys,os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ[k]='1'
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here.parent/'full_reciprocal_20270101/matter'),str(here.parents[1])]
os.chdir(here.parents[1])
import metric as m
import toe_pass13193_curved as C
import numpy as np, json,itertools as it
from scipy.linalg import qr
S=C.points()
assert len(S)==15
groups=[]
for j,(z,y) in enumerate(S):
    r=(z[3]/z[4])**5
    if all(abs(r-t)>1e-6*abs(r) for t,i in groups): groups.append((r,j))
assert len(groups)==3
base=[S[j] for t,j in sorted(groups,key=lambda p:(p[0].real,p[0].imag))]
omega=np.exp(2j*np.pi/5)
pts=[(z*omega**(np.arange(5)*k),y*omega**(-np.array(C.c)*k)) for z,y in base for k in range(5)]
assert max(np.linalg.norm(y@C.f(z)) for z,y in pts)<1e-8
R=np.array([[sum(z**5)*z[k]*np.prod(y**a) for z,y in pts] for k in range(5) for a in C.MO(3,3)])
R/=abs(R).max(0)
_,s,v=np.linalg.svd(R)
assert s[-2]>1e-7 and s[-1]<1e-8
res=v[-1].conj()
assert np.max(abs(res.reshape(3,5)-res[::5,None]))<1e-7
root=(5*res[::5])**(1/3)
def select(k):
    terms=[(i,a,b) for i in range(3) for a,b in it.combinations_with_replacement(range(5),2) if (a+b-C.c[i])%5==k]
    ev=np.array([[y[i]*z[a]*z[b] for i,a,b in terms] for z,y in pts])
    p=qr(ev[::5],pivoting=True)[2][:3]
    V=np.linalg.inv(root[:,None]*ev[::5,p])
    trial=[(j,a,b,c) for j,u in enumerate(m.bc) for a,b in it.combinations_with_replacement(range(5),2) for c in range(5) if (a+b-c-u)%5==k]
    assert len(trial)==90
    return [terms[j] for j in p],V,ev[:,p]@V,tuple(np.array(t) for t in zip(*trial))
sets=[select(k) for k in range(5)]
err=0
for a,b,c in it.product(range(5),repeat=3):
    D=np.einsum('n,ni,nj,nk->ijk',res,*[sets[t][2] for t in (a,b,c)])
    target=np.zeros_like(D)
    if (a+b+c)%5==0: target[range(3),range(3),range(3)]=1
    err=max(err,float(abs(D-target).max()))
assert err<1e-6
def features(z,J,s,G,weights):
    f,df,R,P,L,Gi,cur=m.geom(z,J,s,G,weights)
    n=len(z)
    reps,V,_,(j,a,b,c)=sets[charge]
    sec=np.zeros((n,3,3),complex)
    for u,(i,v,w) in enumerate(reps): sec[:,i,u]=z[:,v]*z[:,w]
    raw=np.einsum('naic,ncj->naij',L,sec)
    ex1=-np.einsum('naic,ncj,nj->naij',L,f,z[:,(np.array(m.bc)+charge)%5],optimize=True)
    prod=z[:,a]*z[:,b]
    cz=z[:,c].conj()
    ds=np.einsum('na,nai->ni',z,J.conj())
    d=prod[:,:,None]*(J[:,c,:].conj()/s[:,None,None]-cz[:,:,None]*ds[:,None,:]/s[:,None,None]**2)
    ex2=np.einsum('naj,nji->naij',P[:,:,j],d,optimize=True)-np.einsum('naic,ncj,nj->naij',L,f[:,:,j],prod*cz/s[:,None],optimize=True)
    w,Q=np.linalg.eigh(Gi.conj())
    data=np.einsum('naik,nij->najk',np.concatenate([raw,ex1,ex2],axis=-1),Q*np.sqrt(w)[:,None,:],optimize=True)
    return (data/np.sqrt(s)[:,None,None,None]).reshape(n,18,99),cur
m.features=features
out=[]
for level in (8,10):
    samples=[m.samples(level,k) for k in (122,147)]
    for charge in range(5):
        mats=[m.gram(u,np.ones(6))[0] for u in samples]
        for j,name in enumerate(('FS','Omega')):
            tr,te,r=m.solve(mats[0][j],mats[1][j],96)
            V=sets[charge][1]
            for phase,G in [('train',tr),('held',te)]:
                H=V.conj().T@G@V
                assert np.linalg.eigvalsh(H).min()>0
                out.append(dict(level=level,charge=charge,measure=name,part=phase,rank=r,gram=[[str(x) for x in row] for row in H],condition=float(np.linalg.cond(H))))
        print(level,charge,r,round(out[-1]['condition'],3),flush=True)
(here/'sectors.json').write_text(json.dumps(dict(error=err,rows=out),indent=1)+'\n')
