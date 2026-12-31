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
from scipy.optimize import brentq
def matter(s,fields=V,b=None):
 if b is None:b=np.ones((5,5))-np.eye(5)
 blocks=[];N=np.zeros(fields.shape[1],dtype=np.result_type(s,b));D=0
 for omit in range(5):
  ids=[i for i in range(5) if i!=omit];z=s[ids]; G=(z[:,None]+z[None,:]-b[np.ix_(ids,ids)])/2
  Q=np.linalg.inv(G)*np.sqrt(np.linalg.det(G))/24; u=fields[ids]
  N+=np.ones(4)@Q@u;D+=Q.sum();blocks.append((Q,u))
 phi=N/D;E=sum(np.trace((u-phi).T@Q@(u-phi))/2 for Q,u in blocks)
 return E,phi,D
def mg(s,fields=V):
 return np.array([matter(s+1e-23j*e,fields)[0].imag/1e-23 for e in np.eye(5)])
def total(s,k,sign=1,fields=V):return sign*grad(s)+k*mg(s,fields)
rng=np.random.default_rng(13159);v0=np.sqrt(5)/96
normals=V/np.sqrt(.4)
def coeff(P):
 T=P@P.T;return .8*v0*(np.trace(T)/2-np.einsum('ia,ab,ib->i',normals,T,normals))
def sample(lam,P):
 x=lam@V;s=np.sum((V-x)**2,axis=1);hcc=(.4-x@x)/(2*np.sqrt(5)*np.prod(lam))
 m=mg(s,V@P).sum();target=np.sum(coeff(P)/lam)
 assert abs(m-target)<2e-11*max(1,abs(target))
 assert abs(matter(s,V@P)[0]-.5*v0*np.trace(P@P.T))<1e-12
 return hcc,m
maxerr=0;div=[]
for r in (1,2,4):
 for i in range(20):
  P=rng.normal(size=(4,r));a=coeff(P);j=np.argmax(abs(a)); assert sum(a)>0
  for v in (.05,.02,.01):
   lam=np.ones(5)*(1-v)/4;lam[j]=v;H,m=sample(lam,P);val=m*m/H
   div.append(dict(r=r,v=v,value=val,v_value=v*val))
# Exact blind single scalar: P=n4, λ4=1/15, λother=7/30.
P=normals[4,:,None];fields=V@P;lam=np.array([7/30]*4+[1/15]);x=lam@V;s=np.sum((V-x)**2,axis=1)
H,m=sample(lam,P);assert abs(m)<1e-12
a=coeff(P);w=(-a/lam**2)@(2*V)
J=np.column_stack((2*(x-V),np.ones(5)))
out=[]
for sign in (-1,1):
 for k in (.01,.1,1.):
  e=1e-6
  G=np.column_stack([sign*grad(s+1e-23j*f).imag/1e-23+k*(mg(s+e*f,fields)-mg(s-e*f,fields))/(2*e) for f in np.eye(5)])
  M=J.T@G@J;rad=M[-1,-1]; eff=M[:4,:4]-np.outer(M[:4,-1],M[-1,:4])/rad
  expected=-k*k*np.outer(w,w)/rad
  assert np.linalg.norm(total(s,k,sign,fields))<1e-10 and np.linalg.norm(M[:4,-1]-k*w)<1e-4
  assert np.linalg.norm(eff-expected)<1e-6
  out.append(dict(sign=sign,k=k,deficit=float(np.max(abs(deficit(s)))),gradient=float(np.linalg.norm(total(s,k,sign,fields))),phi=float(matter(s,fields)[1][0]),energy=float(matter(s,fields)[0]),radial=rad,cross=float(np.linalg.norm(M[:4,-1])),effective_eigenvalues=np.linalg.eigvalsh(eff).tolist(),expected_nonzero=-k*k*(w@w)/rad))
print(json.dumps(dict(random_controls=len(div),div_examples=div[:3],blind_lambda=lam.tolist(),blind_coeff=a.tolist(),blind_Mc=m,blind_cross_norm=float(np.linalg.norm(w)),blind=out),indent=2))
