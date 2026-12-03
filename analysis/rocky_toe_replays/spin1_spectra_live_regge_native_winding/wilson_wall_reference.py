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

def op3(u,v,z):
 _,p,m0,*_=flatdata(6);zz=np.exp(1j*z)
 return Dxy(6,u/6,v/6)+zz*p+zz.conj()*m0
def deriv(u,v,z):
 _,p,m0,_,_,T,_=flatdata(6)
 E=[]
 for w,(L,U) in zip((u,v),T):
  ew=np.exp(1j*w/N);E.append(1j/N*(ew*L-ew.conj()*U))
 zz=np.exp(1j*z);E.append(1j*(zz*p-zz.conj()*m0))
 return E
def frame(x):
 U,S,V=svd(op3(*x))
 P,Q=U.conj().T,V.conj().T
 du=[P[-1]@A@Q[:,-1] for A in deriv(*x)]
 J=np.array([[w.real for w in du],[w.imag for w in du]])
 t=np.cross(J[0],J[1]); area=np.linalg.norm(t);t/=area
 return P,Q,t,S[-1],S[-2],area
def scal(P,Q,y):
 A=P@op3(*y)@Q
 f=A[-1,-1]-A[-1,:-1]@solve(A[:-1,:-1],A[:-1,-1])
 return [f.real,f.imag]
def wrap(d):return (d+pi)%(2*pi)-pi
def trace(start,ds):
 x=np.array(start); T=None; seq=[x.copy()]; gmin=1e9; amin=1e9;res=0
 signs=[]
 for k in range(2200):
  P,Q,t,sv,h,ar=frame(x)
  res=max(res,sv);gmin=min(gmin,h);amin=min(amin,ar)
  if T is not None and np.dot(T,t)<0:t=-t
  T=t
  y=x+ds*t
  r0=root(lambda g:[*scal(P,Q,g),np.dot(t,g-y)],y,tol=2e-9)
  nxt=r0.x
  if np.linalg.norm(r0.fun)>3e-10 or np.linalg.norm(nxt-y)>ds*.65:
   ds/=2
   assert ds>.003,'continuation stalled'
   continue
  seq.append(nxt.copy())
  if len(seq)>12:
   kx=round((nxt[0]-start[0])/(2*pi));xx=start[0]+kx*2*pi
   if (x[0]-xx)*(nxt[0]-xx)<=0 and np.linalg.norm(wrap(nxt[1:]-start[1:]))<.25:
    r1=root(lambda w:scal(P,Q,[xx,*w]),nxt[1:],tol=1e-10)
    stop=np.r_[xx,r1.x]
    if np.linalg.norm(wrap(stop-start))<2e-7:
     seq[-1]=stop
     result=np.array(seq)
     print('CURVE',len(result),'deck_winding',np.rint((stop-start)/(2*pi)).astype(int),'closure',np.linalg.norm(wrap(stop-start)), 'gap_high',gmin,'jacarea',amin,'maxres',res, 'u_range',(result[:,0].min(),result[:,0].max()), 'v_range',(result[:,1].min(),result[:,1].max()),flush=True)
     for j in np.linspace(0,len(seq)-1,13).astype(int):print('POINT',j,*seq[j],flush=True)
     return result
  x=nxt
 raise RuntimeError('did not close')

def segdist(p,a,b):
 w=b-a;c=p-a
 return np.linalg.norm(c-np.clip(c@w/(w@w),0,1)*w)
def cross2(u,v):return u[0]*v[1]-u[1]*v[0]
def summary(C):
 xy0=C[:,:2];area=.5*np.sum(xy0[:-1,0]*xy0[1:,1]-xy0[:-1,1]*xy0[1:,0])
 n=len(xy0)-1;cross=[]
 for i in range(n):
  for j in range(i+2,n):
   if i==0 and j==n-1:continue
   a,b=xy0[i:i+2];c,d=xy0[j:j+2]
   if cross2(b-a,c-a)*cross2(b-a,d-a)<0 and cross2(d-c,a-c)*cross2(d-c,b-c)<0:cross.append((i,j))
 print('PLANAR',n,area,abs(area)/(4*pi*pi),'crosses',cross,'probe',pq(6,.25,.00),pq(6,-pi/12,.00),flush=True)
def fold(seed):
 P,Q,*_=frame(seed)
 def fs(x,calc=False):
  A=P@op3(*x)@Q;hi=A[:-1,:-1]
  l=np.r_[-solve(hi.T,A[-1,:-1]),1.]
  r=np.r_[-solve(hi,A[:-1,-1]),1.]
  S=A[-1,-1]+A[-1,:-1]@r[:-1]
  dz=[l@P@M@Q@r for M in deriv(*x)]
  J=np.array([[a.real for a in dz],[a.imag for a in dz]])
  if calc:return S,J
  return [S.real,S.imag,np.linalg.det(J[:,1:])]
 rt=root(fs,seed,tol=1e-10);xx=rt.x
 S,J=fs(xx,True)
 t=np.cross(J[0],J[1]);t/=np.linalg.norm(t)
 vals=[]
 for eps in [1e-4,5e-5]:
  dif=(fs(xx+eps*t,True)[0]+fs(xx-eps*t,True)[0]-2*S)/eps**2
  dd=np.linalg.solve(np.vstack([J,t]),[-dif.real,-dif.imag,0.])
  vals.append(dd[0])
 print('FOLD',xx,np.linalg.norm(rt.fun),vals,flush=True)

def find_y_at_x(u,num=64):
 def at(v):return pq(6,u/6,v/6)
 ys=np.linspace(-pi,pi,num+1)
 out=[];s=at(ys[0])
 for i,y in enumerate(ys[1:],1):
  now=at(y)
  if now[0]!=s[0]:
   l,h=ys[i-1:i+1]
   for _ in range(32):
    g=(l+h)/2
    if at(g)[0]==s[0]:l=g
    else:h=g
   y=(l+h)/2
   out.append((u,y,at(y)[1],int(s[0]),int(now[0])))
  s=now
 return out
def map_grid():
 all=[]
 for u in np.linspace(-pi,pi,17)[:-1]:
  Q=find_y_at_x(u)
  all.extend(Q)
  print('CUT',u,len(Q),Q,flush=True)
 return all

from scipy.sparse import coo_matrix,eye,kron,diags
from scipy.sparse.linalg import splu
from scipy.sparse.csgraph import reverse_cuthill_mckee
def shift(L,q,axis):
 row=[];col=[];val=[]
 for x in range(L):
  for y in range(L):
   p=np.exp(-2j*np.pi*q*y/L**2) if axis==0 else np.exp(2j*np.pi*q*x/L) if y==L-1 else 1.
   xx,yy=((x+1)%L,y) if axis==0 else (x,(y+1)%L)
   row.append(x*L+y);col.append(xx*L+yy);val.append(p)
 return coo_matrix((val,(row,col)),shape=(L*L,L*L)).tocsc()
Bz=1j*g5@gamma[2]
Jz=Up.conj().T@Bz@Um
assert np.linalg.norm(Jz.conj().T@Jz-np.eye(2))<1e-12
kspin=[1j*Jz.conj().T@Up.conj().T@g5@G@Um for G in [np.eye(4),gamma[0],gamma[1]]]
def Krec(L,q,mu):
 tx,ty=[shift(L,q,axis) for axis in (0,1)]
 WW=(2.-mu)*eye(L*L,dtype=complex)-(tx+tx.T.conj()+ty+ty.T.conj())/2
 return (kron(WW,kspin[0])+kron((tx-tx.T.conj())/2,kspin[1])+kron((ty-ty.T.conj())/2,kspin[2])).tocsc()
def inertia(M):
 assert max(abs((M-M.T.conj()).data),default=0)<1e-12
 perm=reverse_cuthill_mckee(M,symmetric_mode=True)
 A=M[perm,:][:,perm].tocsc()
 lu=splu(A,diag_pivot_thresh=0,permc_spec='NATURAL')
 n=A.shape[0];assert np.array_equal(lu.perm_r,np.arange(n))
 assert np.array_equal(lu.perm_c,np.arange(n))
 piv=lu.U.diagonal()
 E=A-lu.L@diags(piv.real)@lu.L.conj().T
 err=np.max(np.asarray(abs(E).sum(axis=1)).ravel())
 return int(sum(piv.real<0)),float(err),float(min(abs(piv.real)))
def smooth_ref(L=36):
 winds=[]
 for q in qs:
  d0,r0,p0=inertia(Krec(L,q,1.))
  dp,rp,pp=inertia(Krec(L,q,-1.))
  small=2*abs(np.sin(np.pi*q/L**2))
  gap=float(np.sqrt(1-30*small))
  assert gap>max(r0,rp)+1e-6
  w=dp-d0;winds.append(w)
  print('REF',L,q,d0,dp,w,'defect',small,'gap',gap,'LDLerr',r0,rp,'pivots',p0,pp,flush=True)
 print('RECTANGULAR_FAMILY',winds,C(winds),flush=True)

def loops(X,Y):
 return X*np.roll(Y,-1,axis=0)/np.roll(X,-1,axis=1)/Y
def baseLinks(L):
 x,y=np.indices((L,L))
 X=np.exp(-2j*np.pi*y/L**2)
 Y=np.where(y==L-1,np.exp(2j*np.pi*x/L),1.0+0j)
 return X,Y
def refined_links(L=36,mask=7140,amp=.035,weight=1.):
 d=L//4;assert 4*d==L
 a1,a2=masks_to_lifts(mask)
 cx,cy=baseLinks(4);cx*=np.exp(1j*amp*a1/192);cy*=np.exp(1j*amp*a2/192)
 coarse=np.angle(loops(cx,cy))
 refined=np.repeat(np.repeat((np.pi/8+weight*(coarse-np.pi/8))/d**2,d,axis=0),d,axis=1)
 A=np.fft.fft2(refined-refined.mean())
 k=2*np.pi*np.fft.fftfreq(L);sx=np.exp(1j*k[:,None])-1;sy=1-np.exp(1j*k[None,:])
 dz=abs(sx)**2+abs(sy)**2;dz[0,0]=1.
 ax=np.fft.ifft2(sy.conj()/dz*A).real;ay=np.fft.ifft2(sx.conj()/dz*A).real
 X,Y=baseLinks(L);X*=np.exp(1j*ax);Y*=np.exp(1j*ay)
 # Match chosen reference noncontractible Wilson cycles exactly.
 ux=np.angle(np.prod(cx[:,0])/np.prod(X[:,0]));uy=np.angle(np.prod(cy[0,:])/np.prod(Y[0,:]))
 X*=np.exp(1j*ux/L);Y*=np.exp(1j*uy/L)
 assert max(abs(np.angle(loops(X,Y))-refined).ravel())<3e-13
 if weight==1.:
  U=np.array([[np.prod(X[d*i:d*i+d,d*j]) for j in range(4)] for i in range(4)])
  V=np.array([[np.prod(Y[d*i,d*j:d*j+d]) for j in range(4)] for i in range(4)])
  assert max(abs(loops(U,V)-loops(cx,cy)).ravel())<3e-13
  assert abs(np.prod(U[:,0])/np.prod(cx[:,0])-1)<3e-13
  assert abs(np.prod(V[0,:])/np.prod(cy[0,:])-1)<3e-13
 return X,Y,max(abs(refined.ravel())),(ux,uy)
def mat_shift(U,q,axis):
 L=len(U);x,y=np.indices(U.shape)
 start=(x*L+y).ravel()
 if axis==0: end=(((x+1)%L)*L+y).ravel()
 else: end=(x*L+((y+1)%L)).ravel()
 return coo_matrix((U.ravel()**q,(start,end)),shape=(L*L,L*L)).tocsc()
def Krefined(U,V,q,mu):
 L=len(U);tx=mat_shift(U,q,0);ty=mat_shift(V,q,1)
 ww=(2.-mu)*eye(L*L,dtype=complex)-(tx+tx.T.conj()+ty+ty.T.conj())/2
 return (kron(ww,kspin[0])+kron((tx-tx.T.conj())/2,kspin[1])+kron((ty-ty.T.conj())/2,kspin[2])).tocsc()
def matching_refinement():
 U,V,angle,torons=refined_links()
 w=[]
 print('REFINE',angle,torons,flush=True)
 for q in qs:
  now,e0,s0=inertia(Krefined(U,V,q,1.))
  opp,e1,s1=inertia(Krefined(U,V,q,-1.))
  eps0=2*abs(np.sin(q*angle/2));gap=np.sqrt(1-30*eps0)
  assert gap>max(e0,e1)+1e-6
  w.append(opp-now)
  print('R',q,now,opp,opp-now,eps0,gap,e0,e1,s0,s1,flush=True)
 print('REFINED_WIND',w,C(w),flush=True)

def mass_path(q):
 def at(mu):
  *_,A,C,z0=build(q,float(mu),R,MASK,AMP,1)
  sz=len(A);I=np.eye(sz);O=np.zeros_like(I);B=I-z0*A-z0.conj()*C
  aa,bb=eigvals(np.block([[-B,-C],[I,O]]),np.block([[A,O],[O,I]]),homogeneous_eigvals=True)
  p0=abs(aa);p1=abs(bb);im=np.argmin(abs(p0-p1)/(p0+p1));z=aa[im]/bb[im]
  return int(np.count_nonzero(p0<p1)-sz),float(np.angle(z))
 grid=np.linspace(1.5,-.15,84)
 l=at(grid[0]);starts=l; out=[]
 for i,mm in enumerate(grid[1:],1):
  r0=at(mm)
  if r0[0]!=l[0]:
   a,b=grid[i-1:i+1]
   for j in range(36):
    m0=(a+b)/2
    if at(m0)[0]==l[0]:a=m0
    else:b=m0
   mm=(a+b)/2;s=(1.5-mm)/(2.5-mm);arg=at(mm)[1]
   out.append((mm,s,arg,l[0],r0[0]))
   print('BRIDGE_ROOT',q,out[-1],flush=True)
  l=r0
 print('BRIDGE_END',q,starts,l,out,flush=True)
def bridge_brackets():
 for mass in [1.291,1.285]:
  W=[]; gg=[]
  for q in qs:
   nu,a0,g,nn=adaptive_wind(q,7140,.035,ma=mass,rr=6.)
   W.append(nu);gg.append(g);print('BRACKET_CERT',mass,q,nu,a0,g,nn,flush=True)
  t=(1.5-mass)/(2.5-mass)
  print('BRIDGE_FAMILY',mass,t,W,C(W),'native_rescaled',min(gg)*(1-t),flush=True)

def main(mode):
 if mode=='--uniform':
  smooth_ref()
 elif mode=='--wall':
  s=np.array([0.,2.84748347292646,-.0047454667539177])
  trace(s,.10);z=trace(s,.05);summary(z)
  fold(z[z[:,0].argmin()]);fold(z[z[:,0].argmax()])
 elif mode=='--cuts':
  map_grid()
 elif mode=='--bridge':
  for q in (6,-4,-3,2,1):mass_path(q)
 elif mode=='--bracket':
  bridge_brackets()
 else:
  matching_refinement()
if __name__=='__main__':
 main(sys.argv[1] if len(sys.argv)>1 else '--refine')

