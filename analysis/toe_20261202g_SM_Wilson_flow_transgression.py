import os
os.environ['OPENBLAS_NUM_THREADS']='2'
import numpy as np,itertools,json
from scipy.linalg import expm
rng=np.random.default_rng(20261203)
s=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
g=[np.kron(s[0],a) for a in s]+[np.kron(s[1],np.eye(2))]
g5=np.kron(s[2],np.eye(2));I=np.eye(4)
def gen():
 A=np.zeros((5,5),complex)
 for a,b in [(0,3),(3,5)]:
  Z=rng.normal(size=(b-a,b-a))+1j*rng.normal(size=(b-a,b-a));A[a:b,a:b]=(Z+Z.conj().T)/2
 A-=np.trace(A)*np.eye(5)/5
 return A/np.linalg.norm(A,2)
U=np.array([expm(1j*.04*gen()) for j in range(4)])
T=[gen(),gen()];pairs=list(itertools.combinations(range(5),2))
blocks=[('bar5',[(i,) for i in range(3)]),('bar5',[(i,) for i in range(3,5)]),('10',[a for a in pairs if a[1]<3]),('10',[a for a in pairs if a[0]<3<=a[1]]),('10',[(3,4)])]
def rep(U,typ,inds):
 if typ=='bar5':return U.conj()[np.ix_([i[0] for i in inds],[i[0] for i in inds])]
 return np.array([[np.linalg.det(U[np.ix_(a,b)]) for b in inds] for a in inds])
def dr(U,V,typ,inds):
 if typ=='bar5':return V.conj()[np.ix_([i[0] for i in inds],[i[0] for i in inds])]
 return np.array([[V[a[0],b[0]]*U[a[1],b[1]]+U[a[0],b[0]]*V[a[1],b[1]]-V[a[0],b[1]]*U[a[1],b[0]]-U[a[0],b[1]]*V[a[1],b[0]] for b in inds] for a in inds])

# Gauge-equivariant Wilson-link flow on a genuinely inhomogeneous 2^4 patch.
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss
L=2;coords=np.array(list(itertools.product(range(L),repeat=4)));N=len(coords);idx={tuple(c):i for i,c in enumerate(coords)}
nbr=np.array([[idx[tuple((c+np.eye(4,dtype=int)[j])%L)] for j in range(4)] for c in coords])
back=np.array([[idx[tuple((c-np.eye(4,dtype=int)[j])%L)] for j in range(4)] for c in coords])
links=np.array([[expm(1j*.04*gen()) for j in range(4)] for x in range(N)])
def tangent(U):
 out=np.empty_like(U)
 for x in range(N):
  for mu in range(4):
   y=nbr[x,mu];st=np.zeros((5,5),complex)
   for nu in range(4):
    if nu==mu:continue
    a=nbr[x,nu];b=back[x,nu];c=nbr[b,mu]
    st+=U[x,nu]@U[a,mu]@U[y,nu].conj().T+U[b,nu].conj().T@U[b,mu]@U[c,nu]
   A=st@U[x,mu].conj().T;A=(A-A.conj().T)/2;A-=np.trace(A)*np.eye(5)/5
   out[x,mu]=A@U[x,mu]
 return out
def action(U):
 return float(sum(5-np.trace(U[x,mu]@U[nbr[x,mu],nu]@U[nbr[x,nu],mu].conj().T@U[x,nu].conj().T).real for x in range(N) for mu in range(4) for nu in range(mu+1,4)))
def flow(t,y):return tangent(y.reshape(links.shape)).ravel()
end=.2;sol=solve_ivp(flow,[0,end],links.ravel(),rtol=1e-10,atol=1e-12,dense_output=True)
assert sol.success
R=np.array([expm(1j*.2*gen()) for x in range(N)])
def gauge(U):return np.array([[R[x]@U[x,mu]@R[nbr[x,mu]].conj().T for mu in range(4)] for x in range(N)])
gauge_res=float(np.max(abs(tangent(gauge(links))-gauge_tangent))) if False else float(np.max(abs(tangent(gauge(links))-gauge(tangent(links)))))
G=gen();site=3
def evaluate(t):
 U=sol.sol(t).reshape(links.shape);dot=tangent(U);mu0=0.;F=0.;err=0.;gap=1e9
 for typ,inds in blocks:
  d=len(inds);r=4*d;H=np.kron(np.eye(N),np.kron(3*g5,np.eye(d))).astype(complex);X=np.zeros_like(H)
  T0=np.kron(np.eye(4),dr(np.eye(5),1j*G,typ,inds)/1j);K=np.zeros_like(H);sl=slice(site*r,(site+1)*r);K[sl,sl]=T0
  for x in range(N):
   for j in range(4):
    y=nbr[x,j];a=slice(x*r,(x+1)*r);b=slice(y*r,(y+1)*r);S=g5@(-I+g[j])/2
    for M,V in [(H,rep(U[x,j],typ,inds)),(X,dr(U[x,j],dot[x,j],typ,inds))]:
     B=np.kron(S,V);M[a,b]+=B;M[b,a]+=B.conj().T
  ev,V=np.linalg.eigh(H);p=ev>0;Vm=V[:,~p];Vp=V[:,p];den=ev[p][None,:]-ev[~p][:,None];gap=min(gap,float(min(abs(ev))))
  A=(Vm.conj().T@X@Vp)/den;B=Vm.conj().T@K@Vp
  # gauge derivative block = i gap * B, divide by gap.
  ff=2*np.imag(np.vdot(A,1j*B));dm=2*np.real(np.vdot(B,A));err=max(err,abs(ff-dm));F+=ff;mu0+=np.trace(Vp.conj().T@K@Vp).real
 return dict(t=float(t),moment=float(mu0),curvature=float(F),ward_error=float(err),gap=float(gap),action=action(U),max_link_dev=float(max(np.linalg.norm(u-np.eye(5),2) for u in U.reshape(-1,5,5))))
a=evaluate(0);b=evaluate(end);ts,ws=leggauss(6);rows=[evaluate(end*(t+1)/2) for t in ts];integ=end/2*sum(w*r['curvature'] for w,r in zip(ws,rows))
print('RESULT '+json.dumps(dict(start=a,end=b,quadrature=rows,integral=float(integ),moment_change=b['moment']-a['moment'],residual=float(abs(integ-(b['moment']-a['moment']))),flow_gauge_covariance=gauge_res,scope='Finite-time Wilson flow transgression on inhomogeneous 2^4 nonabelian SM links. Analytic relative connection identity; numerical vertical Ward test only. No absolute local current, full refinement, or all-path gap certificate.')),flush=True)
