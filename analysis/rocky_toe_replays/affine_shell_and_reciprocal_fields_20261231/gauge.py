import numpy as np,json,itertools
from scipy.linalg import null_space, eigh
from scipy.optimize import brentq
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh
# Three hexagons in chain, shared edges 0-1 and 3-4.
faces=[[0,1,2,3,4,5],[1,0,6,7,8,9],[4,3,10,11,12,13]]
edges=sorted(set(tuple(sorted((u,v))) for f in faces for u,v in zip(f,f[1:]+f[:1])))
n=14;m=len(edges); B=np.zeros((n,m));C=np.zeros((m,3)); color={0:0}
for k,(u,v) in enumerate(edges):B[u,k]=1;B[v,k]=-1
for j,f in enumerate(faces):
 for u,v in zip(f,f[1:]+f[:1]):C[edges.index(tuple(sorted((u,v)))),j]=1 if u<v else -1
while len(color)<n:
 for u,v in edges:
  if u in color:color[v]=1-color[u]
  elif v in color:color[u]=1-color[v]
assert all(color[u]!=color[v] for u,v in edges)
assert np.max(abs(B@C))==0
Z=null_space(B); G=null_space(Z.T)
assert Z.shape==(m,3)
def band(h,A):
 H=np.diag([1-2*color[i] for i in range(n)]).astype(complex)
 Js=[];dds=[]
 for (u,v),a in zip(edges,A):
  z=h*np.exp(1j*a);H[u,v]=z;H[v,u]=z.conjugate()
  J=np.zeros_like(H);J[u,v]=1j*z;J[v,u]=-1j*z.conjugate();Js.append(J)
  X=np.zeros_like(H);X[u,v]=-z;X[v,u]=-z.conjugate();dds.append(X)
 return H,Js,dds
def e0(h,A):
 H,*_=band(h,A);return np.linalg.eigvalsh(H)[:n//2].sum()
def response(h,A):
 H,Js,dds=band(h,A); eig,U=eigh(H);o=U[:,:n//2];u=U[:,n//2:]
 D=(eig[n//2:,None]-eig[None,:n//2]).ravel()
 j=np.array([(u.conj().T@x@o).ravel() for x in Js])
 den=np.array([(u.conj().T@np.diag(np.eye(n)[i])@o).ravel() for i in range(n)])
 diam=np.diag([np.trace(o.conj().T@x@o).real for x in dds])
 mat=lambda coeff:(j*coeff[None,:])@j.conj().T
 K=diam-2*mat(1/D).real
 def M(w):return 2*mat(1/(D*(D*D-w*w))).real
 ward=np.max(abs(B@j+1j*D*den))
 berry=2*mat(1/(D*D)).imag
 def eff(w):
  M0=M(w);return Z.T@M0@Z-Z.T@M0@G@np.linalg.solve(G.T@M0@G,G.T@M0@Z)
 return K,M,eff,D,ward,berry
def roots(h):
 K,M,eff,D,ward,berry=response(h,np.zeros(m)); Ks=Z.T@K@Z
 assert np.linalg.eigvalsh(Ks).min()>0
 freqs=np.sqrt(eigh(Ks,eff(0),eigvals_only=True))
 # sorted eigenvalues of K - omega² M, decreasing; each root.
 rt=[]
 for k in range(3):
  hi=min(.9*D.min(),2*freqs[k])
  rt.append(brentq(lambda w:np.linalg.eigvalsh(Ks-w*w*eff(w))[k],0,hi,xtol=1e-13))
 pred=np.sqrt(np.sort(np.linalg.eigvalsh(C.T@C))*1.5)*h*h
 # exact compact phase inertia: A=Z a, phi=C.T@Z a.
 J=C.T@Z
 invmass=J@np.linalg.inv(eff(0))@J.T
 return K, M,eff, {'h':h,'ward':float(ward),'K_gradient_residual':float(np.max(abs(K@B.T))),'berry_zero_flux':float(np.max(abs(berry))),'mass_leading_relative_error':float(np.linalg.norm(M(0)/(h*h/4)-np.eye(m),2)),'K_leading_relative_error':float(np.linalg.norm(K/(3*h**6/8)-C@C.T,2)/np.linalg.norm(C@C.T,2)),'matter_threshold':float(D.min()),'adiabatic_frequencies':freqs.tolist(),'dynamic_frequencies':rt,'leading_frequencies':pred.tolist(),'invmass':invmass.tolist()}
def compact(h,N,invmass,cut):
 # supplied compact low-frequency rotor truncation with N identical matter copies.
 # Leading Wilson potential -N*J*sum cos(phi), independent of constant shift.
 J=3*h**6/8*N; A=np.array(invmass)/N
 labels=list(itertools.product(range(-cut,cut+1),repeat=3));idx={r:i for i,r in enumerate(labels)};lr=np.array(labels)
 diag=.5*np.einsum('bi,ij,bj->b',lr,A,lr)
 rr=[];cc=[]
 for i,r in enumerate(labels):
  for j in range(3):
   for s in [-1,1]:
    t=list(r);t[j]+=s;t=tuple(t)
    if t in idx:rr.append(idx[t]);cc.append(i)
 H=diags(diag)-J/2*coo_matrix((np.ones(len(rr)),(rr,cc)),shape=(len(labels),)*2).tocsr()
 ev,U=eigsh(H,k=4,which='SA',tol=1e-10,v0=np.ones(len(labels)))
 oo=np.argsort(ev);ev=ev[oo];u=U[:,oo[0]]
 cos=float(sum(u[i]*u[idx[tuple(r[k]+(k==j) for k in range(3))]] for i,r in enumerate(labels) for j in range(3) if r[j]<cut)/3)
 gap=ev[1]-ev[0]
 # certified free kinetic lower bound independent of cut (|n|>=1)
 bare=.5*np.linalg.eigvalsh(A).min()
 return {'copies':N,'cut':cut,'dim':len(labels),'gap':float(gap),'cos_phi_mean':cos,'uniform_weight':float(u[idx[(0,0,0)]]**2),'free_gap_lower':float(bare),'gap_lower_bound':float(bare-6*J),'norm_potential_bound':float(3*J),'energy':float(ev[0])}
def main():
 rng=np.random.default_rng(2); out=[]; kfd=0; dyn=[]
 for h in [.04,.08,.15,.25,.35]:
  K,M,eff,x=roots(h);out.append(x)
  # finite differences at zero holonomy and nonzero phase: scalar curvature; Ward exact every configuration.
  for A in [np.zeros(m),rng.normal(0,.2,m)]:
   KK,MM,EE,DD,ww,bb=response(h,A)
   a=rng.normal(size=m);a/=np.linalg.norm(a);s=0.0003
   fd=(e0(h,A+s*a)+e0(h,A-s*a)-2*e0(h,A))/s**2
   kfd=max(kfd,abs(fd-a@KK@a));assert ww<1e-11
   dyn.append({'h':h,'flux_norm':float(np.linalg.norm(A)),'berry_max':float(np.max(abs(bb))),'ward':float(ww),'gradient':float(np.max(abs(KK@B.T)))})
  if h in [.08,.15,.25]:
   x['compact']=[compact(h,N,x['invmass'],4) for N in [1,100,10000,100000]]
   # at high localization repeat larger basis; energy comparison not always converged at cut4
   x['compact'].append(compact(h,10000,x['invmass'],7))
 print(json.dumps({'vertices':n,'edges':m,'cycle_gram':(C.T@C).tolist(),'results':out,'hessian_fd_max_abs':kfd,'nonflat_controls':dyn},indent=2))
if __name__=='__main__':main()
