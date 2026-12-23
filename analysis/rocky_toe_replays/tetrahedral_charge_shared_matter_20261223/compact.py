import itertools,math,json
from fractions import Fraction
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh

def cycle_coeff(L):
 N=1<<L
 F=[Fraction(0) for _ in range(N)];F[0]=Fraction(1)
 for S in range(1,N-1):
  boundary=sum(((S>>i)&1)!=((S>>((i+1)%L))&1) for i in range(L))
  F[S]=sum(F[S^(1<<i)] for i in range(L) if S>>i&1)/boundary
 coeff=sum(F[(N-1)^(1<<i)] for i in range(L))
 assert coeff==Fraction(math.comb(2*L-2,L-1),2**(L-1))
 return str(coeff)
def min_period(m):
 for L in range(1,10*m+1):
  vs=[]
  for x,y in itertools.product(range(-L,L+1),repeat=2):
   r=L-abs(x)-abs(y)
   if r<0:continue
   for z in set([-r,r]):
    if y%m==z%m==0 and (x+2*y+4*z)%(15*m)==0:vs.append((x,y,z))
  if vs:return [L,sorted(vs)]
def ring_ed(L,t,phi,cap=2,M=1.0):
 states=[s for s in itertools.product(range(-cap,cap+1),repeat=L) if sum(s)==0];idx={s:i for i,s in enumerate(states)}
 vals=[];rows=[];cols=[]
 for k,s in enumerate(states):
  rows.append(k);cols.append(k);vals.append(M*sum(x*x for x in s))
  for i in range(L):
   j=(i+1)%L
   # one cumulative flux on the wrap edge
   for sig in (-1,1):
    r=list(s);r[i]-=sig;r[j]+=sig
    if tuple(r) not in idx:continue
    rows.append(idx[tuple(r)]);cols.append(k);vals.append(-t*np.exp(1j*sig*phi*(i==L-1)))
 H=coo_matrix((np.array(vals), (rows,cols)),shape=(len(states),len(states))).tocsr()
 assert np.max(np.abs((H-H.getH()).data),initial=0)<1e-12
 ev,vec=eigsh(H,k=2,which='SA',v0=np.ones(len(states)),tol=1e-11)
 order=np.argsort(ev);ev=ev[order];g=vec[:,order[0]]
 number=sum(abs(g[k])**2*sum(x*x for x in s) for k,s in enumerate(states))
 return float(ev[0]),float(ev[1]-ev[0]),float(number),len(states)
def ward(m):
 V=15*m**3;periods=(15*m,m,m);sites=list(itertools.product(*map(range,periods)));idx={x:i for i,x in enumerate(sites)}
 dirs=((1,0,0),(2,1,0),(4,0,1));D=np.zeros((V,3*V),dtype=int)
 for i,x in enumerate(sites):
  for j,d in enumerate(dirs):
   y=tuple((a+b)%p for a,b,p in zip(x,d,periods));D[i,3*i+j]=-1;D[idx[y],3*i+j]=1
 assert not np.any(np.sum(D,axis=0))
 # all oriented one-pair Lehmann matrix elements at leading order
 S=np.concatenate([D,-D],axis=1);L=D@D.T
 assert np.array_equal(S@S.T,2*L)
 delta=2.;t=.05;omega=.7;f=4*t*t/(delta*(delta*delta-omega*omega))
 chi=f*L;K=-f*omega**2*np.eye(3*V)
 r=np.max(abs(D@K@D.T+omega**2*chi))
 # vacuum pair probability coefficient and charge number susceptibility
 return dict(m=m,V=V,edges=3*V,ward_residual=float(r),fidelity_loss_coefficient=2*3*V/delta**2,charge_variance_density_coefficient=4*3/delta**2,min_period=min_period(m))

def exact_ward_ring(t,omega=.7):
 L=4;cap=2;states=[s for s in itertools.product(range(-cap,cap+1),repeat=L) if sum(s)==0];idx={s:i for i,s in enumerate(states)}
 N=len(states);H=np.diag([sum(z*z for z in s) for s in states]).astype(complex);J=np.zeros_like(H);Diam=np.zeros_like(H)
 a=np.array([1,-1,1,-1])/2
 for k,s in enumerate(states):
  for i in range(L):
   j=(i+1)%L;g=a[j]-a[i]
   for sig in (-1,1):
    r=list(s);r[i]-=sig;r[j]+=sig
    if tuple(r) not in idx:continue
    l=idx[tuple(r)]
    H[l,k]+=-t;J[l,k]+=-1j*t*sig*g;Diam[l,k]+=t*g*g
 ev,U=np.linalg.eigh(H);ground=U[:,0];gap=ev[1:]-ev[0]
 rho=np.array([np.dot(a,s) for s in states]);dr=U[:,1:].conj().T@(rho*ground);jr=U[:,1:].conj().T@J@ground
 chi=float(np.sum(2*gap*abs(dr)**2/(gap**2-omega**2)))
 diam=float(np.vdot(ground,Diam@ground).real);K=diam-float(np.sum(2*gap*abs(jr)**2/(gap**2-omega**2)))
 ward=abs(K+omega**2*chi);assert ward<1e-12
 pred=4*t*t/(2*(4-omega**2))*L
 return dict(t=t,omega=omega,chi=chi,leading=pred,ratio=chi/pred,spatial_kernel=K,ward_residual=ward,transition_residual=float(np.max(abs(abs(jr)-gap*abs(dr)))))

def main():
 cycles=[dict(L=L,C=cycle_coeff(L)) for L in range(3,13)]
 tests=[]
 for L in [3,4,6]:
  for t in [.025,.05,.10]:
   e0,g,n,N=ring_ed(L,t,0);epi,_,_,_=ring_ed(L,t,np.pi)
   C=Fraction(cycle_coeff(L));pred=4*float(C)*t**L
   tests.append(dict(L=L,t=t,states=N,flux_energy=epi-e0,pred=pred,ratio=(epi-e0)/pred,gap=g,charge_variance=n,variance_leading=L*t*t))
 print(json.dumps(dict(cycles=cycles,ring_ED=tests,exact_ward_ring=[exact_ward_ring(t) for t in [.025,.05,.10]],native=[ward(m) for m in [1,2,3]],sample_polarization=dict(delta=2,t=.05,omega=.7,chi_coeff=4*.05**2/(2*(4-.7**2)),Kmag=5*.05**4)),indent=2))
if __name__=='__main__':main()
