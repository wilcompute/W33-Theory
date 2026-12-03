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
def Ssetup(q,w,profile='uniform',amp=0.,f=1):
 K=base+np.kron(np.eye(80),(1-np.cos(w)-m)*g5+np.sin(w)*A)
 C=K[np.ix_(ii,ii)];B=K[np.ix_(bs,ii)]
 ev=eigvalsh(C); gap=min(abs(ev)); assert gap>1e-8
 sch=K[np.ix_(bs,bs)]-B@solve(C,B.conj().T,assume_a='her')
 S=np.kron(np.eye(N*N),sch); Z=np.zeros_like(S)
 for x,y in xy:
  for mu,e in enumerate(vol):
   l=ed[e]; x1,y1=((x+1)%N,y) if mu==0 else (x,(y+1)%N) if mu==1 else (x,y)
   p=np.exp(-2j*np.pi*(q*f)*y/N**2) if mu==0 else np.exp(2j*np.pi*(q*f)*x/N) if mu==1 and y==N-1 else 1
   if mu in (0,1):p*=np.exp(1j*q*link_pert(profile,amp,mu,x,y))
   u=b_lut[x,y]*nb+4*bi[l[0]];d=b_lut[x1,y1]*nb+4*bi[l[1]]
   W=p*h[mu]
   if mu==2: Z[u:u+4,d:d+4]+=W
   else:S[u:u+4,d:d+4]+=W;S[d:d+4,u:u+4]+=W.conj().T
 return S,Z,gap,float(np.linalg.norm(solve(C,B.conj().T,assume_a='her'),2))
Xm=np.kron(np.eye(N*N*len(boundary)),Um); Xp=np.kron(np.eye(N*N*len(boundary)),Up)


from functools import lru_cache
from scipy.linalg import svdvals
def setr(rr):
 global r,base,h
 r=rr
 base=np.kron(np.eye(80),g5@(4*r*np.eye(4))).astype(complex); h=[]
 for e,(a,b) in enumerate(ed):
  k=g5@(-r*np.eye(4)+sum(gamma[j]*J[e,j]/2 for j in range(3)))
  if e in vol:h.append(k);continue
  base[4*a:4*a+4,4*b:4*b+4]+=k
  base[4*b:4*b+4,4*a:4*a+4]+=k.conj().T

def deltaAx(profile,a,x,y):
 if profile=='checker':return .5*a*(-1)**(x+y)
 if profile=='stripe':return .5*a*(-1)**y
 if profile=='dipole':return a if (x,y)==(0,1) else 0.
 if profile=='gradient':return .5*a*np.cos(np.pi*y/2)
 if profile=='uniform':return 0.
 raise KeyError(profile)

@lru_cache(maxsize=48)
def build(q,ma,rr,profile='uniform',amp=0.,f=1):
 global m
 m=float(ma)
 setr(rr)
 S,Z,cgap,eta=Ssetup(q,0,profile,amp,f)
 d,dp,dm=[Xp.conj().T@X@Xm for X in (S,Z,Z.T.conj())]
 ix=np.flatnonzero(np.max(abs(dp)+abs(dm),axis=0)>1e-10)
 zbase=np.exp(.789j)
 back=solve(d+zbase*dp+zbase.conjugate()*dm,np.c_[dp[:,ix],dm[:,ix]])[ix,:]
 a,b=np.split(back,2,axis=1)
 return d,dp,dm,cgap,eta,a,b,zbase
def winding(q,ma,rr,n=512,profile='uniform',amp=0.,f=1):
 *_,a,b,zz=build(q,ma,rr,profile,amp,f)
 I=np.eye(len(a)); z=np.exp(2j*np.pi*np.arange(n)/n)
 vs=np.array([np.linalg.slogdet(I+(u-zz)*a+(u.conjugate()-zz.conjugate())*b)[0] for u in z])
 steps=np.angle(np.roll(vs,-1)/vs)
 return int(round(np.sum(steps)/(2*np.pi))),np.max(abs(steps))
qs=[1,-4,2,-3,6]
def C(w):return sum(-q*q*v*c for q,v,c in zip(qs,w,[6,3,3,2,1]))
def pilot(f,ma,rr):
 out=[winding(f*q,ma,rr) for q in qs]; w=[x[0] for x in out]
 print('pilot',f,ma,rr,w,C(w),max(x[1] for x in out),flush=True)

def cert(q,ma,rr,goal=.7,profile='uniform',amp=0.,f=1):
 d,dp,dm,cgap,eta,*_=build(q,ma,rr,profile,amp,f)
 V=max(np.linalg.norm(dp,2),np.linalg.norm(dm,2))
 for ns in [64,128,256,512,1024,2048]:
  theta=2*np.pi*np.arange(ns)/ns
  sm=min(svdvals(d+z*dp+z.conjugate()*dm)[-1] for z in np.exp(1j*theta))
  lo=sm-V*np.pi/ns
  if lo > goal*sm: break
 assert lo>0,(q,ma,rr,sm,ns)
 n=max(1024,2*int(np.ceil(4*N*N*V/lo))+16)
 w,step=winding(q,ma,rr,n,profile,amp,f)
 gap=1/(1/cgap+(1+eta**2)/lo)
 return w,gap,ns,n,sm,lo
def famcert(f,ma,rr):
 out=[]
 for q in qs:
  x=cert(f*q,ma,rr);out.append(x)
  print('cert',f,ma,rr,q,*x,flush=True)
 w=[x[0] for x in out];gap=min(2-ma,1.,*(x[1] for x in out))
 print('CERT',f,ma,rr,w,C(w),'fullgap',gap,flush=True)



from scipy.linalg import eigvals
from collections import Counter
KX=np.array([[45,-45,-11,11],[11,-11,-5,5],[5,-5,-3,3],[11,-11,-5,5]], dtype=int)
@lru_cache(maxsize=None)
def masks_to_lifts(mask):
 B=np.array([[2*((mask>>(4*x+y))&1)-1 for y in range(4)] for x in range(4)])
 assert B.sum()==0
 def convolve(M):
  return sum(M[x,y]*np.roll(B,(x,y),(0,1)) for x in range(4) for y in range(4))
 ax,ay=convolve(KX),convolve(-KX.T)
 assert np.array_equal(ax-np.roll(ax,-1,axis=1)+np.roll(ay,-1,axis=0)-ay,192*B)
 return ax,ay
def link_pert(profile,a,mu,x,y):
 if isinstance(profile,str): return deltaAx(profile,a,x,y) if mu==0 else 0.
 return a*masks_to_lifts(int(profile))[mu][x,y]/192
def fast(q,p,a,rr=2.,ma=1.5):
 *_,A,C,z0=build(q,ma,rr,p,float(a),1)
 sz=len(A); I=np.eye(sz); O=np.zeros_like(I)
 B=I-z0*A-z0.conjugate()*C
 al,bt=eigvals(np.block([[-B,-C],[I,O]]),np.block([[A,O],[O,I]]),homogeneous_eigvals=True)
 al=np.abs(al);bt=np.abs(bt)
 assert np.min(al+bt)>1e-10
 inner=np.count_nonzero(al<bt)
 margin=np.min(abs(al-bt)/(al+bt))
 return int(inner-sz),float(margin)
def adaptive_wind(q,profile,a,ma=1.5,rr=2.,f=1):
 d,dp,dm,cgap,eta,*_=build(q,ma,rr,profile,a,f)
 V=max(np.linalg.norm(dp,2),np.linalg.norm(dm,2))
 R=4*N*N
 @lru_cache(maxsize=None)
 def phase(t):
  zz=np.exp(1j*t)
  return np.linalg.slogdet(d+zz*dp+zz.conjugate()*dm)[0]
 todo=[(0.,2*np.pi,0)]
 got=[]
 while todo:
  l,h,depth=todo.pop();mid=(l+h)/2;zz=np.exp(1j*mid)
  ss=svdvals(d+zz*dp+zz.conjugate()*dm)[-1]
  lo=ss-V*(h-l)/2
  if lo>0 and R*V*(h-l)/lo<.94*np.pi:
   got.append((lo,np.angle(phase(h)/phase(l))))
  else:
   if depth>=29:raise ValueError(q,profile,a,lo)
   todo.extend([(l,mid,depth+1),(mid,h,depth+1)])
 gS=min(x[0] for x in got)
 g=1/(1/cgap+(1+eta**2)/gS)
 nu=sum(x[1] for x in got)/(2*np.pi)
 assert abs(nu-round(nu))<1e-7
 return int(round(nu)),gS,g,len(got)

from time import perf_counter
from math import pi
def profile_matrix(mask,q=6,rr=6.,ma=1.5):
 d,dp,dm,cgap,eta,*_=build(q,ma,rr,'uniform',0.,1)
 if r!=rr:setr(rr)
 up=Up.conj().T; lp=Um
 U=np.array([up@k@lp for k in h]); T=np.array([up@k.conj().T@lp for k in h])
 data=[]
 aa=masks_to_lifts(mask)
 for x,y in xy:
  for mu in (0,1):
   a0,b0=ed[vol[mu]];xx,yy=((x+1)%N,y) if mu==0 else (x,(y+1)%N)
   ph=np.exp(-2j*np.pi*q*y/N**2) if mu==0 else np.exp(2j*np.pi*q*x/N) if y==N-1 else 1.
   i=2*(b_lut[x,y]*len(boundary)+bi[a0]);j=2*(b_lut[xx,yy]*len(boundary)+bi[b0])
   data.append((i,j,ph,mu,q*aa[mu][x,y]/192))
 @lru_cache(maxsize=96)
 def D(a):
  A=d.copy()
  for i,j,ph,mu,ell in data:
   zz=ph*np.expm1(1j*ell*a)
   A[i:i+2,j:j+2]+=zz*U[mu];A[j:j+2,i:i+2]+=zz.conjugate()*T[mu]
  return A
 v_a=(rr+40)*q*np.max(np.abs(aa))/192+1e-10
 v_z=max(svdvals(dp)[0],svdvals(dm)[0])+1e-10
 d2,*_=build(q,ma,rr,mask,.035,1)
 assert np.max(abs(D(.035)-d2))<1e-10
 return D,dp,dm,cgap,eta,v_a,v_z
def screen(mask,ranges):
 D,dp,dm,cgap,eta,v_a,v_z=profile_matrix(mask)
 cnt=0;least=1e9;start=perf_counter()
 for a0,a1 in ranges:
  todo=[(a0,a1,-pi,pi,0)]
  while todo:
   al,ar,tl,tr,dep=todo.pop();a=(al+ar)/2;t=(tl+tr)/2;z=np.exp(1j*t)
   ca,ct=v_a*(ar-al)/2,v_z*(tr-tl)/2
   dmin=svdvals(D(a)+z*dp+z.conjugate()*dm)[-1];cnt+=1
   if ca+ct < .72*dmin: least=min(least,dmin-ca-ct)
   else:
    if dep>48:
     print('BOX_UNRESOLVED',mask,a,t,al,ar,tl,tr,dmin,cnt,flush=True);return
    if ca>ct:todo.extend([(al,a,tl,tr,dep+1),(a,ar,tl,tr,dep+1)])
    else:todo.extend([(al,ar,tl,t,dep+1),(al,ar,t,tr,dep+1)])
 print('COVER',mask,ranges,'Lips',v_a,v_z,'nodes',cnt,'Schur',least,'whole',min(.5,1/(1/cgap+(1+eta**2)/least)),perf_counter()-start,flush=True)

def shape_proof(a,b):
 def S(m):
  return np.array([[2*((m>>(4*x+y))&1)-1 for y in range(4)] for x in range(4)])
 def corr(k):
  return [int(np.sum(k*np.roll(k,(x,y),axis=(0,1)))) for x in range(4) for y in range(4)]
 U,V=S(a),S(b)
 assert corr(U)==corr(V)
 for A in [U,V]: assert np.array_equal(A,-np.roll(A,2,axis=0))
 for A,parity in [(U,1),(V,-1)]:
  T=A*np.roll(A,-1,axis=0)*np.roll(A,-1,axis=1)*np.roll(A,(-1,-1),axis=(0,1))
  assert np.all(T==parity)
 print("masks and equal correlations",U,V,corr(U),flush=True)
def family(p,a,rr):
 vals=[]; gaps=[]
 for q in qs:
  if q==6: v,lo,gap,_=adaptive_wind(q,p,a,rr=rr)
  else: v,gap,_,_,_,lo=cert(q,1.5,rr,goal=.62,profile=p,amp=a,f=1)
  vals.append(v);gaps.append(gap)
  print('CHARGE',p,q,v,lo,gap,flush=True)
 print('FAMILY',p,a,rr,vals,C(vals),min(.5,*gaps),flush=True)

old_link=link_pert
@lru_cache(maxsize=None)
def real_lifts(profile):
 sg,A,B,C,phi,psi=profile
 x,y=np.indices((4,4))
 F=A*np.cos(np.pi/2*(x+3*y)+phi)+B*np.cos(np.pi/2*(2*x+y)+psi)+sg*C*(-1.)**x
 def conv(K):return sum(K[i,j]*np.roll(F,(i,j),(0,1)) for i in range(4) for j in range(4))/192
 X,Y=conv(KX),conv(-KX.T)
 assert np.max(abs(X-np.roll(X,-1,axis=1)+np.roll(Y,-1,axis=0)-Y-F))<1e-12
 return F,X,Y
def link_pert(profile,a,mu,x,y):
 if isinstance(profile,tuple):return a*real_lifts(profile)[mu+1][x,y]
 return old_link(profile,a,mu,x,y)

from itertools import combinations, product
def xt(m,sx,sy,kind=0,flip=0):
 z=0
 for x in range(4):
  for y in range(4):
   u,v=(y,x) if kind&1 else (x,y)
   u=((-u if kind&2 else u)+sx)%4
   v=((-v if kind&4 else v)+sy)%4
   z|=(((m>>(4*u+v))&1)^flip)<<(4*x+y)
 return z
def binary_census():
 seen=set()
 fourth=set(); third={}; local={}; wt=np.zeros(17,dtype=int)
 combs={k:list(combinations(range(1,16),k-1)) for k in (2,3,4)}
 for m in range(65536):
  if m in seen:continue
  t=[xt(m,j//4,j%4) for j in range(16)]
  seen.update(t);n=m.bit_count();wt[n]+=1
  sigs={k:[] for k in combs}
  for k,L in combs.items():
   for l in L:
    f=m
    for j in l:f&=t[j]
    sigs[k].append(f.bit_count())
  sig=tuple([n]+sigs[2]+sigs[3]+sigs[4])
  assert sig not in fourth;fourth.add(sig)
  if n==8:
   h=tuple([n]+sigs[2]+sigs[3])
   third.setdefault(h,[]).append(m)
   sq=[0]*5
   for j in range(16):
    i,jj=divmod(j,4)
    npos=sum((m>>(4*((i+dx)%4)+(jj+dy)%4))&1 for dx,dy in product(range(2),repeat=2))
    sq[npos]+=1
   local.setdefault((h,tuple(sq)),[]).append(m)
 actual=[g for g in local.values() if len(g)>1]
 assert len(seen)==65536 and len(fourth)==4156 and wt[8]==822
 assert len(third)==807 and len(actual)==13
 for a,b in actual:
  assert any(xt(a,j//4,j%4,k,f)==b for j,k,f in product(range(16),range(8),range(2)))
 print('BINARY',wt.tolist(),len(third),actual,flush=True)
def exact_multilevel(P,M):
 A,X,Y=real_lifts(P);B,U,V=real_lifts(M)
 assert np.max(abs(sum(np.roll(A-B,(x,y),(0,1)) for x,y in product(range(2),repeat=2))))<1e-12
 kset=[(1,3,0),(-1,-3,0),(2,1,0),(-2,-1,0),(2,0,1)]
 for n in range(1,5):
  assert not any(sum(v[2] for v in seq)%2 and sum(v[0] for v in seq)%4==sum(v[1] for v in seq)%4==0 for seq in product(kset,repeat=n))
 assert not any(np.max(abs(A-np.roll(B,(x,y),(0,1))))<1e-12 for x,y in product(range(4),repeat=2))
 print('REAL', np.mean(A**5-B**5),6*(np.pi/8+.06*max(abs(A).max(),abs(B).max())),flush=True)
if __name__=='__main__':
 binary_census()
 P=(1,.6,.6,.75,np.pi/12,np.pi/18)
 M=(-1,.6,.6,.75,np.pi/12,np.pi/18)
 exact_multilevel(P,M)
 for p in [P,M]:family(p,.06,4.)

