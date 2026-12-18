"""Nonsplit diagonal mean-curvature Galerkin test with measured sources."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from toe_20261218_flag_sources import inverse,dagger,read
from pathlib import Path
import numpy as np,json
from scipy.optimize import brentq
data=np.load(Path(__file__).with_name('toe_20261218_flag_sources.npz'))
g,x,y,U,V,val=[data[k] for k in ('g','x','y','U','V','val')]
n=len(x)
inv=np.linalg.inv(g)
vol=np.linalg.det(g).real
vol/=vol.sum()
T,dT,_=inverse(x,U)
T2=(abs(T)**2).sum(1)
Z=np.concatenate([np.zeros((n,1,3)),dT],axis=1)
p=(dagger(Z)@T[:,:,None])
h=dagger(Z)@Z/T2[:,None,None]-p@dagger(p)/(T2**2)[:,None,None]
G=dagger(U)@U
d12=3*G-2*dagger(V)@V
d23=3*(G-h)+dagger(V)@V
curv=np.stack([2*d12+d23,d23-d12,-d12-2*d23],axis=1)/3
def lap(f):return np.einsum('nij,nkji->nk',inv,f).real
source=lap(curv)
tr=np.arange(n)<3*n//4
te=~tr
def mean(A,t=tr):return np.average(A[t],axis=0,weights=vol[t])
slopes=np.array(read('20261217_chamber_charges')['geometry']['slopes'])
mu=slopes/np.prod([1.0])
# Determine volume using exact intersection numbers from chamber_charges.
c=np.array(read('20261217_chamber_charges')['geometry']['chamber'])
G0=np.array([[-3,3,3],[3,-2,-1],[3,-1,-2]])
H=-np.ones(3)
volume=((c[:3]@G0@c[:3])*(H@G0@c[3:])+(c[3:]@G0@c[3:])*(H@G0@c[:3]))/6
mu=slopes/volume
print('means',mean(source),mu,'support',np.sum(val>1e-20,axis=0))
Y=[];F=[]
for a,b in [(x,U),(y,V)]:
    for j in range(3):
        q=abs(a[:,j])**2
        Y.append(q)
        F.append(b[:,j,:,None].conj()*b[:,j,None,:]-q[:,None,None]*(dagger(b)@b))
M=np.stack(Y,axis=1)
M-=mean(M)
L=lap(np.stack(F,axis=1))
# Moment projection, recenter differential terms to enforce topological integrals.
L-=mean(L)
f=source-mean(source)+mu
charge=np.array([[1,-1,0],[0,1,-1],[1,0,-1]])
def calc(c):
    u=M@c
    E=np.exp(u@charge.T)*val
    a,b,h=mean(E)
    A,B=-mu[0],mu[2]
    # solve a*r+h*r*s=A, b*s+h*r*s=B
    r=brentq(lambda r:a*r+h*r*B/(b+h*r)-A,0,A/a*1.01,xtol=1e-30)
    s=B/(b+h*r)
    e=E*[r,s,r*s]
    return f-L@c+e@charge,e,[r,s,r*s]
def report(c):
    y,e,k=calc(c)
    moments=mean(M[:,:,None]*y[:,None,:])
    return dict(train=mean(e).tolist(),test=mean(e,te).tolist(),scale=k,integral=mean(y).tolist(),
        rms=np.sqrt(mean(y*y,te)).tolist(),weak=float(np.linalg.norm(moments)),
        neff=((vol[:,None]*e).sum(0)**2/((vol[:,None]*e)**2).sum(0)).tolist())
c=np.zeros((6,3))
A=mean(M[:,:,None]*L[:,None,:])
hist=[report(c)]
for step in range(6):
    R,e,k=calc(c)
    c+=.8*np.linalg.solve(A,mean(M[:,:,None]*R[:,None,:]))
    c-=c.mean(1,keepdims=True)
    hist.append(report(c))
print(hist[-1])
assert hist[-1]['weak']<hist[0]['weak'] and np.max(abs(mean(calc(c)[0])))<1e-7
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(volume=volume,mu=mu.tolist(),coeff=c.tolist(),history=hist),indent=2)+'\n')
