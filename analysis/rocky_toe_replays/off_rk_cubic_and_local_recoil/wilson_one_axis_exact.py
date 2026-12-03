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

from math import pi
from scipy.linalg import eigvals,svd
from scipy.optimize import root
MASK=7140
AMP=.035
R=6.
MASS=1.5
@lru_cache(maxsize=32)
def flatdata(q):
 d,dp,dm,cgap,eta,*_=build(q,MASS,R,MASK,AMP,1)
 parts=[]
 for mu in (0,1):
  P=np.zeros_like(d); A=np.zeros_like(d)
  e0,e1=ed[vol[mu]]
  for x,y in xy:
   xx,yy=((x+1)%N,y) if mu==0 else (x,(y+1)%N)
   i=2*(b_lut[x,y]*len(boundary)+bi[e0])
   j=2*(b_lut[xx,yy]*len(boundary)+bi[e1])
   P[i:i+2,j:j+2]=d[i:i+2,j:j+2]
   A[j:j+2,i:i+2]=d[j:j+2,i:i+2]
  parts.append((P,A))
 xcols=np.flatnonzero(np.max(abs(dp)+abs(dm),axis=0)>1e-10)
 return d,dp,dm,cgap,eta,parts,xcols
def Dxy(q,x,y):
 d,dp,dm,cg,eta,parts,ix=flatdata(q)
 arr=d.copy()
 for θ,(p,m0) in zip((x,y),parts):
  e=np.expm1(1j*q*θ/N);arr+=e*p+e.conjugate()*m0
 return arr
def pq(q,x,y):
 _,dp,dm,_,_,_,idx=flatdata(q);d=Dxy(q,x,y)
 z0=np.exp(.789j)
 back=solve(d+z0*dp+z0.conj()*dm,np.c_[dp[:,idx],dm[:,idx]])[idx,:]
 A,C=np.split(back,2,axis=1)
 n=len(A);I=np.eye(n);O=np.zeros_like(I);B=I-z0*A-z0.conj()*C
 aa,bb=eigvals(np.block([[-B,-C],[I,O]]),np.block([[A,O],[O,I]]),homogeneous_eigvals=True)
 p0=abs(aa);p1=abs(bb)
 im=np.argmin(abs(p0-p1)/(p0+p1));z=aa[im]/bb[im]
 return np.count_nonzero(p0<p1)-n,float(np.angle(z)),float(abs(z)-1)
def track(q,v,n=80):
 def at(t):return pq(q,*(np.asarray(v)*t))
 start=at(0.); changes=[]
 grid=np.linspace(0.,1.,n+1)
 for i,t in enumerate(grid[1:],1):
  now=at(t)
  if now[0]!=start[0]:
   l,h=grid[i-1:i+1]
   for _ in range(33):
    c=(l+h)/2
    if at(c)[0]==start[0]:l=c
    else:h=c
   mid=(l+h)/2
   found=(mid,at(mid)[1],start[0],now[0]);changes.append(found);print('CROSS',q,v,found,flush=True)
  start=now
 print('PATH',q,v,at(0.),at(1.),changes,flush=True)

from time import perf_counter
rt0=2.5e-5
rz0=1e-4
SIMPLE=[(.9063821401774477,-.004745466753914755)]
DIAG=[(.06332075685131713,-.005156340056969043),(.13624203997096634,-.005232473120460551),
 (.3245626789073867,-.004743159663464692),(.42468059118764373,-.005735896389095924),
 (.532629094899312,-.007000413579580389),(.5653853068106403,-.005442220713531343)]
def Dpath(q,v,s,z):
 Dx=Dxy(q,v[0]*s,v[1]*s)
 _,p,m0,*_=flatdata(q)
 zp=np.exp(1j*z)
 return Dx+zp*p+zp.conj()*m0
def rates(q,v):
 om=max(abs(q*np.array(v)/N))
 return (R+40)*om,R+40,(R+40)*om**2,R+40
def cover(q,v,rects):
 _,p,m0,cgap,eta,*_=flatdata(q)
 Lt,Lz,*_=rates(q,v)
 @lru_cache(maxsize=128)
 def D(s):return Dxy(q,v[0]*s,v[1]*s)
 ntest=0;gg=1e100;start=perf_counter()
 todo=[tuple(r)+(0,) for r in rects]
 while todo:
  al,ah,zl,zh,dep=todo.pop()
  s=(al+ah)/2;t=(zl+zh)/2;z=np.exp(1j*t)
  st=L_t=(ah-al)*Lt/2;sz=(zh-zl)*Lz/2
  sig=svdvals(D(s)+z*p+z.conj()*m0)[-1];ntest+=1
  if st+sz<.80*sig:
   gg=min(gg,sig-st-sz)
  else:
   if dep>52 or ntest>450000:
    print('INCONCLUSIVE',q,v,al,ah,zl,zh,sig,flush=True);return
   if st>sz:todo.extend([(al,s,zl,zh,dep+1),(s,ah,zl,zh,dep+1)])
   else:todo.extend([(al,ah,zl,t,dep+1),(al,ah,t,zh,dep+1)])
 full=min(.5,1/(1/cgap+(1+eta**2)/gg))
 print('COVER',q,v,ntest,gg,full,perf_counter()-start,flush=True)
 return full
def rootbox(q,v,s,t,rt=rt0,rz=rz0):
 d,p,m0,_,_,parts,_=flatdata(q)
 z=np.exp(1j*t)
 op=Dpath(q,v,s,t)
 Jt=np.zeros_like(op)
 for w,(A,B) in zip(q*np.asarray(v)/N,parts):
  x=np.exp(1j*w*s)
  Jt+=1j*w*(x*A-x.conj()*B)
 Jz=1j*(z*p-z.conj()*m0)
 a,sv,bh=svd(op);a0=a[:,-1].conj();b0=bh[-1].conj()
 col=[a0@Jt@b0,a0@Jz@b0]
 J=np.array([[col[0].real*rt,col[1].real*rz],[col[0].imag*rt,col[1].imag*rz]])
 Ji=np.linalg.inv(J)
 Lt,Lz,Mtt,Mzz=rates(q,v)
 rho=Lt*rt+Lz*rz; gap=sv[-2]-rho
 if gap<=0:return None
 k=rho/gap
 er=np.array([rt*(Mtt*rt+2*Lt*k+Lt*k*k),rz*(Mzz*rz+2*Lz*k+Lz*k*k)])
 kappa=np.sqrt(2)*np.linalg.norm(er)*np.linalg.norm(Ji,2)
 displ=np.max(abs(Ji@np.array([sv[-1],0.])))
 print('ROOTBOX',q,v,s,t,sv[-1],sv[-2],np.linalg.det(J)/(rt*rz),rt,rz,kappa,displ,flush=True)
 return kappa+displ
def complement(points,end,rt=rt0,rz=rz0):
 out=[];low=0
 for s,t in points:
  out.append((low,s-rt,-pi,pi))
  out.append((s-rt,s+rt,-pi,t-rz))
  out.append((s-rt,s+rt,t+rz,pi))
  low=s+rt
 out.append((low,end,-pi,pi))
 return out

def low_cover(q,v,rects):
 _,p,m0,cgap,eta,parts,_=flatdata(q)
 Lt,Lz,Mtt,Mzz=rates(q,v)
 @lru_cache(maxsize=128)
 def D(s):return Dxy(q,v[0]*s,v[1]*s)
 amps=q*np.array(v)/N
 @lru_cache(maxsize=128)
 def Dt(t):
  return sum(1j*b*(np.exp(1j*b*t)*P-np.exp(-1j*b*t)*M) for b,(P,M) in zip(amps,parts))
 ntest=0;gg=1e100;start=perf_counter(); scalar_count=0
 todo=[tuple(r)+(0,) for r in rects]
 while todo:
  al,ah,zl,zh,dep=todo.pop()
  s=(al+ah)/2;t=(zl+zh)/2;z=np.exp(1j*t)
  rt=(ah-al)/2;rz=(zh-zl)/2
  st=rt*Lt;sz=rz*Lz;rho=st+sz
  W=D(s)+z*p+z.conj()*m0
  ss=svdvals(W);sig=ss[-1];ntest+=1
  if rho<.80*sig:
   gg=min(gg,sig-rho);continue
  st2,sz2=st,sz
  if rho<.35*ss[-2]:
   lu,sv,vh=svd(W)
   hi=sv[-2]-rho
   u=lu[:,-1].conj();v0=vh[-1].conj()
   ct=abs(u@Dt(s)@v0)
   cz=abs(u@(1j*(z*p-z.conj()*m0))@v0)
   st2=ct*rt+.5*Mtt*rt**2+st*rho/hi
   sz2=cz*rz+.5*Mzz*rz**2+sz*rho/hi
   er=st2+sz2
   if er<.80*sig:
    low=sig-er
    gg=min(gg,1/(1/hi+(1+(rho/hi)**2)/low))
    scalar_count+=1;continue
  if dep>56 or ntest>250000:
   print('LOW_INCONCLUSIVE',q,v,al,ah,zl,zh,sig,flush=True);return
  if st2>sz2:todo.extend([(al,s,zl,zh,dep+1),(s,ah,zl,zh,dep+1)])
  else:todo.extend([(al,ah,zl,t,dep+1),(al,ah,t,zh,dep+1)])
 full=min(.5,1/(1/cgap+(1+eta**2)/gg))
 print('LOW_COVER',q,v,ntest,scalar_count,gg,full,perf_counter()-start,flush=True)
 return full

def choose_rootbox(q,v,s,t):
 for k in range(9):
  rtt=rt0*2**(-k);rzz=rz0*2**(-k)
  measure=rootbox(q,v,s,t,rtt,rzz)
  if measure is not None and measure<.79:return rtt,rzz
 raise ArithmeticError(s,t)
def patchring(s,t,r1,r2):
 return [(s-rt0,s-r1,t-rz0,t+rz0),(s+r1,s+rt0,t-rz0,t+rz0),
         (s-r1,s+r1,t-rz0,t-r2),(s-r1,s+r1,t+r2,t+rz0)]
def audit_roots(q,v,targets,rings=True):
 for s,t in targets:
  r1,r2=choose_rootbox(q,v,s,t)
  print("ACCEPT_BOX",q,v,s,t,r1,r2,flush=True)
  if rings: assert low_cover(q,v,patchring(s,t,r1,r2))

def local_wall():
 q=6
 theta0=-.004745466753914755
 yy0=.9063821401774477*pi/6
 _,dp,dm,cgap,eta,parts,_=flatdata(q)
 def op(x,y,t):
  z=np.exp(1j*t)
  return Dxy(q,x,y)+z*dp+z.conj()*dm
 umat,ss,vh=svd(op(0.,yy0,theta0))
 v0=vh[-1].conj();u0=umat[:,-1].conj()
 ll=[]
 for k,ang in enumerate([0.,yy0]):
  P,A=parts[k];e=np.exp(1j*q*ang/N)
  ll.append(u0@(1j*q/N*(e*P-e.conj()*A))@v0)
 z=np.exp(1j*theta0)
 ll.append(u0@(1j*(z*dp-z.conj()*dm))@v0)
 J=np.array([[a.real for a in ll],[a.imag for a in ll]])
 slope=-np.linalg.solve(J[:,1:],J[:,0])
 print('WALL slopes dy/dx,dz/dx',slope,'jacdet_yz',np.linalg.det(J[:,1:]),flush=True)
 def scalar(x,y,t):
  U=umat.conj().T@op(x,y,t)@vh.conj().T
  v=U[-1,-1]-U[-1,:-1]@solve(U[:-1,:-1],U[:-1,-1])
  return [v.real,v.imag]
 for x in [-.02,-.01,-.005,0.,.005,.01,.02]:
  r0=root(lambda w:scalar(x,*w),[yy0+slope[0]*x,theta0+slope[1]*x],tol=5e-11)
  y,z=r0.x
  print('WALL',x,y,z,np.linalg.norm(r0.fun),flush=True)


def rootbox_tight(q,v,s,t,rt=rt0,rz=rz0):
 d,p,m0,_,_,parts,_=flatdata(q)
 z=np.exp(1j*t)
 op=Dpath(q,v,s,t)
 Jt=np.zeros_like(op)
 for w,(A,B) in zip(q*np.asarray(v)/N,parts):
  x=np.exp(1j*w*s)
  Jt+=1j*w*(x*A-x.conj()*B)
 Jz=1j*(z*p-z.conj()*m0)
 Ul,sv,VrH=svd(op);Vr=VrH.conj().T;lf=Ul[:,-1].conj();v0=Vr[:,-1]
 A=[Jt,Jz];rr=np.array([rt,rz])
 col=[lf@K@v0 for K in A]
 J=np.array([[col[0].real*rt,col[1].real*rz],[col[0].imag*rt,col[1].imag*rz]])
 Ji=np.linalg.inv(J)
 Lt,Lz,Mtt,Mzz=rates(q,v);L=np.array([Lt,Lz]);M=np.array([Mtt,Mzz])
 rho=L@rr; gap=sv[-2]-rho
 if gap<=0:return
 b0=np.array([np.linalg.norm(lf@K@Vr[:,:-1]) for K in A])
 c0=np.array([np.linalg.norm(Ul[:,:-1].conj().T@K@v0) for K in A])
 ba=b0@rr+.5*(M@rr**2);ca=c0@rr+.5*(M@rr**2)
 bi=b0+M*rr;ci=c0+M*rr
 er=rr*(M*rr+(bi*ca+ci*ba)/gap+L*ba*ca/gap**2)
 kappa=np.sqrt(2)*np.linalg.norm(er)*np.linalg.norm(Ji,2)
 displ=np.max(abs(Ji@np.array([sv[-1],0.])))
 print('TIGHT',q,v,s,t,'rates',b0,c0,'metric',kappa,displ,flush=True)
 return kappa+displ

def main(mode):
 if mode=='--pilot':
  for v in [(0.,pi/6),(-pi,3*pi/2)]:
   for q in [6,1,-4,2,-3]:track(q,v)
  return
 v=(0.,pi/6) if mode!='--diag' else (-pi,3*pi/2)
 Rts=SIMPLE if mode!='--diag' else DIAG
 end=1. if mode!='--diag' else 2./3
 assert low_cover(6,v,complement(Rts,end))
 for q in [1,-4,2,-3]:assert low_cover(q,v,[(0.,1.,-pi,pi)])
 if mode=='--diag': audit_roots(6,v,Rts)
 else:
  s,z=SIMPLE[0]; half=2.5e-5
  assert rootbox_tight(6,v,s,z,rt0,half)<.4
  assert low_cover(6,v,[(s-rt0,s+rt0,z-rz0,z-half),(s-rt0,s+rt0,z+half,z+rz0)])
  local_wall()
if __name__=='__main__':
 main(sys.argv[1] if len(sys.argv)>1 else '--simple')

