# Raw Python replay. Run OPENBLAS_NUM_THREADS=2 python replay.py.
# Upstream repo refs: analysis/w33_pass11970_native_wilson_dirac.py,
# analysis/w33_pass11977_native_overlap.py, analysis/toe_20261201_native_full4d_flux.py,
# analysis/w33_20261010_toe38_local_maxwell_2complex.py,
# data/w33_pass11956_local_electric_metric.json (harmonic basis embedded below).
# Coordinate orientation is dtheta_z ^ dtheta_time, occupied negative kernel eigenstates.
DATA="{\"harmonic_period_basis\":[[\"-3/160\",\"-3/160\",\"1/160\"],[\"9/160\",\"-3/160\",\"-3/160\"],[\"-3/160\",\"9/160\",\"1/160\"],[\"-3/160\",\"-3/160\",\"1/160\"],[\"1/160\",\"-3/160\",\"-3/160\"],[\"1/160\",\"1/160\",\"-3/160\"],[\"-3/160\",\"1/160\",\"-3/160\"],[\"1/160\",\"1/160\",\"9/160\"],[\"1/160\",\"1/160\",\"-3/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"-3/160\",\"-3/160\",\"1/160\"],[\"-3/160\",\"1/160\",\"1/160\"],[\"1/160\",\"-3/160\",\"1/160\"],[\"1/160\",\"1/160\",\"-3/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"1/160\",\"-3/160\",\"1/160\"],[\"1/160\",\"1/160\",\"-3/160\"],[\"-3/160\",\"1/160\",\"1/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"-3/160\",\"1/160\",\"-3/160\"],[\"1/160\",\"-3/160\",\"1/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"1/160\",\"1/160\",\"-3/160\"],[\"1/160\",\"-3/160\",\"-3/160\"],[\"-3/160\",\"1/160\",\"-3/160\"],[\"1/160\",\"1/160\",\"9/160\"],[\"-3/160\",\"9/160\",\"1/160\"],[\"9/160\",\"9/160\",\"1/160\"],[\"-3/160\",\"9/160\",\"-3/160\"],[\"-3/160\",\"-27/160\",\"1/160\"],[\"-3/160\",\"-3/160\",\"-3/160\"],[\"9/160\",\"-3/160\",\"1/160\"],[\"-3/160\",\"-3/160\",\"1/160\"],[\"-3/160\",\"9/160\",\"1/160\"],[\"9/160\",\"-3/160\",\"-3/160\"],[\"-27/160\",\"-3/160\",\"-3/160\"],[\"9/160\",\"-3/160\",\"-3/160\"],[\"9/160\",\"9/160\",\"9/160\"],[\"1/160\",\"-3/160\",\"1/160\"],[\"1/160\",\"1/160\",\"-3/160\"],[\"-3/160\",\"1/160\",\"1/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"-3/160\",\"1/160\",\"1/160\"],[\"1/160\",\"-3/160\",\"-3/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"1/160\",\"1/160\",\"9/160\"],[\"1/160\",\"1/160\",\"-27/160\"],[\"1/160\",\"1/160\",\"9/160\"],[\"-3/160\",\"-3/160\",\"9/160\"],[\"9/160\",\"1/160\",\"-3/160\"],[\"-3/160\",\"1/160\",\"1/160\"],[\"-3/160\",\"1/160\",\"1/160\"],[\"-3/160\",\"-3/160\",\"1/160\"],[\"-27/160\",\"1/160\",\"-3/160\"],[\"-27/160\",\"-3/160\",\"1/160\"],[\"-27/160\",\"1/160\",\"1/160\"],[\"81/160\",\"1/160\",\"1/160\"],[\"9/160\",\"1/160\",\"9/160\"],[\"-3/160\",\"1/160\",\"9/160\"],[\"-3/160\",\"-3/160\",\"9/160\"],[\"-3/160\",\"1/160\",\"-27/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"1/160\",\"-3/160\",\"1/160\"],[\"-3/160\",\"1/160\",\"1/160\"],[\"1/160\",\"1/160\",\"-3/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"-3/160\",\"1/160\",\"1/160\"],[\"1/160\",\"-3/160\",\"-3/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"1/160\",\"-3/160\",\"-3/160\"],[\"1/160\",\"1/160\",\"9/160\"],[\"1/160\",\"1/160\",\"-3/160\"],[\"-3/160\",\"1/160\",\"-3/160\"],[\"1/160\",\"-3/160\",\"1/160\"],[\"-3/160\",\"-3/160\",\"-3/160\"],[\"1/160\",\"9/160\",\"1/160\"],[\"1/160\",\"-3/160\",\"1/160\"],[\"1/160\",\"9/160\",\"1/160\"],[\"1/160\",\"9/160\",\"1/160\"],[\"1/160\",\"-27/160\",\"1/160\"],[\"-3/160\",\"9/160\",\"-3/160\"],[\"1/160\",\"-3/160\",\"-3/160\"],[\"1/160\",\"-3/160\",\"-3/160\"],[\"-3/160\",\"9/160\",\"9/160\"],[\"1/160\",\"-3/160\",\"-3/160\"],[\"1/160\",\"9/160\",\"1/160\"],[\"-3/160\",\"-3/160\",\"1/160\"],[\"1/160\",\"-3/160\",\"1/160\"],[\"1/160\",\"-3/160\",\"-3/160\"],[\"1/160\",\"-27/160\",\"-3/160\"],[\"1/160\",\"81/160\",\"-3/160\"],[\"1/160\",\"-27/160\",\"-3/160\"],[\"-3/160\",\"-27/160\",\"9/160\"],[\"1/160\",\"9/160\",\"1/160\"],[\"-3/160\",\"-3/160\",\"1/160\"],[\"1/160\",\"-3/160\",\"1/160\"],[\"1/160\",\"-3/160\",\"-3/160\"],[\"9/160\",\"1/160\",\"1/160\"],[\"9/160\",\"1/160\",\"1/160\"],[\"-27/160\",\"1/160\",\"1/160\"],[\"9/160\",\"-3/160\",\"-3/160\"],[\"-3/160\",\"1/160\",\"-3/160\"],[\"-3/160\",\"1/160\",\"9/160\"],[\"9/160\",\"-3/160\",\"-3/160\"],[\"-3/160\",\"1/160\",\"-3/160\"],[\"-3/160\",\"1/160\",\"-3/160\"],[\"-3/160\",\"-3/160\",\"1/160\"],[\"9/160\",\"1/160\",\"1/160\"],[\"-3/160\",\"1/160\",\"1/160\"],[\"-3/160\",\"1/160\",\"1/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"1/160\",\"-3/160\",\"-3/160\"],[\"1/160\",\"1/160\",\"9/160\"],[\"-3/160\",\"1/160\",\"9/160\"],[\"1/160\",\"-3/160\",\"9/160\"],[\"1/160\",\"1/160\",\"-27/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"1/160\",\"-3/160\",\"1/160\"],[\"-3/160\",\"1/160\",\"1/160\"],[\"1/160\",\"1/160\",\"-3/160\"],[\"1/160\",\"1/160\",\"-3/160\"],[\"1/160\",\"1/160\",\"9/160\"],[\"-3/160\",\"-3/160\",\"-3/160\"],[\"1/160\",\"1/160\",\"-3/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"1/160\",\"-3/160\",\"-3/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"-3/160\",\"1/160\",\"1/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"1/160\",\"1/160\",\"1/160\"],[\"-3/160\",\"-3/160\",\"-3/160\"],[\"1/160\",\"-3/160\",\"-27/160\"],[\"1/160\",\"-3/160\",\"-27/160\"],[\"-3/160\",\"9/160\",\"-27/160\"],[\"1/160\",\"-3/160\",\"81/160\"],[\"-3/160\",\"9/160\",\"1/160\"],[\"1/160\",\"9/160\",\"1/160\"],[\"1/160\",\"-27/160\",\"1/160\"],[\"1/160\",\"9/160\",\"-3/160\"],[\"1/160\",\"-3/160\",\"1/160\"],[\"-3/160\",\"-3/160\",\"1/160\"],[\"1/160\",\"9/160\",\"1/160\"],[\"1/160\",\"-3/160\",\"-3/160\"],[\"-3/160\",\"1/160\",\"9/160\"],[\"-3/160\",\"-3/160\",\"-3/160\"],[\"9/160\",\"1/160\",\"-3/160\"],[\"-3/160\",\"1/160\",\"-3/160\"],[\"-3/160\",\"1/160\",\"1/160\"],[\"-3/160\",\"1/160\",\"1/160\"],[\"9/160\",\"-3/160\",\"1/160\"],[\"-3/160\",\"1/160\",\"-3/160\"],[\"9/160\",\"-3/160\",\"1/160\"],[\"9/160\",\"1/160\",\"-3/160\"],[\"-27/160\",\"1/160\",\"1/160\"],[\"9/160\",\"1/160\",\"1/160\"]]}"

import itertools
from collections import deque
import numpy as np
Q=3
J=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]],dtype=np.int8)%Q

def normalize(v):
    a=np.array(v,dtype=np.int16)%Q
    for x in a:
        if int(x):
            return tuple(int(y) for y in (a*pow(int(x),-1,Q))%Q)
    raise ValueError

def symp(x,y): return int((np.array(x,dtype=np.int16)@J@np.array(y,dtype=np.int16))%Q)

def build_w33():
    pts=sorted({normalize(v) for v in itertools.product(range(3),repeat=4) if any(v)})
    pidx={p:i for i,p in enumerate(pts)}
    lset=set()
    for i,x in enumerate(pts):
        for y in pts[i+1:]:
            if symp(x,y): continue
            sp={pidx[normalize((a*np.array(x)+b*np.array(y))%3)] for a,b in itertools.product(range(3),repeat=2) if (a,b)!=(0,0)}
            if len(sp)==4:lset.add(tuple(sorted(sp)))
    lines=sorted(lset); lidx={L:i for i,L in enumerate(lines)}
    point_lines=[[] for _ in pts]
    for li,L in enumerate(lines):
        for p in L: point_lines[p].append(li)
    frames=[(a,b) for a in range(40) for b in range(a+1,40) if not(set(lines[a])&set(lines[b]))]
    fidx={f:i for i,f in enumerate(frames)}
    flags=[(p,l) for p in range(40) for l in point_lines[p]]
    flagidx={x:i for i,x in enumerate(flags)}
    return pts,pidx,lines,lidx,point_lines,frames,fidx,flags,flagidx


import sys,json
from scipy.linalg import eigvalsh,eigh,solve
from fractions import Fraction
import numpy as np
*_,flags,_=build_w33();H=np.asarray([[float(Fraction(j)) for j in t] for t in json.loads(DATA)['harmonic_period_basis']]);J=80*H@np.linalg.inv(H.T@H)
ed=[(p,40+l) for p,l in flags]
v=np.zeros((160,3),int)
for i,j in enumerate((59,93,139)):v[j,i]=1
assert np.max(abs(J.T@v-80*np.eye(3)))<1e-9
B=np.zeros((160,80))
for e,(a,b) in enumerate(ed):B[e,a]=-1;B[e,b]=1
assert abs(B.T@J).max()<1e-9
sigma=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
beta=np.diag([1,1,-1,-1]);gamma=[-1j*beta@np.kron(sigma[0],s) for s in sigma]+[beta]
g5=gamma[0]@gamma[1]@gamma[2]@gamma[3]
A=1j*g5@gamma[3]; d,U=eigh(A); Um,Up=U[:,d<0],U[:,d>0]
r=10.; m=1.5
vol=[59,93,139]; boundary=sorted(set(sum([list(ed[e]) for e in vol],[]))); interior=sorted(set(range(80))-set(boundary));nb=4*len(boundary); bi={j:i for i,j in enumerate(boundary)}
bs=np.array([4*j+i for j in boundary for i in range(4)]); ii=np.array([4*j+i for j in interior for i in range(4)])
W=g5@(4*r*np.eye(4)); base=np.kron(np.eye(80),W).astype(complex); h=[]
for e,(a,b) in enumerate(ed):
 k=g5@(-r*np.eye(4)+sum(gamma[j]*J[e,j]/2 for j in range(3)))
 if e in vol:h.append(k);continue
 base[4*a:4*a+4,4*b:4*b+4]+=k;base[4*b:4*b+4,4*a:4*a+4]+=k.conj().T
N=4; xy=list(itertools.product(range(N),repeat=2)); b_lut={a:i for i,a in enumerate(xy)}
def Ssetup(q,w):
 K=base+np.kron(np.eye(80),(1-np.cos(w)-m)*g5+np.sin(w)*A)
 C=K[np.ix_(ii,ii)];B=K[np.ix_(bs,ii)]
 ev=eigvalsh(C); gap=min(abs(ev)); assert gap>1e-8
 sch=K[np.ix_(bs,bs)]-B@solve(C,B.conj().T,assume_a='her')
 S=np.kron(np.eye(N*N),sch); Z=np.zeros_like(S)
 for x,y in xy:
  for mu,e in enumerate(vol):
   l=ed[e]; x1,y1=((x+1)%N,y) if mu==0 else (x,(y+1)%N) if mu==1 else (x,y)
   p=np.exp(-2j*np.pi*q*y/N**2) if mu==0 else np.exp(2j*np.pi*q*x/N) if mu==1 and y==N-1 else 1
   u=b_lut[x,y]*nb+4*bi[l[0]];d=b_lut[x1,y1]*nb+4*bi[l[1]]
   W=p*h[mu]
   if mu==2: Z[u:u+4,d:d+4]+=W
   else:S[u:u+4,d:d+4]+=W;S[d:d+4,u:u+4]+=W.conj().T
 return S,Z,gap,float(np.linalg.norm(solve(C,B.conj().T,assume_a='her'),2))
Xm=np.kron(np.eye(N*N*len(boundary)),Um); Xp=np.kron(np.eye(N*N*len(boundary)),Up)


from scipy.optimize import minimize,root
from scipy.linalg import svdvals
from functools import lru_cache
@lru_cache(maxsize=32)
def build(q,ma):
 global m
 m=float(ma)
 S,Z,cg,eta=Ssetup(q,0)
 d,dp,dm=[Xp.conj().T@X@Xm for X in (S,Z,Z.T.conj())]
 ix=np.flatnonzero(np.max(abs(dp)+abs(dm),axis=0)>1e-10)
 zbase=np.exp(.789j)
 inv=solve(d+zbase*dp+zbase.conjugate()*dm,np.c_[dp[:,ix],dm[:,ix]])[ix,:]
 a,b=np.split(inv,2,axis=1)
 return d,dp,dm,cg,eta,a,b,zbase
def winding(q,ma,n=512):
 *_,a,b,zz=build(q,ma)
 z=np.exp(2j*np.pi*np.arange(n)/n)
 vs=np.array([np.linalg.slogdet(np.eye(len(a))+(u-zz)*a+(u.conjugate()-zz.conjugate())*b)[0] for u in z])
 steps=np.angle(np.roll(vs,-1)/vs)
 return np.sum(steps)/(2*np.pi),np.max(abs(steps))

def bound(q,ma,meshstart=64):
 d,dp,dm,cgap,eta,*_=build(q,ma)
 vmax=max(np.linalg.norm(dp,2),np.linalg.norm(dm,2))
 n=meshstart; out=0.
 while n<=2048:
   angles=np.exp(1j*np.arange(n)*2*np.pi/n)
   ss=np.array([svdvals(d+z*dp+z.conjugate()*dm)[-1] for z in angles])
   out=min(ss)-vmax*np.pi/n
   if out>.5*min(ss):break
   n*=2
 if out<=0:return (False,min(ss),n)
 rate=4*N*N*vmax/out
 needed=int(np.ceil(2*rate))+16
 w,phase_step=winding(q,ma,max(1024,needed))
 g0=1/(1/cgap+(1+eta**2)/out)
 return int(round(w)),g0,n,min(ss),out
for ma in [.75,1.1,1.45,1.85,1.5]:
 res=[]
 for q in [1,-4,2,-3,6]:
  o=bound(q,ma);res.append(o)
  print('cert',ma,q,*o,flush=True)
 print('center',ma,'family',sum(-u*u*v[0]*mult for u,v,mult in zip([1,-4,2,-3,6],res,[6,3,3,2,1])),'crossgap',min(x[1] for x in res),flush=True)

from collections import deque
csz=2*len(boundary)
P=np.zeros((N*N*csz,N*N*csz//2))
M=P.copy(); k=0
for x in range(2):
 for y in range(4):
  for j in range(csz):
   a=b_lut[x,y]*csz+j;b=b_lut[x+2,y]*csz+j
   P[a,k]=P[b,k]=M[a,k]=1/np.sqrt(2);M[b,k]=-1/np.sqrt(2);k+=1
def cutmat(ma):
 d,dp,dm,cgap,eta,*_=build(6,ma)
 # Numeric cross-check of magnetic plus/minus equivalence and separation.
 assert max(np.max(abs(M.T@D@P)) for D in (d,dp,dm))<1e-10
 D=[P.T@w@P for w in (d,dp,dm)]
 return D,cgap,eta
def strip(ma,zero=1e-10):
 (d,dp,dm),cgap,eta=cutmat(ma)
 V=max(np.linalg.norm(dp,2),np.linalg.norm(dm,2)); rank=2*N*N
 def mat(t):
  z=np.exp(1j*t);return d+z*dp+z.conjugate()*dm
 def ph(t):return np.linalg.slogdet(mat(t))[0]
 todo=[(0.,2*np.pi,0)]; got=[]
 while todo:
  a,b,j=todo.pop(); t=(a+b)*.5
  s=svdvals(mat(t))[-1]; lo=s-V*(b-a)*.5
  if lo>zero and rank*V*(b-a)/lo<.95*np.pi:
   got.append((lo,np.angle(ph(b)/ph(a))))
  else:
   if j>=29: raise ArithmeticError(a,b,s,lo)
   todo.extend([(t,b,j+1),(a,t,j+1)])
 lo=min(x[0] for x in got)
 w=2*sum(x[1] for x in got)/(2*np.pi)
 gg=1/(1/cgap+(1+eta**2)/lo)
 return w,gg,len(got),lo
for cen in [.87440467018775,1.29466972805417,1.64142078176729]:
 for sg in [-1,1]:
  ma=cen+sg*0.000025
  print('tight_bracket',ma,*strip(ma),flush=True)
print('alias removal',1.3,*strip(1.3),flush=True)

from scipy.linalg import svd
for m0,theta in [(.87440467018775,6.28189655487028),(1.29466972805417,6.27547401830346),(1.64142078176729,.00164204627660)]:
 z=np.exp(1j*theta)
 (d,dp,dm),*_=cutmat(m0)
 K=d+z*dp+z.conjugate()*dm
 T=1j*(z*dp-z.conjugate()*dm)
 u,s,v=svd(K)
 left=u[:,-1].conj(); right=v[-1,:].conj()
 dt=left@T@right
 def prob(ma):
  (d,dp,dm),*_=cutmat(ma)
  return d+z*dp+z.conjugate()*dm
 for e in [2e-5,1e-5]:
  dmass=left@((prob(m0+e)-prob(m0-e))/(2*e))@right
  J=np.imag(np.conj(dmass)*dt)
  print('vortex',m0, s[-1],s[-2],abs(dmass),abs(dt),J,flush=True)

