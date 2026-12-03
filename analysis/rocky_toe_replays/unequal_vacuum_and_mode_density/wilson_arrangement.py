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
   if mu==0: p*=np.exp(1j*q*deltaAx(profile,amp,x,y))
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


from scipy.linalg import svd,qr
csz=2*len(boundary)
P=np.zeros((N*N*csz,N*N*csz//2)); M=P.copy(); k=0
for x in range(2):
 for y in range(4):
  for j in range(csz):
   i=b_lut[x,y]*csz+j;l=b_lut[x+2,y]*csz+j
   P[i,k]=P[l,k]=M[i,k]=1/np.sqrt(2);M[l,k]=-1/np.sqrt(2);k+=1
def halfblocks(profile,a):
 d,dp,dm,cgap,eta,*_=build(6,1.5,2.,profile,float(a),1)
 assert max(np.max(abs(M.T@D@P)) for D in (d,dp,dm))<1e-9
 return [P.T@w@P for w in (d,dp,dm)],cgap,eta
def strip(profile,a):
 (d,dp,dm),cgap,eta=halfblocks(profile,a)
 V=max(np.linalg.norm(dp,2),np.linalg.norm(dm,2)); R=2*N*N
 def K(t):
  z=np.exp(1j*t)
  return d+z*dp+z.conjugate()*dm
 @lru_cache(maxsize=None)
 def ph(t):return np.linalg.slogdet(K(t))[0]
 todo=[(0.,2*np.pi,0)]; got=[]
 while todo:
  l,h,j=todo.pop(); t=(l+h)*.5
  sv=svdvals(K(t))[-1]; lo=sv-V*(h-l)*.5
  if lo>1e-11 and R*V*(h-l)/lo<.95*np.pi:
   got.append((lo,np.angle(ph(h)/ph(l))))
  else:
   if j>=30: raise ArithmeticError(l,h,sv,lo)
   todo.extend([(t,h,j+1),(l,t,j+1)])
 lo=min(x[0] for x in got)
 w=2*sum(x[1] for x in got)/(2*np.pi)
 gg=1/(1/cgap+(1+eta**2)/lo)
 assert abs(w-round(w))<1e-6
 return int(round(w)),gg,len(got),lo

from time import perf_counter
from math import sin,cos,pi
def trig_parts(p):
 (d,dp,dm),c,eta=halfblocks(p,0.)
 (f,_,_),*_=halfblocks(p,pi/6)
 (g,_,_),*_=halfblocks(p,-pi/6)
 F=(f-g)/2
 G=(f+g)/2-d
 (h,_,_),*_=halfblocks(p,.1275)
 assert max(abs(h-d-sin(3*.1275)*F-(1-cos(3*.1275))*G).ravel())<1e-11
 return d,dp,dm,F,G,c,eta
def cover(p,ranges,hom='physical',amax=.1275,arcs=[(-pi,pi)]):
 d,dp,dm,F,G,cgap,eta=trig_parts(p)
 if hom=='physical':
  D=lambda a: sin(3*a)*F+(1-cos(3*a))*G
  V_a=126.00000001
 else:
  E=sin(3*amax)*F+(1-cos(3*amax))*G
  D=lambda t:t*E
  V_a=svdvals(E)[0]+1e-10
 V_z=max(svdvals(dp)[0],svdvals(dm)[0])+1e-10
 starts=perf_counter();best=1e10;count=0;ok=0;deep=0;witness=None
 for amin,amax in ranges:
  todo=[(amin,amax,lz,hz,0) for lz,hz in arcs]
  while todo:
   l,h,zl,zh,depth=todo.pop()
   a=(l+h)/2;t=(zl+zh)/2;z=np.exp(1j*t)
   sv=svdvals(d+D(a)+z*dp+z.conj()*dm)[-1];count+=1
   ae=V_a*(h-l)/2;ze=V_z*(zh-zl)/2
   lo=sv-ae-ze
   if ae+ze<.72*sv:
    if lo<best:best=lo;witness=(a,t,depth)
    ok+=1;deep=max(deep,depth)
   else:
    if depth>=48 or count>=250000:
     print('INCONCLUSIVE',hom,p,a,t,depth,sv,count,flush=True)
     return None
    if ae>ze:todo.extend([(l,a,zl,zh,depth+1),(a,h,zl,zh,depth+1)])
    else:todo.extend([(l,h,zl,t,depth+1),(l,h,t,zh,depth+1)])
  print('PART',hom,p,amin,amax,ok,count,best,perf_counter()-starts,flush=True)
 gap=1/(1/cgap+(1+eta**2)/best)
 print('COVER',hom,p,ranges,ok,count,deep,best,gap,witness,perf_counter()-starts,flush=True)
 return gap

roots=[('stripe',.120964374456998,.00820957902275),('stripe',.126756291899016,.00476884202265),('checker',.128306988274097,-.00497791937787),('checker',.128948960502703,.01896232130106)]
def newton_box(p,a,t,ra=2.5e-5,rt=1e-4):
 d,dp,dm,F,G,c,eta=trig_parts(p)
 z=np.exp(1j*t)
 M=d+sin(3*a)*F+(1-cos(3*a))*G+z*dp+z.conj()*dm
 Da=3*cos(3*a)*F+3*sin(3*a)*G
 Dt=1j*(z*dp-z.conj()*dm)
 u,S,vh=svd(M);v=vh[-1].conj()
 left=u[:,-1].conj()
 g=[left@Da@v,left@Dt@v]
 J0=np.array([[g[0].real*ra,g[1].real*rt],[g[0].imag*ra,g[1].imag*rt]])
 Ji=np.linalg.inv(J0)
 rho=126*ra+42*rt
 h=S[-2]-rho
 E=[ra*(378*ra+2*126*rho/h+126*(rho/h)**2),rt*(42*rt+2*42*rho/h+42*(rho/h)**2)]
 contract=np.sqrt(2)*svdvals(Ji)[0]*np.linalg.norm(E)
 off=np.max(abs(Ji@np.array([S[-1],0.])))
 print('BOX',p,a,t,'ra rt',ra,rt,'sig',S[-1],S[-2],'Jdet',np.linalg.det(J0)/(ra*rt),'kappa',contract,'off',off,flush=True)
 return contract

def eight_mode_screen():
 d,dp,dm,F,G,c,eta=trig_parts('stripe')
 m0=d+dp+dm
 u,e,v=svd(m0)
 margin=e[-9]-84*sin(.15)-84*sin(3*.1275/2)
 assert margin>2.20
 print('eighth ninth and certified high block margin',e[-8],e[-9],margin,flush=True)
if __name__=='__main__':
 eight_mode_screen()
 assert cover('checker',[(0,.1275)])
 assert cover('stripe',[(0,.120939374456998),(.120989374456998,.126731291899016),(.126781291899016,.1275)])
 assert cover('checker',[(0,1)],'linear')
 for p,a,t in roots[:2]:
  assert newton_box(p,a,t)<.481
  assert cover(p,[(a-2.5e-5,a+2.5e-5)],arcs=[(-pi,t-1e-4),(t+1e-4,pi)])

