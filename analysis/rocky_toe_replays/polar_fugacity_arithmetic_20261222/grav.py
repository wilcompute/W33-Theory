import numpy as np, sympy as S
from scipy.optimize import linprog
from scipy.linalg import qr
from itertools import product,permutations
from collections import defaultdict
from math import isqrt,prod
from fractions import Fraction as F
import json
def orbits(R):
 out=[]
 for x in range(R+1):
  for y in range(x,R+1):
   z2=R*R-x*x-y*y
   if z2<y*y:break
   z=isqrt(z2)
   if z*z==z2:out.append((x,y,z))
 return out
def pts(o):return sorted({tuple(a*b for a,b in zip(p,s)) for p in permutations(o) for s in product([-1,1],repeat=3)})
def oddf(n):return prod(range(n,0,-2))
def moment(a,b,c):return S.Rational(oddf(2*a-1)*oddf(2*b-1)*oddf(2*c-1),oddf(2*(a+b+c)+1))
def design(R,t):
 O=orbits(R);n=len(O)
 # generators e2=x²y²+y²z²+z²x², e3=x²y²z²; degree 4,6.
 inds=[(a,b) for a in range(t//2+1) for b in range(t//3+1) if 2*a+3*b<=t]
 def targ(a,b):
  val=0
  from math import factorial
  for i in range(a+1):
   for j in range(a-i+1):
    k=a-i-j
    val+=factorial(a)//(factorial(i)*factorial(j)*factorial(k))*moment(i+k+b,i+j+b,j+k+b)
  return val
 A=S.Matrix([[S.Rational((x*x*y*y+y*y*z*z+z*z*x*x)**a*(x*y*z)**(2*b),R**(4*a+6*b)) / targ(a,b) for x,y,z in O] for a,b in inds])
 # above entries normalized; choose numerically well-conditioned independent columns
 X=np.asarray(A,dtype=float);m=X.shape[0]
 z=linprog([0]*n+[-1],A_ub=np.column_stack((-np.eye(n),np.ones(n))),b_ub=np.zeros(n),A_eq=np.column_stack((X,np.zeros(m))),b_eq=np.ones(m),bounds=(0,None),method='highs')
 assert z.success
 _,_,perm=qr(X,pivoting=True);piv=list(map(int,perm[:m]));free=list(map(int,perm[m:]))
 w=[S.Rational(0)]*n
 for j in free:w[j]=S.Rational(str(z.x[j])).limit_denominator(10**8)
 residual=S.ones(m,1)-A[:,free]*S.Matrix([w[i] for i in free]) if free else S.ones(m,1)
 sol=A[:,piv].inv()*residual
 for j,v in zip(piv,sol):w[j]=v
 assert all(x>0 for x in w) and A*S.Matrix(w)==S.ones(m,1)
 # verify every even monomial up to degree 2t, signed odd trivially zero
 M=0
 for a in range(t+1):
  for b in range(a,t+1):
   for c in range(b,t+1):
    if a+b+c>t:continue
    val=sum(wi*sum(S.Rational(p[0]**(2*a)*p[1]**(2*b)*p[2]**(2*c),R**(2*(a+b+c))) for p in permutations(o))/6 for wi,o in zip(w,O))
    assert val==moment(a,b,c);M+=1
 P=[p for o in O for p in pts(o)];weights=[float(wi)/len(pts(o)) for wi,o in zip(w,O) for _ in pts(o)]
 # generator collision rank using one anchor per pair group
 groups=defaultdict(list)
 for i,a in enumerate(P):
  for j in range(i+1,len(P)):
   b=P[j];groups[tuple(x+y for x,y in zip(a,b))].append((i,j))
 npt=len(P); basis={};prime=1000003; nr=0;nt=0
 for G in groups.values():
  nt+=len(G)*(len(G)-1)//2
  if len(G)<2:continue
  a,b=G[0]
  for c,d in G[1:]:
   nr+=1
   if len(basis)==npt-4:continue
   v=np.zeros(npt,dtype=np.int64);v[[a,b]]+=1;v[[c,d]]-=1
   for k in sorted(basis):
    if v[k]:v=(v-v[k]*basis[k])%prime
   I=np.flatnonzero(v)
   if I.size:
    k=int(I[0]);basis[k]=v*pow(int(v[k]),-1,prime)%prime
 assert len(basis)<=npt-4
 H=np.zeros((npt,npt))
 for G in groups.values():
  ng=len(G)
  if ng<2:continue
  # disjoint pairs in one total-momentum class
  ids=np.asarray(G).ravel()
  H[np.ix_(ids,ids)]-=1
  for a,b in G:H[np.ix_([a,b],[a,b])]+=ng
 W=np.array(weights)
 C=H/np.sqrt(W[:,None]*W[None,:]);C/=np.trace(C)/(npt-4)
 eig=np.linalg.eigvalsh(C)
 assert np.max(np.abs(eig[:4]))<1e-8 and eig[4]>1e-8
 gap=float(eig[4]);burst=float(np.log(1e6)/gap)
 dat=dict(R=R,t=2*t,n=npt,orbits=len(O),positive_min_weight=min(map(float,w)),moments=M,collision_rank=len(basis),extra_invariants=npt-4-len(basis),reactions=nt,anchor_reactions=nr,weights=[(o,str(wi)) for o,wi in zip(O,w)],gap=gap,burst_1e6=burst,top_rate=float(eig[-1]))
 return dat,np.asarray(P)/R,W
def resp(V,w,k,omega,sigma,n,e1,e2,mode):
 phi=np.column_stack((np.ones(len(V)),np.sqrt(3)*V))
 d=1/(sigma+1+1j*(k*(V@n)-omega))
 if mode=="cross":u=(V@e1)*(V@e2)
 elif mode=="plus":u=((V@e1)**2-(V@e2)**2)/2
 elif mode=="scalar":u=np.ones(len(V))
 else:u=V@e1
 a=phi.T@(w*d*u)
 y=np.linalg.solve(np.eye(4)-phi.T@((w*d)[:,None]*phi),a)
 return np.sum(w*u*u*d)+np.dot(a,y)
# Rotation normal [1,2,3]/sqrt14, orthogonal transverse.
ez=np.array([0.,0.,1.]);ex=np.array([1.,0.,0.]);ey=np.array([0.,1.,0.])
nz=np.array([1.,2.,3.])/np.sqrt(14);nx=np.cross(ez,nz);nx/=np.linalg.norm(nx);ny=np.cross(nz,nx)
# numerical continuum reference, not exact; compare with direct orientational invariance
z,w0=np.polynomial.legendre.leggauss(120);phi=np.arange(240)*2*np.pi/240
VV=np.stack((np.sqrt(1-z[:,None]**2)*np.cos(phi),np.sqrt(1-z[:,None]**2)*np.sin(phi),np.broadcast_to(z[:,None],(120,240))),axis=-1).reshape(-1,3)
ww=np.repeat(w0/(2*240),240)
results=[]
for R,t in [(9,4),(27,5),(45,7),(63,9)]:
 dat,V,w=design(R,t)
 vals=[];refcheck=0
 for k in [.2,.5,1,2]:
  errors=[];rot=[]
  for om in [0,.3,1.1]:
   for mode in ["cross","plus","scalar","vector"]:
    a=resp(V,w,k,om,.1,ez,ex,ey,mode);b=resp(V,w,k,om,.1,nz,nx,ny,mode)
    a0=resp(VV,ww,k,om,.1,ez,ex,ey,mode);b0=resp(VV,ww,k,om,.1,nz,nx,ny,mode)
    errors.extend([abs(a-a0),abs(b-b0)]);rot.append(abs(a-b));refcheck=max(refcheck,abs(a0-b0))
  vals.append(dict(k=k,max_absolute_error=max(errors),max_rotation_difference=max(rot)))
 dat.update(response=vals,continuum_rotation_control=refcheck);results.append(dat)
print(json.dumps(results,indent=2))
