"""Canonical scalar and embedded normal lapse update on a shared midpoint geometry."""
import json
import numpy as np
from scipy.sparse import diags, bmat, eye
from scipy.sparse.linalg import spsolve
import embedding as G

def system(X,D,w,F,m,metric_blind=False):
    _,g,_=G.normal(X,D)
    g0=np.linalg.inv(g); a=np.sqrt(np.linalg.det(g))
    if metric_blind:g0[:]=np.eye(2);a[:]=1
    A=diags(F/a)
    H=sum(D[i].T@diags(w*a*F*g0[:,i,j])@D[j] for i in range(2) for j in range(2))+diags(w*a*F*m*m)
    C=-diags(1/w)@H
    return bmat([[None,A],[C,None]],format='csr')

def step(X,z,D,w,F,m,dt,blind=False):
    Xnew=G.midpoint(X,F,dt,D)
    K=system((X+Xnew)/2,D,w,F,m,blind)
    I=eye(K.shape[0],format='csr')
    return Xnew,spsolve(I-dt*K/2,(I+dt*K/2)@z)

def loop(X,z,D,w,N,M,m,e,blind=False):
    for F,dt in ((M,e),(N,e),(M,-e),(N,-e)):
        X,z=step(X,z,D,w,F,m,dt,blind)
    return X,z

def run(L,s):
    P,D,T,_=G.mesh(L)
    x,y=P.T; X=np.c_[np.zeros(len(x)),s*x,y/s] if s else G.field(P)[0]
    u=np.sin(2*np.pi*x)*np.sin(2*np.pi*y)*(x*(1-x)*y*(1-y))**2
    Fw=np.zeros(len(x))
    for tri in T:
        V=P[tri]
        Fw[tri]+=abs(np.linalg.det(V[1:]-V[0]))/6
    # Lapses quadratic or affine, with analytic bracket for held-out physical targets.
    N=.85+.35*x; M=1.2-.2*x+.4*y
    E,g,normal=G.normal(X,D)
    invg=np.linalg.inv(g); a=np.sqrt(np.linalg.det(g)); n=len(x)
    b=G.predictions(X,D,N,M)[0]
    beta=np.einsum('nij,nj->ni',invg,np.einsum('nij,nj->ni',E*G.ETA,b))
    def grad(phi):return np.c_[D[0]@phi,D[1]@phi]
    momentum=.3*u
    zz=np.r_[u,momentum]
    target=np.sum(beta*grad(u),axis=1)
    Kn=system(X,D,Fw,N,1);Km=system(X,D,Fw,M,1)
    def area_log(F):
        dE=np.stack([d@(F[:,None]*normal) for d in D],axis=1)
        return np.einsum('nij,nik,njk->n',invg,dE,E*G.ETA)
    mixed=momentum/a*(M*area_log(N)-N*area_log(M))
    exact=(Kn@(Km@zz)-Km@(Kn@zz))[:n]+mixed
    cut=(x>.18)&(x<.82)&(y>.18)&(y<.82)
    rms=lambda a:float(np.sqrt(np.sum(Fw[cut]*a[cut]**2)/sum(Fw[cut])))
    norm=rms(target)
    bk=step(*step(X,zz,D,Fw,N,1,.001),D,Fw,N,1,-.001)
    reverse=max(np.max(np.abs(bk[0]-X)),np.max(np.abs(bk[1]-zz)))
    out=dict(L=L, stretch=s, predicted_RMS=norm, relative_bracket_error=rms(exact-target)/norm, reversibility_inf=reverse,mixed_geometry_RMS=rms(mixed))
    for blind,label in [(False,'metric'),(True,'blind')]:
        data=[]
        for e in (.004,.002,.001):
            X1,z1=loop(X,zz,D,Fw,N,M,1,e,blind)
            X2,z2=loop(X1,z1,D,Fw,N,M,1,-e,blind)
            drift=(z2[:n]-u)/(2*e*e)
            data.append(dict(step=e,vs_geometry=rms(drift-target)/norm,vs_scalar_algebra=rms(drift-exact)/norm))
        out[label]=data
    # Ultralo cal mass contribution cancels in the equal-slice field commutator.
    massbr=[]
    for mass in [.5,4]:
        Kn=system(X,D,Fw,N,mass);Km=system(X,D,Fw,M,mass)
        massbr.append((Kn@(Km@zz)-Km@(Kn@zz))[:n])
    out['mass_change_bracket_inf']=float(max(abs(massbr[1]-massbr[0])))
    return out

if __name__=='__main__':
    print(json.dumps([run(L,s) for L in (8,16,32) for s in (1.,2.,0.)],indent=2))
