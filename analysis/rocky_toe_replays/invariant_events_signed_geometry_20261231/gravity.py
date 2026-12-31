import numpy as np,itertools as it,json
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.linalg import null_space
V=null_space(np.ones((1,5)))/np.sqrt(2)
pairs=list(it.combinations(range(5),2))
def deficit(s):
 out=np.zeros(10,dtype=np.result_type(s))
 for omit in range(5):
  face=[i for i in range(5) if i!=omit]; z=s[face]
  G=(z[:,None]+z[None,:]-1+np.eye(4))/2
  inv=np.linalg.inv(G)
  for k,(i,j) in enumerate(pairs):
   if omit in (i,j):continue
   a,b=[v for v in range(4) if face[v] not in (i,j)]
   out[k]+=np.arccos(-inv[a,b]/np.sqrt(inv[a,a]*inv[b,b]))
 return 2*np.pi-out
def grad(s):
 g=np.zeros(5,dtype=np.result_type(s))
 for (i,j),d in zip(pairs,deficit(s)):
  # area²=(2sisj+2si+2sj-si²-sj²-1)/16
  A=np.sqrt(2*s[i]*s[j]+2*s[i]+2*s[j]-s[i]**2-s[j]**2-1)/4
  g[i]+=d*(s[j]+1-s[i])/(16*A);g[j]+=d*(s[i]+1-s[j])/(16*A)
 return g
tri=list(it.combinations(range(5),3)) 
C=np.vstack((-np.ones(4),np.eye(4)))
def angles(s):
 out=np.zeros(10,dtype=np.result_type(s))
 for omit in range(5):
  face=[i for i in range(5) if i!=omit]; z=s[face]
  G=(z[:,None]+z[None,:]-1+np.eye(4))/2
  H=C@np.linalg.inv(G)@C.T
  for k,t in enumerate(tri):
   if omit in t:continue
   a=0;b=1+next(j for j,i in enumerate(face) if i not in t)
   out[k]+=np.arccos(-H[a,b]/np.sqrt(H[a,a]*H[b,b]))
 return out
def s0(x): return np.sum((V-x)**2,axis=1)
def F(x,c): return quad(lambda w:sum(grad(s0(x)+w)),0,c,epsabs=2e-14)[0]
def cfit(x,z): return 0. if z==0 else brentq(lambda c:F(x,c)-z*z/2,1e-10,.03,xtol=1e-15)
def D(x,z):
 c=cfit(x,z);return angles(s0(x)+c)
def jac(x,z):return np.column_stack([(D(x+e*1e-4,z)-D(x-e*1e-4,z))/2e-4 for e in np.eye(4)])
common=[j for j,t in enumerate(tri) if 4 not in t]
shared=[j for j,e in enumerate(pairs) if 4 not in e]
base=np.arccos(1/4)
def response(x,z):
 c=cfit(x,z);s=s0(x)+c;ang=angles(s);de=deficit(s)
 # coarse momentum difference: exterior hinge angle difference times area gradient, plus internal hinge deficits
 p=np.zeros(10)
 for j,(i,k) in enumerate(pairs):
  p[j]=sum((base-a)/(4*np.sqrt(3)) for t,a in zip(tri,ang) if i in t and k in t)
  area=np.sqrt(2*s[i]*s[k]+2*s[i]+2*s[k]-s[i]**2-s[k]**2-1)/4
  p[j]+=de[j]*(s[i]+s[k]-1)/(16*area)
 lam=.2+2*V@x;hcc=(.4-x@x)/(2*np.sqrt(5)*np.prod(lam))
 expect=-np.array([lam[i]*lam[k] for i,k in pairs])*np.sqrt(hcc)*z
 return ang[common],p,expect, np.linalg.norm(grad(s))
def jac2(x,z):
 def r(w):
  a,b,_,_=response(w,z);return np.r_[a,b]
 return np.column_stack([(r(x+1e-4*e)-r(x-1e-4*e))/2e-4 for e in np.eye(4)])
x=np.zeros(4);y=np.array([.03,-.04,.04,.01]);out=[]
for z in (0,.001,.003,.01,.03):
 a,p,e,ps=response(x,z);b,q,f,qs=response(y,z)
 AA=jac2(x,z); BB=jac2(y,z); CC=np.column_stack((AA[:4],BB[:4]))
 M=np.column_stack((AA[4:][shared],BB[4:][shared])); C0=null_space(CC,rcond=1e-7)
 sv=np.linalg.svd(M@C0,compute_uv=False)
 step=np.array([.01,-.01,.005,0]);aa,pp,*_=response(x+step,z)
 if z:
  from scipy.optimize import root
  ys=root(lambda w:response(w,z)[0]+aa-a-b,y-np.linalg.solve(BB[:4],AA[:4]@step),tol=1e-9)
  assert np.linalg.norm(ys.fun)<1e-10
  bb,qq,*_=response(ys.x,z)
  assert np.linalg.norm((pp+qq-p-q)[shared])>1e-8
 else: bb,qq=b,q
 out.append(dict(z=z,leading_error=float(np.linalg.norm(p-e)),bulk_grad=ps,shared_angle_defect=float(np.linalg.norm(aa+bb-a-b)),shared_p_defect=float(np.linalg.norm((pp+qq-p-q)[shared])),restricted_singular=sv.tolist(),full_p_jac_singular=np.linalg.svd(AA[4:],compute_uv=False).tolist()))
print(json.dumps(out,indent=2))
