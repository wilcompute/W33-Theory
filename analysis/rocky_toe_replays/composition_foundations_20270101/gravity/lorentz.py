"""4D Lorentzian local Cartan links and six-dimensional area transport.
Independent of cartans.py. Python, NumPy/SciPy. No repo inputs."""
import numpy as np,json,itertools as it
from scipy.linalg import expm
from scipy.optimize import root
from pathlib import Path
I=np.eye(4);eta=np.diag([-1.,1,1,1]);pairs=list(it.combinations(range(4),2))
six=[(0,1),(0,2),(0,3),(2,3),(3,1),(1,2)]
Qs=np.block([[np.zeros((3,3)),np.eye(3)],[np.eye(3),np.zeros((3,3))]])
J=Qs@np.diag([-1.,-1,-1,1,1,1])
gener=[]
for a,b in pairs:
    K=np.zeros((4,4));K[a,b]=1;K[b,a]=-eta[a,a]/eta[b,b]
    assert np.max(abs(K.T@eta+eta@K))==0
    gener.append(K)
gener=np.array(gener)
def A(v):return np.einsum('i,ijk->jk',v,gener)
def maxabs(x):return float(np.max(np.abs(x)))
def R(v):return np.array([expm(A(w)) for w in v.reshape(4,6)])
def B(E):
    M=np.zeros((24,24))
    for p,(i,j) in enumerate(pairs):
        for k,K in enumerate(gener):
            M[4*p:4*p+4,6*i+k]=K@E[:,j]
            M[4*p:4*p+4,6*j+k]=-K@E[:,i]
    return M
def area(U):
    return np.array([[U[a,i]*U[b,j]-U[a,j]*U[b,i] for i,j in six] for a,b in six])
def E(label,u):
    t,x,y,z=u
    if label=='conformal':
        return np.exp(.1*np.sin(t+x)+.08*np.cos(x+y)+.07*np.sin(y+z))*I
    if label=='shear':
        return np.array([[1+.08*np.cos(x+y),.09*np.sin(t+z),.05*np.cos(y),-.04*np.sin(x+t)],
                         [.08*np.sin(t+y),1+.07*np.cos(t+x),.06*np.sin(z),-.07*np.cos(y+t)],
                         [.05*np.cos(z+x),.04*np.sin(t+y),1+.08*np.cos(x+z),.03*np.cos(t)],
                         [.07*np.sin(y+t),-.05*np.sin(x+z),.06*np.cos(t+x),1+.09*np.cos(y+z)]])
    raise ValueError(label)
def diff(f,x,d=2e-6):return np.array([(f(x+d*I[i])-f(x-d*I[i]))/(2*d)for i in range(4)])
def lc(f,x):
    d=diff(f,x)
    return np.linalg.solve(B(f(x)),np.concatenate([d[j,:,i]-d[i,:,j] for i,j in pairs])).reshape(4,6)
def curvature(f,x):
    om=np.array([A(v) for v in lc(f,x)])
    d=diff(lambda u:np.array([A(v) for v in lc(f,u)]),x,d=1e-4)
    return np.array([d[i,j]-d[j,i]+om[i]@om[j]-om[j]@om[i] for i,j in pairs])
def residual(c,ns,r):
    return np.concatenate([c[:,i]+r[i]@ns[i][:,j]-c[:,j]-r[j]@ns[j][:,i] for i,j in pairs])
def links(f,x,h):
    c=f(x);ns=[f(x+h*I[i]) for i in range(4)]
    guess=np.linalg.solve(B(c),-residual(c,ns,[I]*4))
    p=root(lambda v:residual(c,ns,R(v)),guess,tol=1e-11)
    r=R(p.x);err=maxabs(residual(c,ns,r));assert err<5e-12,(p.message,err)
    met=max(maxabs(u.T@eta@u-eta) for u in r);assert met<1e-12
    q=max(maxabs(area(u).T@Qs@area(u)-Qs) for u in r)
    star=max(maxabs(area(u)@J-J@area(u)) for u in r)
    assert max(q,star)<1e-12
    assert min(u[0,0] for u in r)>=1-1e-12
    return r,p.x.reshape(4,6),dict(torsion=err,metric=met,six_area_pairing=q,six_Hodge_commutator=star)
def compute(f,x,h):
    cache={}
    def E0(k):return f(x+h*np.asarray(k))
    def r(k):
        k=tuple(k)
        if k not in cache:cache[k]=links(f,x+h*np.array(k),h)
        return cache[k][0]
    z=np.zeros(4,int);d=I.astype(int);W=[];Adef={}
    for i,j in pairs:
        p=r(z)[i]@r(d[i])[j];q=r(z)[j]@r(d[j])[i];W.append(p@np.linalg.inv(q))
        for k in range(4):
            if k not in [i,j]:
                Adef[i,j,k]=(p-q)@E0(d[i]+d[j])[:,k]*h
                Adef[j,i,k]=-Adef[i,j,k]
    first=[];second=[];word=[]
    for tri in it.combinations(range(4),3):
        i,j,k=tri;cyc=[(i,j,k),(j,i,k),(j,k,i),(k,j,i),(k,i,j),(i,k,j)]
        Ps={};Dis={}
        for seq in cyc:
            pos=z.copy();P=I.copy();dist=np.zeros(4)
            for a in seq:
                dist+=P@E0(pos)[:,a]*h;P=P@r(pos)[a];pos=pos+d[a]
            Ps[seq]=P;Dis[seq]=dist
        u=I.copy()
        for m,(a,b) in enumerate(zip(cyc,cyc[1:]+cyc[:1])):
            u=u@Ps[a]@np.linalg.inv(Ps[b]);delta=Dis[a]-Dis[b]
            word.append(maxabs(delta-Adef[a[0],a[1],a[2]]) if m%2==0 else maxabs(delta))
        first.append(maxabs(Adef[i,j,k]+Adef[j,k,i]+Adef[k,i,j]));second.append(maxabs(u-I))
    assert max(first+second+word)<1e-11
    W=np.array(W)
    # Lorentz metric adjoint skew part of oriented plaquette transporter.
    F=np.array([(w-eta@w.T@eta)/(2*h*h) for w in W])
    checks={k:max(t[2][k] for t in cache.values()) for k in cache[tuple(z)][2]}
    return F,dict(**checks,first=max(first),second=max(second),word=max(word),chronological_defect=max(maxabs(a) for a in Adef.values()),tested_triples=4)
def scalar(E,F):
    b=np.linalg.inv(E).T;return float(2*sum(b[:,i]@F[k]@eta@b[:,j] for k,(i,j) in enumerate(pairs)))
def main():
    assert maxabs(J@J+np.eye(6))==0 and maxabs(Qs@Qs-np.eye(6))==0
    # determinant and invertibility test for genuine indefinite spacetime coframes.
    rnd=np.random.default_rng(531);det0=float(np.linalg.det(B(I)));ds=[]
    for n in range(48):
        c=I+.15*rnd.normal(size=(4,4));det=float(np.linalg.det(c))
        if det>.1:ds.append(abs(np.linalg.det(B(c))-det0*det**6)/abs(np.linalg.det(B(c))))
    assert max(ds)<2e-11
    rows=[]
    for label in ['conformal','shear']:
        f=lambda u:E(label,u)
        for x in [np.array([.21,.42,.63,.84]),np.array([1.13,.5,.94,1.7])]:
            ref=curvature(f,x)
            for h in [.2,.1,.05,.025]:
                F,s=compute(f,x,h)
                rows.append(dict(profile=label,point=x.tolist(),h=h,curvature_error=maxabs(F-ref),scalar_error=abs(scalar(f(x),F)-scalar(f(x),ref)),**s))
    keys=['torsion','metric','six_area_pairing','six_Hodge_commutator','first','second','word','chronological_defect']
    for st in range(0,len(rows),4):assert rows[st+3]['curvature_error']<.3*rows[st]['curvature_error']
    out=dict(linear_flat_determinant=det0,coframes_checked=len(ds),det_formula_residual=max(ds),six_signature=np.linalg.eigvalsh(Qs).tolist(),six_Hodge_square=maxabs(J@J+np.eye(6)),refinement=rows,maximum={k:max(r[k] for r in rows) for k in keys})
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print({k:v for k,v in out.items() if k!='refinement'})
if __name__=='__main__':main()
