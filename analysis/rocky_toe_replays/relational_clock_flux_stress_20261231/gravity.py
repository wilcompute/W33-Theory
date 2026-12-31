import numpy as np,itertools as it,json
from scipy.linalg import null_space
from scipy.optimize import root
V=null_space(np.ones((1,5)))/np.sqrt(2);pairs=list(it.combinations(range(5),2));tri=list(it.combinations(range(5),3))
def vol(X):return abs(np.linalg.det(X[1:]-X[0]))/24
def grads(X):return np.vstack((-np.ones(4),np.eye(4)))@np.linalg.inv(X[1:]-X[0]).T
# Correct gradient row: map from physical coordinates x = row t @ (X[1:]-X[0]); grad t rows=(X[1:]-X[0])^-T.
def row(X,lam):
 G=grads(X);Q=sum(np.outer(g,g)/l for g,l in zip(G,lam))*vol(X)/2
 return np.trace(Q)*np.eye(4)/2-Q
def vec(A):return np.r_[np.diag(A),np.sqrt(2)*A[np.triu_indices(4,1)]]
# actual refined mesh: first center, then all five children centroids, then ten chosen grandchild interior points.
vertices=list(V)+[np.zeros(4)]
children=[tuple([5]+[j for j in range(5) if j!=i]) for i in range(5)]
grand={}
for i,F in enumerate(children):
 vertices.append(np.mean(np.array(vertices)[list(F)],axis=0));v=6+i
 grand[i]=[tuple([v]+[q for q in F if q!=omit]) for omit in F]
mesh=[g for vv in grand.values() for g in vv]
rows=[];limit=[];selected=[]
for i,j in pairs:
 # child i facet excluding boundary j lies on original child i/j shared tetrahedron. Grandchild containing that facet.
 F=children[i]; sub=grand[i][F.index(j)];X=np.array(vertices)[list(sub)]
 # node zero in this grandchild is the child centroid, opposite target inherited facet.
 lam=np.ones(5)*.2375;lam[0]=.05
 a=row(X,lam);rows.append(vec(a));g=grads(X)[0];g/=np.linalg.norm(g)
 limit.append(vec(np.eye(4)/2-np.outer(g,g)))
 selected.append((sub,lam.copy()))
 # split this actual distinct grandchild
 vertices.append(lam@X);new=len(vertices)-1;mesh.remove(sub);mesh.extend(tuple([new]+[q for q in sub if q!=omit]) for omit in sub)
A=np.array(rows);B=np.array(limit);assert np.linalg.matrix_rank(A)==10 and np.linalg.matrix_rank(B)==10
# exact tensor stress blindness from prior: single scalar n4
P=V[4]/np.sqrt(.4); blind=np.outer(P,P);sig=A@vec(blind)
# independent actual FE derivatives of single- and multi-scalar energies for each probe
def localenergy(X,lam,c,P):
 x=lam@X;d=np.sum((X-x)**2,axis=1)+c;E=0;N=np.zeros(P.shape[1],dtype=np.result_type(c));D=0;blocks=[]
 b=np.sum((X[:,None]-X[None,:])**2,axis=2)
 for omit in range(5):
  ids=[i for i in range(5) if i!=omit];z=d[ids];G=(z[:,None]+z[None,:]-b[np.ix_(ids,ids)])/2
  Q=np.linalg.inv(G)*np.sqrt(np.linalg.det(G))/24;u=X[ids]@P
  N+=np.ones(4)@Q@u;D+=Q.sum();blocks.append((Q,u))
 p=N/D;return sum(np.trace((u-p).T@Q@(u-p))/2 for Q,u in blocks)
rng=np.random.default_rng(13160);err=0
for sub,lam in selected:
 X=np.array(vertices)[list(sub)]
 for P in (V[4,:,None]/np.sqrt(.4),rng.normal(size=(4,3))):
  actual=localenergy(X,lam,1e-23j,P).imag/1e-23;expected=vec(row(X,lam))@vec(P@P.T);err=max(err,abs(actual-expected));assert abs(actual-expected)<1e-10
result=dict(vertices=len(vertices),cells=len(mesh),rank=10,sv=np.linalg.svd(A,compute_uv=False).tolist(),limit_sv=np.linalg.svd(B,compute_uv=False).tolist(),blind_response=sig.tolist(),max_direct_error=err)
cells=[g for v in grand.values() for g in v];X=np.array(vertices[:11]);ed=sorted(set(tuple(sorted(e)) for F in cells for e in it.combinations(F,2)));hinges=sorted(set(tuple(sorted(t)) for F in cells for t in it.combinations(F,3)))
orbits={e:0 if e[-1]==5 else (1 if e[0]==5 else 2) for e in ed if e[-1]>=5}
# fixed outer b, full Regge hinge gradient and global relaxed matter
def eval3(u):
 dtype=np.result_type(u);K=np.zeros((11,11),dtype=dtype);anglesum={t:0 for t in hinges};C=np.vstack((-np.ones(4),np.eye(4)))
 def length(i,j):
  if i==j:return 0.
  e=tuple(sorted((i,j)));return u[orbits[e]] if e in orbits else 1.
 for F in cells:
  R=np.array([[length(i,j) for j in F] for i in F]);G=(R[0,1:,None]+R[None,0,1:]-R[1:,1:])/2
  B=C@np.linalg.inv(G)@C.T
  K[np.ix_(F,F)]+=np.sqrt(np.linalg.det(G))/24*B
  for t in it.combinations(F,3):
   a,b=[i for i in range(5) if F[i] not in t];anglesum[tuple(sorted(t))]+=np.arccos(-B[a,b]/np.sqrt(B[a,a]*B[b,b]))
 vals=np.vstack((V,-np.linalg.solve(K[5:,5:],K[5:,:5]@V)));M=np.trace(vals.T@K@vals)/2
 gg=np.zeros(3,dtype=dtype);full={e:0 for e in orbits};maxdef=0
 for t,ang in anglesum.items():
  if max(t)<5:continue
  d=2*np.pi-ang;maxdef=max(maxdef,abs(d));es=list(it.combinations(t,2));ll=[length(*e) for e in es];a,b,c=ll;area=np.sqrt(2*a*b+2*a*c+2*b*c-a*a-b*b-c*c)/4
  for i,e in enumerate(es):
   if e in orbits:
    q=d*(sum(ll)-2*ll[i])/(16*area);gg[orbits[e]]+=q;full[e]+=q
 return gg,M,maxdef,vals
def mattergrad(u):return np.array([eval3(u+1e-23j*e)[1].imag/1e-23 for e in np.eye(3)])
flat=np.array([.4,np.sum(X[6]**2),np.sum((X[6]-X[1])**2)])
assert eval3(flat)[2]<1e-12
def force(u,k):return -eval3(u)[0]+k*mattergrad(u)
out=[]
def param(t,ab):return np.array([.4+ab[0],.4*t*t+ab[1],.4*t*t+.4-.2*t+ab[1]])
def radial(t,k):
 sol=root(lambda ab: np.array([[1,0,0],[0,1,1]])@force(param(t,ab),k),np.zeros(2),tol=1e-11)
 u=param(t,sol.x);f=force(u,k)
 return u,f,float(np.array([0,.8*t,.8*t-.2])@f)
for k in (.01,.1):
 vals=[]
 for t in np.linspace(.04,.235,10):
  u,f,g=radial(t,k);vals.append([t,g/k**2,float(np.linalg.norm(np.array([[1,0,0],[0,1,1]])@f))])
 out.append(dict(k=k,scan=vals))
result['symmetric_sourced']=out
def exact_rank():
 import sympy as S,itertools as it
 X=[S.eye(4)[:,i] for i in range(4)]+[S.zeros(4,1)];X.append(sum(X,S.zeros(4,1))/5)
 children=[[5]+[j for j in range(5) if j!=i] for i in range(5)]
 G=(S.eye(4)+S.ones(4))/2;Gi=G.inv();rows=[]
 for i in range(5):X.append(sum([X[j] for j in children[i]],S.zeros(4,1))/5)
 for i,j in it.combinations(range(5),2):
  F=[6+i]+[a for a in children[i] if a!=j];B=S.Matrix.hstack(*[X[a]-X[F[0]] for a in F[1:]])
  grads=S.Matrix.vstack(-S.ones(1,4),S.eye(4))*B.inv()
  lam=[S.Rational(1,20)]+[S.Rational(19,80)]*4
  Q=sum([grads[k,:].T*grads[k,:]/lam[k] for k in range(5)],S.zeros(4,4))
  K=S.trace(Gi*Q)*G/2-Q;rows.append([K[a,b] for a in range(4) for b in range(a,4)])
 M=S.Matrix(rows);assert M.rank()==10
 return str(S.factor(M.det()))
result["rational_determinant"]=exact_rank()
Z=np.array(vertices[:11]);Z[5]=np.array([7/30]*4+[1/15])@V
for i,F in enumerate(children):Z[6+i]=np.mean(Z[list(F)],axis=0)
R=np.array([vec(row(Z[list(F)],lam)) for F,lam in selected])
assert np.linalg.matrix_rank(R)==10
result["blind_geometry_repair"]=dict(sv=np.linalg.svd(R,compute_uv=False).tolist(),single_scalar_response=(R@vec(blind)).tolist())
print(json.dumps(result,indent=2))
