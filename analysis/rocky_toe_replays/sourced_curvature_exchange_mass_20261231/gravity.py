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
x=np.zeros(4);s=np.full(5,.4)
hcc=125*np.sqrt(5);ms=mg(s).sum()
rows=[]
for sign in (1,-1):
 for k in (.01,.03,.1,.3,1.):
  c=brentq(lambda c:total(s+c,k,sign).sum(),-.02,.02,xtol=1e-15)
  S=s+c;g=total(S,k,sign); assert np.linalg.norm(g)<1e-10
  J=np.column_stack((-2*V,np.ones(5)))
  e=2e-5; H=np.column_stack([sign*grad(S+1e-23j*a).imag/1e-23+k*(mg(S+e*a)-mg(S-e*a))/(2*e) for a in np.eye(5)])
  HH=J.T@H@J;ev=np.linalg.eigvalsh(HH[:4,:4])
  # boundary momentum at stationary regular symmetric data via Euler homogeneity and direct angle derivatives
  tri=list(it.combinations(range(5),3)); ext=np.zeros(10);C=np.vstack((-np.ones(4),np.eye(4)))
  for omit in range(5):
   ids=[i for i in range(5) if i!=omit]; zz=S[ids]; G=(zz[:,None]+zz[None,:]-1+np.eye(4))/2; B=C@np.linalg.inv(G)@C.T
   for j,t in enumerate(tri):
    if omit in t:continue
    v=1+next(k for k,i in enumerate(ids) if i not in t);ext[j]+=np.arccos(-B[0,v]/np.sqrt(B[0,0]*B[v,v]))
  pg=[];pm=[]
  for j,(i,l) in enumerate(pairs):
   area=np.sqrt(2*S[i]*S[l]+2*S[i]+2*S[l]-S[i]**2-S[l]**2-1)/4
   pg.append(sum((np.pi-a)/(4*np.sqrt(3)) for t,a in zip(tri,ext) if i in t and l in t)+deficit(S)[j]*(S[i]+S[l]-1)/(16*area))
   bb=np.ones((5,5),complex)-np.eye(5);bb[i,l]+=1e-23j;bb[l,i]+=1e-23j;pm.append(matter(S,b=bb)[0].imag/1e-23)
  act=sign*(10*np.sqrt(3)/4*(np.pi-np.arccos(.25))+quad(lambda u:sum(grad(s+u)),0,c)[0])+k*matter(S)[0]
  pb=sign*np.array(pg)+k*np.array(pm);assert np.max(abs(pb-act/10))<1e-12
  rows.append(dict(action=act,boundary_momentum=pb.tolist(),sign=sign,k=k,c=c,linear=-k*ms/(sign*hcc),max_deficit=float(np.max(abs(deficit(S)))),grad_norm=np.linalg.norm(g),phi_norm=np.linalg.norm(matter(S)[1]),tangent_eigs=ev.tolist(),radial=HH[-1,-1],cross_norm=np.linalg.norm(HH[:4,-1]),matter_energy=matter(S)[0],gravity_gradient=grad(S).tolist(),matter_gradient=(k*mg(S)).tolist()))
flat=[]
for t in (0,.002,.01,.03,.06):
 xx=np.array([t,0,0,0]);lam=.2+2*V@xx; ss=np.sum((V-xx)**2,axis=1)
 mc=mg(ss).sum();expected=np.sqrt(5)/120*np.sum(1/lam)
 assert abs(mc-expected)<1e-12 and abs(matter(ss)[0]-np.sqrt(5)/48)<1e-12
 flat.append(dict(t=t,mc=mc,expected=expected,energy=matter(ss)[0]))
pred=5*ms*ms/(2*hcc)
assert abs(rows[0]['tangent_eigs'][0]/.01**2-pred)<2e-5
print(json.dumps(dict(source_at_flat=ms,tangent_coefficient=pred,flat=flat,rows=rows),indent=2))
