"""Exact compact electric response sum-rule verifier; stdout JSON."""
import numpy as np, json
from scipy import sparse
from scipy.sparse.linalg import eigsh, cg, LinearOperator
from scipy.linalg import eigh
from itertools import product
from math import pi
rng=np.random.default_rng(20261229)

# Actual cube: 12 edges, 6 oriented face loops, cycle rank 5.
V=list(product(range(2),repeat=3)); edges=[]
for v in V:
 for i in range(3):
  if v[i]==0:
   w=list(v);w[i]=1;edges.append((v,tuple(w)))
C=[]
for i,j in [(0,1),(1,2),(2,0)]:
 k=3-i-j
 for val in [0,1]:
  vs=[0,0,0];vs[k]=val
  v0=tuple(vs);vs[i]=1;v1=tuple(vs);vs[j]=1;v2=tuple(vs);vs[i]=0;v3=tuple(vs)
  row=np.zeros(len(edges),dtype=int)
  for a,b in zip([v0,v1,v2,v3],[v1,v2,v3,v0]):
   if (a,b) in edges:row[edges.index((a,b))]+=1
   else:row[edges.index((b,a))]-=1
  C.append(row)
C=np.array(C); R=C[:5]@C[:5].T
z=np.rint(np.linalg.lstsq(C[:5].T,C.T,rcond=None)[0].T).astype(int)
assert np.array_equal(z@C[:5],C)
# spanning tree complement is integral cycle coordinate proof
parents={v:v for v in V}
def find(v):
 while parents[v]!=v:v=parents[v]
 return v
extra=[]
for i,(v,w) in enumerate(edges):
 a,b=find(v),find(w)
 if a!=b:parents[a]=b
 else:extra.append(i)
assert abs(round(np.linalg.det(C[:5,extra])))==1
F=np.linalg.qr(C[:5].T)[0][:,:2];assert np.max(abs(F.T@F-np.eye(2)))<1e-14
b=C@F
def cube(M,K):
 U=1.; L=2*M+1
 coords=np.array(list(product(range(-M,M+1),repeat=5)),dtype=int);N=len(coords)
 p=coords@C[:5]; E=p@F
 def shift(v):
  out=coords+v; ok=np.max(abs(out),axis=1)<=M
  dst=np.ravel_multi_index((out[ok]+M).T,[L]*5);src=np.where(ok)[0]
  return sparse.coo_matrix((np.ones(len(dst)),(dst,src)),shape=(N,N)).tocsr()
 cs=[]
 for v in z:
  S=shift(v);cs.append((S+S.T)*.5)
 H=sparse.diags(.5*np.sum(p*p,axis=1)+6*K)-K*sum(cs)
 e,w=eigsh(H,k=1,which="SA",tol=1e-11,v0=np.ones(N));e=e[0];w=w[:,0]
 D=H-sparse.eye(N)*e
 W=E*w[:,None];W-=w[:,None]*(w@W)
 DW=D@W; m1=W.T@DW; m3=DW.T@(D@DW)
 c=np.array([w@x@w for x in cs])
 m1ex=.5*K*b.T@np.diag(c)@b
 cw=np.array([x@w for x in cs])
 # each link derivative = sum_p C_{p,e} b_{p,i} cos(Bp) Omega
 gr=np.einsum('pe,pi,pn->eni',C,b,cw)
 m3ex=.5*U*K*K*np.einsum('eni,enj->ij',gr,gr)
 A=LinearOperator((N,N),matvec=lambda x:D@x+w*np.dot(w,x))
 X=[]
 for v in W.T:
  x,info=cg(A,v,rtol=2e-10,atol=1e-13,maxiter=3000)
  assert info==0,(N,K,info);X.append(x)
 mm=W.T@np.array(X).T
 twist=np.eye(2)-2*mm
 # independent second derivative of twisted ground energy
 t=.005
 fd=[]
 for k in range(2):
  q=sparse.diags(-t*E[:,k]+t*t/2)
  ee=eigsh(H+q,k=1,which="SA",tol=1e-11,v0=w,return_eigenvectors=False)[0]
  ef=eigsh(H-q+sparse.eye(N)*t*t,k=1,which="SA",tol=1e-11,v0=w,return_eigenvectors=False)[0]
  fd.append((ee+ef-2*e)/(t*t))
 fderr=np.max(abs(np.array(fd)-twist.diagonal()))
 m1err=np.max(abs(m1-m1ex));m3err=np.max(abs(m3-m3ex))
 # diamagnetic bound holds in full theory; allow small cutoff residual.
 assert m1err<2e-9 and fderr<.002 and np.min(np.linalg.eigvalsh(mm))>0
 assert np.min(np.linalg.eigvalsh(twist))>-1e-2
 return dict(M=M,N=N,K=K,E=float(e),magnetic_order=c.tolist(),inverse_moment=mm.tolist(),first_moment=m1.tolist(),third_moment=m3.tolist(),twist=twist.tolist(),twist_fd=fd,m1err=float(m1err),m3err=float(m3err),twist_fd_error=float(fderr),
  boundary_mass=float(np.sum(w[np.max(abs(coords),axis=1)==M]**2)))
cube_results=[cube(M,K) for K in [.3,1.5,3] for M in [2,3]]
# convergence at strongest tested coupling
cube_results.append(cube(4,3))
assert cube_results[-1]['m3err'] < cube_results[-2]['m3err']+1e-5
# Heat-kernel product one-link ground transform, spectral vs exact harmonic mean.
def heat(a,M):
 x=np.linspace(-pi,pi,16384,endpoint=False)
 h=np.zeros_like(x);hp=h.copy();hpp=h.copy()
 for k in range(-8,9):
  y=x+2*pi*k;g=np.sqrt(2*pi/a)*np.exp(-y*y/(2*a))
  h+=g;hp+=(-y/a)*g;hpp+=(y*y/a**2-1/a)*g
 pot=.25*hpp/h-.125*(hp/h)**2
 n=np.arange(-M,M+1);fft=np.fft.fft(pot*np.exp(0j))/len(x)
 # x grid starts -pi, offset phase (-1)^difference
 d=n[:,None]-n[None,:]
 H=np.diag(n*n*.5)+fft[d%len(x)]*(-1.)**d
 E,V=eigh(H);w=V[:,0]; ww=V.conj().T@(n*w)
 S=abs(ww[1:])**2;g=E[1:]-E[0];mminus=np.sum(S/g)
 k=np.mean(1/h)**-1
 twist=1-2*mminus
 assert abs(k-twist)<2e-7,(a,k,twist)
 # check analytic corrector: psi'=1-k/h, zero mean, weighted norm k
 der=1-k/h
 assert abs(np.mean(der))<1e-12
 corr=np.mean(h*(der-1)**2)
 assert abs(corr-k)<1e-12
 return dict(a=a,M=M,gap=float(g[0]),analytic_twist=float(k),spectral_twist=float(twist),inverse_moment=float(mminus),gap_lower=float(h.min()/(2*h.max())),corrector_energy=float(corr))
heat_results=[heat(a,40) for a in [.5,1,2,3,4]]
# Synthetic sharp Maxwell pole vs UV-contaminated pole, illustrating m3 concentration is sufficient not necessary.
moments=[]
for k in [1/8,1/16,1/32,1/64,1/128]:
 # inverse-energy spectral measure (unit total). Add UV weight O(k^2) accounting for total m1 O(k²).
 for e in [0.,.3]:
  weight=e*k*k;w=np.array([1-weight,weight]);o=np.array([k,1.])
  mminus=.5;m1=.5*np.sum(w*o**2);m3=.5*np.sum(w*o**4)
  moments.append(dict(k=k,uv=e,low_inverse_weight=float(1-weight),m1=float(m1),m3=float(m3),relative_variance=float(m3*mminus/m1**2-1)))
def uniform_paths(L):
    steps=list(product([-1,1],repeat=2)); out=[]
    def go(path,x,y):
        t=len(path)
        if t==L:
            if x==0 and y==0:out.append(path)
            return
        for s,(dx,dy) in enumerate(steps):
            if max(abs(x+dx),abs(y+dy))<=L-t-1:go(path+[s+4*((x+L)*(2*L+1)+y+L)],x+dx,y+dy)
    go([],0,0);return np.array(out)
opt=[]
for L in [2,4,6]:
 P=uniform_paths(L);same=np.sum(P[:,None,:]==P[None,:,:],axis=2);n=len(P)
 for a in [.3,.5,1,2,4]:
    G=np.exp(-a*(L-same)); A=.5*same*G
    vals,vec=eigh(A,G,subset_by_index=[0,0])
    v=vec[:,0];v*=np.sign(v.sum())
    un=A.sum()/G.sum()
    err=np.linalg.norm(A@v-vals[0]*G@v)
    assert err<1e-8 and vals[0]<=un+1e-10
    # squared overlap of the normalized minimal-energy state with endpoint screening.
    overlap=np.exp(-a*L)*v.sum()**2
    opt.append(dict(L=L,a=a,paths=n,uniform_energy=float(un),optimal_energy=float(vals[0]),negative_coefficients=int(np.sum(v< -1e-10)),endpoint_overlap=float(overlap),residual=float(err)))

# Orthogonal subset energy identity for arbitrary complex bridge coefficients and strong-a tail bound.
subset_results=[]
for L in [2,4,6]:
 P=uniform_paths(L);same=np.sum(P[:,None,:]==P[None,:,:],axis=2);n=len(P)
 for a in [.3,1,2,4]:
    q=np.exp(-a);G=q**(L-same); A=.5*same*G
    for trial in range(4):
        c=rng.normal(size=n)+1j*rng.normal(size=n)
        p=0.; h=0.
        for mask in range(2**L):
            js=[j for j in range(L) if (mask>>j)&1];j=len(js)
            if j:_,inv=np.unique(P[:,js],axis=0,return_inverse=True)
            else:inv=np.zeros(n,dtype=int)
            r=np.bincount(inv,weights=c.real)+1j*np.bincount(inv,weights=c.imag)
            w=q**(L-j)*(1-q)**j*np.vdot(r,r).real
            p+=w;h+=j*w/(2*(1-q))
            assert np.max(np.bincount(inv))<=4**(L-j)
        ep=np.vdot(c,G@c).real;eh=np.vdot(c,A@c).real
        assert abs(p-ep)<1e-8 and abs(h-eh)<1e-8
        subset_results.append(dict(L=L,a=a,n=n,trial=trial,p_error=float(abs(p-ep)),energy_error=float(abs(h-eh))))
tail=[]
for a in [1.7,2,3,4,6]:
 q=np.exp(-a);r=4*q/(1-q)
 def entropy(x):return -x*np.log(x)-(1-x)*np.log1p(-x)
 lo,hi=1e-12,.8
 for _ in range(70):
    m=(lo+hi)/2
    if entropy(m)+(1-m)*np.log(r)<0:lo=m
    else:hi=m
 eps=lo*.8
 slope=eps/(2*(1-q));decay=-entropy(eps)-(1-eps)*np.log(r)
 assert decay>0
 tail.append(dict(a=a,epsilon=eps,asymptotic_energy_lower_over_U_per_layer=float(slope),large_deviation_exponent=float(decay)))

print(json.dumps(dict(optimal_paths=opt,subset_tests=subset_results,signed_bound=tail,cube_faces=C.tolist(),cycle_gram=R.tolist(),cube_results=cube_results,heat_results=heat_results,moment_controls=moments),indent=2))
