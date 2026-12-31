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
tri=list(it.combinations(range(4),3))
C=np.vstack((-np.ones(4),np.eye(4)))
def angles(s):
 out=np.zeros(4,dtype=np.result_type(s))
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
x=np.zeros(4);y=np.array([.03,-.04,.04,.01])
base=angles(s0(x));assert np.max(abs(base-np.arccos(1/4)))<1e-13
out=[]
for z in (0,.001,.003,.01,.03):
 A=jac(x,z);B=jac(y,z);M=np.column_stack((A,B)); sv=np.linalg.svd(M,compute_uv=False); svA=np.linalg.svd(A,compute_uv=False)
 a=D(x,z);b=D(y,z)
 assert z==0 or sv[-1]>1e-7
 # choose translation of x and correlated minimal y shift to preserve seam (locally)
 step=np.array([.01,-.01,.005,0]); residual=D(x+step,z)+b-a-b
 if z:
  dy=-np.linalg.solve(B,A@step); after=D(x+step,z)+D(y+dy,z)-a-b
  from scipy.optimize import root
  sol=root(lambda w:D(x+step,z)+D(w,z)-a-b,y+dy,tol=1e-9)
  assert sol.success or np.linalg.norm(sol.fun)<1e-10
  after2=np.linalg.norm(sol.fun)
 else: dy=np.zeros(4);after=residual;after2=np.linalg.norm(residual)
 out.append(dict(z=z,angle_shift=(a+b-2*base).tolist(),sv=sv.tolist(),single_sv=svA.tolist(),uncorr=np.linalg.norm(residual),linear_correct=np.linalg.norm(after),nonlinear_correct=after2,action=F(x,cfit(x,z))+F(y,cfit(y,z))))
# Exact mixed derivative at center for triangle 012, dλ3=1, dλ0=-1.
import sympy as S
c,u,t,vv=S.symbols('c u t v');s=[S.Rational(2,5)+c+u,S.Rational(2,5)+c,S.Rational(2,5)+c,S.Rational(2,5)+c-u,S.Rational(2,5)+c]
total=0
for omit in (3,4):
 z=[s[i] for i in range(5) if i!=omit];G=S.Matrix(4,4,lambda i,j:(z[i]+z[j]-1+int(i==j))/2);C=S.Matrix([[-1]*4]+S.eye(4).tolist())
 Q=G.subs({c:0,u:0}).inv();Gc=G.diff(c);Gu=G.diff(u)
 H=C*Q*C.T;hc=C*(-Q*Gc*Q)*C.T;hu=C*(-Q*Gu*Q)*C.T;hcu=C*(Q*Gc*Q*Gu*Q+Q*Gu*Q*Gc*Q)*C.T
 Ht=lambda i,j:H[i,j]+t*hc[i,j]+vv*hu[i,j]+t*vv*hcu[i,j]
 total+=S.diff(S.acos(-Ht(0,4)/S.sqrt(Ht(0,0)*Ht(4,4))),t,vv).subs({t:0,vv:0})
assert S.simplify(total+25*S.sqrt(15))==0
coef=25*np.sqrt(15)/np.sqrt(125*np.sqrt(5));limit=coef*np.sqrt([3.6,2,2,2]);assert np.max(abs(np.array(out[1]['single_sv'])/.001-limit))<.03
print(json.dumps(dict(results=out,mixed=str(S.simplify(total)),singular_over_z=limit.tolist()),indent=2))
