"""Selection of generalized quadrangle incidence by positive vacuum plus loop penalty."""
import json,math
from fractions import Fraction as F
from pathlib import Path
from itertools import product,combinations
import numpy as np
from vacuum import plane,random_regular,connected
def symplectic(q):
 P=[x for x in product(range(q),repeat=4) if next((a for a in x if a),0)==1]
 ix={p:i for i,p in enumerate(P)};L=set()
 for i,j in combinations(range(len(P)),2):
  u,v=np.array(P[i]),np.array(P[j]);b=(u[0]*v[2]+u[1]*v[3]-u[2]*v[0]-u[3]*v[1])%q
  if b:continue
  members=set()
  for s,t in product(range(q),repeat=2):
   if not (s or t):continue
   a=(s*u+t*v)%q;k=next(x for x in a if x);a=tuple(a*pow(int(k),-1,q)%q);members.add(ix[a])
  assert len(members)==q+1;L.add(tuple(sorted(members)))
 L=sorted(L);B=np.zeros((len(P),len(L)),dtype=np.int64)
 for k,line in enumerate(L):B[list(line),k]=1
 assert B.shape==(len(P),len(P)) and connected(B)
 return B
def coeff(d,m,h):
 a=2*(d-1);b=d*d
 f=lambda x:math.sqrt(m*m+h*h*x);fp=lambda x:h*h/(2*f(x))
 # Newton nodes 0,a,a,b.
 c0=f(0);c1=(f(a)-f(0))/a;c2=(fp(a)-c1)/a;c3=(f(b)-c0-c1*b-c2*b*(b-a))/(b*(b-a)**2)
 return c0,c1-a*c2+a*a*c3,c2-2*a*c3,c3
def cert_interval(d,m,w):
 # rational sqrt enclosures and interval arithmetic; no floating sign decisions.
 a=2*(d-1);b=d*d;q=10**12
 def sqrt_interval(x):
  n=math.isqrt(x*q*q);return F(n,q),F(n+1,q)
 def plus(x,y):return x[0]+y[0],x[1]+y[1]
 def neg(x):return -x[1],-x[0]
 def sub(x,y):return plus(x,neg(y))
 def scale(x,k):
  return (x[0]*k,x[1]*k) if k>=0 else (x[1]*k,x[0]*k)
 def cf(m):
  z0=(F(m),F(m));za=sqrt_interval(m*m+a);zb=sqrt_interval(m*m+b)
  fp=(F(1,2)/za[1],F(1,2)/za[0])
  c1=scale(sub(za,z0),F(1,a));c2=scale(sub(fp,c1),F(1,a))
  c3=scale(sub(sub(sub(zb,z0),scale(c1,b)),scale(c2,b*(b-a))),F(1,b*(b-a)**2))
  return sub(c2,scale(c3,2*a)),c3
 pb=cf(1);pf=cf(m);p2=sub(pb[0],scale(pf[0],w));p3=sub(pb[1],scale(pf[1],w))
 assert p2[0]>0 and p3[0]>0 and w*w*(1+b)**7<(m*m+b)**7
 return dict(d=d,mF=m,energy_scale=w,p2_interval=[float(x) for x in p2],p3_interval=[float(x) for x in p3],fourth_derivative_ratio_square_num=w*w*(1+b)**7,fourth_derivative_ratio_square_den=(m*m+b)**7)
def cost(B):
 n=len(B);d=int(B.sum(0)[0]);a=2*(d-1);b=d*d;n0=d*(b-a)
 assert np.all(B.sum(0)==d) and np.all(B.sum(1)==d)
 X=B@B.T;X2=X@X
 D2=int(np.trace(X2)-n*d*(2*d-1));D3=int(np.trace(X2@X)-n*d*(5*d*d-6*d+2))
 Y=(X-a*np.eye(n,dtype=np.int64))@B
 L=b*np.eye(n,dtype=np.int64)-X
 Q=int(np.sum(Y*(L@Y)))
 assert D2>=0 and D3>=0 and Q>=0
 if not D3:assert not D2
 # At equality, exact matrix relation certifies partial geometry.
 eq=not D3 and not Q
 if eq and connected(B):
  assert n==n0 and np.array_equal(X2-a*X,d*np.ones_like(X))
 eig=np.linalg.eigvalsh(X);out=[]
 for m,h in [(1,.5),(.2,1.),(2,1.)]:
  p0,p1,p2,p3=coeff(d,m,h);assert p2<0 and p3>0
  target=p0+p1*d+p2*d*(2*d-1)+p3*d*(5*d*d-6*d+2)
  actual=float(np.mean(np.sqrt(m*m+h*h*np.maximum(eig,0)))-p2*D2/n)
  c=5*h**8/(128*(m*m+h*h*b)**3.5) # -f''''/24 = 5 h^8/(128...).
  lower=p3*D3/n+c*Q/n
  assert actual-target+2e-11>=lower>=0
  if eq:assert abs(actual-target)<1e-11
  out.append(dict(m=m,h=h,short_square_penalty=-p2,target=target,actual=actual,energy_excess=actual-target,certified_lower_bound=lower))
 m,w={3:(4,21),4:(8,128),6:(16,512)}[d]
 pb=np.array(coeff(d,1.,1.));pf=np.array(coeff(d,float(m),1.));p0,p1,p2,p3=pb-w*pf
 ratio=w*((1+b)/(m*m+b))**3.5
 assert p2>0 and p3>0 and ratio<1
 target=p0+p1*d+p2*d*(2*d-1)+p3*d*(5*d*d-6*d+2)
 actual=float(np.mean(np.sqrt(1+np.maximum(eig,0))-w*np.sqrt(m*m+np.maximum(eig,0))))
 lower=p2*D2/n+p3*D3/n+(1-ratio)*5/(128*(1+b)**3.5)*Q/n
 assert actual-target+1e-9>=lower>=0
 if eq:assert abs(actual-target)<1e-9
 return dict(n=n,d=d,D2=D2,D3=D3,Q=Q,quadrangle_equality=eq,controls=out,competing_vacuum=dict(energy_excess=actual-target,certified_lower_bound=lower))
def phase_table():
 # A single mass ratio and species energy-weight variation selects three
 # different exact graph families. Sufficient intervals, not exhaustive phase diagram.
 out=[]
 for d,m,w in [(3,4,21),(4,8,128),(6,16,512)]:
  b=d*d;a=d-1;n0=d*d-d+1
  pg=np.array([a,b]);pweights=np.array([1-1/n0,1/n0])
  ng=d*(d*d-2*d+2);g=np.array([0,2*a,b]);gweights=np.array([1-(d-b/ng)/(2*a)-1/ng,(d-b/ng)/(2*a),1/ng])
  k=np.array([0,b]);kw=np.array([1-1/d,1/d])
  # For high fermion energy weight, Hermite at a,a,b: positive quadratic.
  def pp2(m):
   f=lambda x:math.sqrt(m*m+x)
   return (f(b)-f(a)-(b-a)/(2*f(a)))/(b-a)**2
  high=m**5+1
  assert pp2(1)-high*pp2(m)>0
  # At low weight 1, g''<=0 strictly.
  assert (1+b)**3 < (m*m+b)**3
  for weight,phase in [(1,'complete_bipartite'),(w,'generalized_quadrangle'),(high,'projective_plane')]:
   ef=lambda x,y:float(np.dot(y,np.sqrt(1+x)-weight*np.sqrt(m*m+x)))
   values=dict(complete_bipartite=ef(k,kw),generalized_quadrangle=ef(g,gweights),projective_plane=ef(pg,pweights))
   assert min(values,key=values.get)==phase
   out.append(dict(d=d,mF=m,weight=weight,selected=phase,energies=values))
 return out
def main():
 rows=[]
 for q in [2,3,5]:
  rows.append(dict(kind='W_symplectic',q=q,**cost(symplectic(q))))
  rows.append(dict(kind='PG_incidence',q=q,**cost(plane(q))))
  d=q+1
  for n in [d,d*d-d+1,d*(d*d-2*d+2)]:
   for j in range(3):rows.append(dict(kind='random_switch',q=q,sample=j,**cost(random_regular(n,d))))
 assert sum(r['quadrangle_equality'] for r in rows)==3
 out=dict(controls=rows,three_phase_controls=phase_table(),competing_vacuum_sign_certificates=[cert_interval(d,m,w) for d,m,w in [(3,4,21),(4,8,128),(6,16,512)]])
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print('Passed',len(rows), 'graphs')
if __name__=='__main__':main()
