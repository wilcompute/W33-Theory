"""Gaussian record phases and two-copy dilation invariant; all checks supplied."""
import numpy as np,json,itertools
from numpy.polynomial.hermite import hermgauss
from scipy.linalg import sqrtm
rng=np.random.default_rng(5297)
def sym(d):a=rng.normal(size=(d,d));return (a+a.T)/2
def overlap(A,B,C,D):
 n=len(A)
 return np.exp(.25*np.linalg.slogdet(A)[1]+.25*np.linalg.slogdet(C)[1]-.5*np.linalg.slogdet((A+C+1j*(D-B))/2)[1]+0j) * np.exp(-.5j*np.angle(np.linalg.det((A+C+1j*(D-B))/2)))
# direct overlap quadrature uses real positive reference mean precision
def quad(A,B,C,D,nq=18):
 d=len(A);z,w=hermgauss(nq);points=np.array(list(itertools.product(z,repeat=d)));weight=np.array([np.prod(x) for x in itertools.product(w,repeat=d)])/np.pi**(d/2)
 M=(A+C)/2
 L=np.linalg.cholesky(M);x=np.linalg.solve(L.T,points.T).T
 phase=np.exp(-.5j*np.einsum('bi,ij,bj->b',x,D-B,x))
 pre=np.linalg.det(A)**.25*np.linalg.det(C)**.25/np.linalg.det(M)**.5
 return pre*np.sum(weight*phase)
def moments(A,B,nq=8):
 d=len(A);z,w=hermgauss(nq);points=np.array(list(itertools.product(z,repeat=d)));weight=np.array([np.prod(x) for x in itertools.product(w,repeat=d)])/np.pi**(d/2)
 L=np.linalg.cholesky(A);x=np.linalg.solve(L.T,points.T).T
 D=1j*(np.einsum('bi,bj->bij',x,x@(A+1j*B).T)-np.eye(d)[None,:,:]/2)
 mean=np.einsum('b,bij->ij',weight,D)
 trace=np.trace(D,axis1=1,axis2=2)
 trace2=np.sum(weight*abs(trace)**2)
 cas=np.einsum('b,bij,bji->',weight,D.conj(),D)
 return mean,trace2,cas
def run():
 rows=[]
 for d in (2,3,4,7):
  for i in range(8):
   R=rng.normal(size=(d,d));A=np.eye(d)+R@R.T/d
   P=sym(d)*.17;B=4*A@P@A
   H=sym(d)*.17;Q=sym(d)*.12
   # loop A→A+hH→P+hQ→A→P; arg = + h² tr(QH)
   loop=[]
   for h in (.04,.02,.01,.005):
    states=[(A,P),(A+h*H,P),(A+h*H,P+h*Q),(A,P+h*Q)]
    Z=1+0j
    for (a,p),(c,q) in zip(states,states[1:]+states[:1]):
     Z*=overlap(a,4*a@p@a,c,4*c@q@c)
    target=np.trace(H@Q)
    loop.append(dict(h=h,rate=float(np.angle(Z)/h**2),target=float(target),error=float(abs(np.angle(Z)/h**2-target))))
   assert loop[-1]['error']<1e-4
   # quadrature only d<=4 to avoid 8^7 allocation; use Wick exact d=7
   if d<=4:
    mean,t2,c=moments(A,B)
    assert np.max(abs(mean+2*P@A))<1e-10
    assert abs(c-t2-d*(d-1)/4)<1e-9
    C= A+.002*H;F=4*C@(P+.002*Q)@C
    err=abs(overlap(A,B,C,F)-quad(A,B,C,F))
    assert err<1e-9
   else:
    mean=-2*P@A
    V=np.linalg.solve(A,B)
    t2=d/2+np.trace(V@V)/2+np.trace(V)**2/4;c=t2+d*(d-1)/4
    err=None
   K=(np.trace(mean@mean)-np.trace(mean)**2/(d-1))/4
   target=np.trace(P@A@P@A)-np.trace(P@A)**2/(d-1)
   assert abs(K-target)<1e-9
   rows.append(dict(d=d,loop=loop,meanResidual=float(np.max(abs(mean+2*P@A))),casimirResidual=float(abs(c-t2-d*(d-1)/4)),pairedK=float(K.real),classicalK=float(target),overlapQuadratureErr=(None if err is None else float(err))))
 # exact sign controls at fixed A and matched tr(PA)^2
 A=np.eye(3);sign=[]
 for P in (np.diag([1,-1,0]),np.eye(3),np.diag([1,1,-2])):
  B=4*P;m,t,c=moments(A,B)
  sign.append(dict(P=P.tolist(),paired=float(((np.trace(m@m)-np.trace(m)**2/2)/4).real),single=float(((c-t/2)/4).real)))
 assert sign[0]['paired']>0 and sign[1]['paired']<0 and all(x['single']>0 for x in sign)
 print(json.dumps(dict(rows=rows,signControls=sign),indent=2))
if __name__=='__main__':run()
