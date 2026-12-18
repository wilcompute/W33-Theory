"""Evaluate matched jets, sections, and smooth transgression on the Tian-Yau patch."""
import numpy as np,json
from pathlib import Path
from toe_20261211_tianyau_exact_cyclotomic_yoneda import pts,xpol,mons,jetbasis,K,pencils,mm,ar,rank,zz
import sympy as sp
def get(f):return json.loads(Path(__file__).with_name('toe_'+f+'.json').read_text())
pair=get('20261217_arrow_pair')
def read(a):return np.array([[K.from_sympy(sp.sympify(x)) for x in r] for r in a],dtype=object)
def cv(a):return np.vectorize(lambda x:complex(K.to_sympy(x).evalf()))(a)
J=read(pair['frame'])
beta=read(pair['beta'])
alpha=ar(np.arange(1,9))[:,None]
jac=zz((2,16))
for i,V in enumerate(pencils[0,0]):
    v=mm(J.T,V)
    jac[i,:8]=mm(v,beta)[:,0]
    jac[i,8:]=mm(alpha.T,v)[0]
assert rank(jac)==2
hess=zz((18,18))
hess[16:,:16]=jac
hess[:16,16:]=jac.T
assert rank(hess)==4
print('cubic Hessian rank',rank(hess),flush=True)
jet=cv(read(pair['lift'])).reshape(4,6,6)
syzygy=cv(read(get('20261217_jet_primitive')['syzygies']))@np.arange(1,7)
P=cv(xpol)
centers=cv(np.array(pts,dtype=object))[:,1:]
eta=get('20261217_arrow_forms')['terms']
hom=get('20261218_smooth_lift')
def pack(T):
    I,e,v=zip(*T)
    return np.array(I),np.array(e),np.array([[float(sp.Rational(x)) for x in c] for c in v])@np.arange(1,9)
eta=pack(eta)
psi=[pack(H['psi']) for H in hom]
def poly(u,d):return np.prod(np.r_[1,u]**np.array(mons(d)),axis=1)
def values(u,y):
    x=P@poly(u,3)
    z=np.r_[x,y]
    rho=abs(y)**16
    rho/=rho.sum()
    dr=8*(np.eye(4)-rho[None,:])/y.conj()[None,:]*rho[:,None]
    def eval0(T):
        I,e,c=T
        return I,c*np.prod(z**e,axis=1)
    I,c=eval0(eta)
    a=c@(rho[I[:,0],None]*dr[I[:,1]]-rho[I[:,1],None]*dr[I[:,0]])
    r=np.linalg.norm(u-centers,axis=1)
    m=r.argmin()
    d=u-centers[m]
    t=(r[m]-.2)/.25
    chi=1/(1+np.exp(1/(1-t)-1/t))
    grad=-chi*(1-chi)*(1/(1-t)**2+1/t**2)*d/(.5*r[m])
    J=jet[:,m,:]@np.array([d[0]**i*d[1]**j for i,j in jetbasis(3)])
    phi=0
    for j,T in enumerate(psi):
        I,c=eval0(T)
        phi+=J[j]*(c@rho[I[:,0]])
    p=syzygy.reshape(4,-1)@poly(u,12)
    assert abs(p@((x*np.arange(1,5))[[0,1,3,2]]))<1e-6*max(1,np.linalg.norm(p)*np.linalg.norm(x))
    return np.r_[np.zeros(2),a],np.r_[grad*(J@y),np.zeros(4)],np.r_[grad*phi,np.zeros(4)]
rng=np.random.default_rng(190)
res=[]
for center in centers:
    for _ in range(5):
        d=rng.normal(size=2)+1j*rng.normal(size=2)
        u=center+.33*d/np.linalg.norm(d)
        x=P@poly(u,3)
        r=(x*np.arange(1,5))[[0,1,3,2]]
        _,_,W=np.linalg.svd(r[None,:])
        v,w=W.conj().T[:,1:3].T
        t=np.roots([sum(w**3),3*sum(w*w*v),3*sum(v*v*w),sum(v**3)])[0]
        y=v+t*w
        y/=np.linalg.norm(y)
        a,b,c=values(u,y)
        L=np.zeros((3,6),complex)
        L[0,2:]=3*y*y
        L[1,2:]=r
        L[2,2:]=y.conj()
        for j,e in enumerate(np.eye(2)*1e-5):
            L[1,j]=(((P@(poly(u+e,3)-poly(u-e,3)))*np.arange(1,5))[[0,1,3,2]]@y)/2e-5
        V=np.linalg.svd(L)[2].conj().T[:,3:]
        # Verify transgression separately via cochain identities. Sample smooth factors.
        res.append([np.linalg.norm(V.conj().T@x) for x in (a,b,c)])
assert np.isfinite(res).all()
print(np.median(res,axis=0))
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(samples=res,jacobian_rank=2,hessian_rank=4),indent=2)+'\n')
