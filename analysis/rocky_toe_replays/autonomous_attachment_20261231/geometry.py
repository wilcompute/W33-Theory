import numpy as np,itertools,json
from scipy.linalg import eigh,expm
from scipy.sparse import csr_matrix,eye,kron,block_diag
from scipy.sparse.linalg import eigsh
def ck(x,t=1e-9):assert np.max(abs(x))<t,np.max(abs(x))
def err(x):return float(np.max(abs(x)))
Jz=np.diag([1.,0,-1]);Jp=np.array([[0,np.sqrt(2),0],[0,0,np.sqrt(2)],[0,0,0]])
J=[(Jp+Jp.T)/2,(Jp-Jp.T)/(2j),Jz];I=np.eye(3)
def loc(n,i,A):
 x=np.array([[1.]])
 for j in range(n):x=np.kron(x,A if j==i else I)
 return x
S=[[loc(3,i,A) for A in J] for i in range(3)];T=[sum(S[i][a] for i in range(3)) for a in range(3)];C=sum(a@a for a in T)
idx=np.flatnonzero(abs(np.diag(T[2])-1)<1e-9);e,U=eigh(C[np.ix_(idx,idx)].real);B=U[:,abs(e-2)<1e-8]
W=np.zeros((27,3),complex);W[idx]=B
minus=T[0]-1j*T[1];lev={1:W,0:minus@W/np.sqrt(2)};lev[-1]=minus@lev[0]/np.sqrt(2)
e,U=eigh(C.real);Pr=[U[:,abs(e-j*(j+1))<1e-9]@U[:,abs(e-j*(j+1))<1e-9].T for j in range(3)]
M={}
for i,k,r in itertools.product(range(3),repeat=3):
 A=sum(lev[m].conj().T@S[i][a]@Pr[r]@S[k][a]@lev[m] for m in [-1,0,1] for a in range(3))/3
 ck(A.imag);M[i,k,r]=A.real
dd=[3,2,6];Kraw=np.zeros((9,9));Self=np.zeros((3,3))
for i,k,r,s in itertools.product(range(3),repeat=4):
 A,B=M[i,k,r],M[i,k,s]
 Kraw-=np.kron(A,B)/(3*(dd[r]+dd[s]))
 Self+=A.T@B/(6*(dd[r]+dd[s]))
K=Kraw+np.kron(Self,np.eye(3))+np.kron(np.eye(3),Self.T)
e=eigh(K,eigvals_only=True);gap=e[1];Phi=np.eye(3).ravel()/np.sqrt(3);ck(K@Phi)
# positive local self-energy zero referencing yields definite attractive offset; explicitly not unique physical reference.
spectrumSelf=eigh(Self,eigvals_only=True);smin=spectrumSelf[0];binding=2*smin
# generic embed a two-port operator
def embed(A,n,i,j):
 st=np.array(list(itertools.product(range(3),repeat=n)));D=3**n
 rows=[];cols=[];vals=[]
 for a,x in enumerate(st):
  for b,c in itertools.product(range(3),repeat=2):
   y=x.copy();y[i]=b;y[j]=c;z=A[3*b+c,3*x[i]+x[j]]
   if abs(z)>1e-14: rows.append(np.ravel_multi_index(y,[3]*n));cols.append(a);vals.append(z)
 return csr_matrix((vals,(rows,cols)),shape=(D,D))
# anchor A=0, candidate attachments B=1,C=2,D=3.
def iso(n,a,b):
 rest=[i for i in range(n) if i not in [a,b]];D=3**n
 X=np.zeros((D,3**len(rest)))
 for k,s in enumerate(itertools.product(range(3),repeat=len(rest))):
  for q in range(3):
   x=[0]*n;x[a]=x[b]=q
   for i,m in zip(rest,s):x[i]=m
   X[np.ravel_multi_index(x,[3]*n),k]=1/np.sqrt(3)
 return X
E=[iso(4,0,j) for j in [1,2,3]]
F={(i,j):3*E[i].T@E[j] for i,j in itertools.permutations(range(3),2)}
for f in F.values():ck(f.T@f-np.eye(9))
hol=F[0,2]@F[2,1]@F[1,0]
swap=np.eye(9).reshape(3,3,9).swapaxes(0,1).reshape(9,9)
ck(hol-swap)
# exact projected kinetic triangle with positive hopping sign and nontrivial holonomy
P=block_diag(E).toarray()
G=np.ones((3,3))-np.eye(3)
T=np.kron(G,np.eye(81))
H0=block_diag([embed(K,4,0,j) for j in [1,2,3]]).toarray()
Hp=P.T@T@P
ep,Up=eigh(Hp)
expected=np.sort(np.array([2/3]*6+[-1/3]*12+[1/3]*6+[-2/3]*3))
ck(ep-expected)
# explicit projector on transported anti/symmetric sectors; positive J favors negative SWAP holonomy.
Hplus=P@Up[:,:3];Hminus=P@Up[:,-6:]
active=[]
for t in [.001,.005,.01,.02,.04,.08]:
 H=H0+t*T
 v,U=eigh(H,subset_by_index=(0,27))
 X=P.T@U[:,:27];s=np.linalg.svd(X,compute_uv=False)
 project=Hplus.T@U[:,:3]
 active.append(dict(t=t,band_gap=float(v[27]-v[26]),weyl_lower_bound=float(gap-4*t),min_geometric_overlap=float(min(s)**2),ground_triplet_mean=float(np.mean(v[:3])),ground_to_fourth_gap=float(v[3]-v[2]),ground_antisym_holonomy_weight=float(np.linalg.norm(project,'fro')**2/3),max_first_order_error_over_t=float(np.max(abs(v[:27]-t*ep))/t)))
# exact dynamic blank token: one conserved single-particle on four sites, site0 idle.
# each active geometry gets link binding −b, measured relative to a tunable activation cost.
Ttoken=np.ones((4,4))-np.eye(4)
TG=np.kron(Ttoken,np.eye(81))
blank=[]
for b in [-.2,-.02,0,.02,.1,binding]:
 for t in [.01,.04]:
    D=block_diag([csr_matrix((81,81))]+[embed(K,4,0,j)-b*eye(81) for j in [1,2,3]]).toarray()
    e,u=eigh(D+t*TG,subset_by_index=(0,5))
    v=u[:,0];p=abs(v.reshape(4,81))**2
    blank.append(dict(binding=b,t=t,ground=float(e[0]),occupied=float(np.sum(p[1:])),idle=float(np.sum(p[0]))))
# two graph tokens with independent conserved excitation, centered on different ports A0,A1
# of same coarse cell, candidates 2,3,4. Shared target is ALLOWED; monogamy costs energy.
D5=3**5
Kedges={(a,j):embed(K,5,a,j) for a in [0,1] for j in [2,3,4]}
states=list(itertools.product(range(4),repeat=2));T2=kron(csr_matrix(Ttoken),eye(4))+kron(eye(4),csr_matrix(Ttoken))
V2=kron(T2,eye(D5),format='csr')
mu=binding/4
blocks=[]
for s in states:
    H=csr_matrix((D5,D5))
    for a,j in enumerate(s):
      if j:H+=Kedges[a,j+1]-mu*eye(D5)
    blocks.append(H)
HD=block_diag(blocks,format='csr')
# zero kinetic penalty for overlap: exact spectral small 3 ports, all else spectator.
F3=embed(K,3,0,2)+embed(K,3,1,2);frustr=eigh(F3.toarray(),subset_by_index=(0,0),eigvals_only=True)[0]
assert frustr>=2*gap/3-1e-10
two=[]
for t in [.002,.01,.025,.05,.1]:
    h=HD+t*V2
    E,Y=eigsh(h,k=3,which='SA',tol=1e-10)
    j=np.argmin(E);v=Y[:,j];p=np.sum(abs(v.reshape(16,D5))**2,axis=1)
    dist=float(sum(p[i] for i,(a,b) in enumerate(states) if a and b and a!=b))
    collision=float(sum(p[i] for i,(a,b) in enumerate(states) if a and a==b))
    broken=float(sum(p[i] for i,(a,b) in enumerate(states) if not a or not b))
    two.append(dict(t=t,lowest=float(E[j]),two_distinct_attachments=dist,shared_port_collision=collision,at_least_one_idle=broken))
# General m-leaf anchor, one vacancy: exact spectrum from induced S_m branching/content.
from collections import Counter
from math import factorial
def shapes(n,top=None):
 if n==0:yield ();return
 if top is None:top=n
 for a in range(min(top,n),1-1,-1):
  if a==0:continue
  for p in shapes(n-a,a):yield (a,)+p
def hook(p,i,j):
    return p[i]-j+sum(1 for k in range(i+1,len(p)) if p[k]>j)
def dimS(p):
    num=factorial(sum(p));den=1
    for i,l in enumerate(p):
      for j in range(l):den*=hook(p,i,j)
    return num//den
def dimGL(p,d):
    num=den=1
    for i,l in enumerate(p):
      for j in range(l):num*=d+j-i;den*=hook(p,i,j)
    assert num%den==0
    return num//den
def predspec(m,d):
    c=Counter()
    for p in shapes(m-1):
      if len(p)>d:continue
      for i in range(len(p)+1):
        if i and i<len(p) and p[i]==p[i-1]:continue
        q=list(p)+[0] if i==len(p) else list(p)
        content=q[i]-i;q[i]+=1
        c[content]+=dimS(tuple(q))*dimGL(p,d)
    return c
def vacancy(m,d):
    # state contains one marker d and m−1 color labels; hop swaps marker with any leaf.
    states=[]
    for hole in range(m):
      for colors in itertools.product(range(d),repeat=m-1):
        a=list(colors);a.insert(hole,d);states.append(tuple(a))
    idx={a:i for i,a in enumerate(states)};rows=[];cols=[]
    for i,a in enumerate(states):
      h=a.index(d)
      for k in range(m):
        if k==h:continue
        b=list(a);b[h],b[k]=b[k],b[h]
        rows.append(idx[tuple(b)]);cols.append(i)
    return csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(len(states),len(states)))
branch=[]
for dim in [2,3,4]:
 for m in range(2,7 if dim<=3 else 6):
    Tm=vacancy(m,dim);p=predspec(m,dim)
    assert sum(p.values())==Tm.shape[0]
    assert min(p)==-min(dim,m-1) and max(p)==m-1
    if len(p)>0 and Tm.shape[0]<=600:
      ev=eigh(Tm.toarray(),eigvals_only=True)
      ck(ev-np.array(sorted(q for q,n in p.items() for _ in range(n))))
      test="full spectrum"
    else:
      lo=eigsh(Tm,k=1,which='SA',return_eigenvectors=False)[0]
      hi=eigsh(Tm,k=1,which='LA',return_eigenvectors=False)[0]
      ck(lo-min(p));ck(hi-max(p));test="extrema"
    branch.append(dict(d=dim,m=m,dimension=Tm.shape[0],spectrum=dict(sorted(p.items())),normalized_positive_ground=min(p)/dim,normalized_negative_ground=-max(p)/dim,test=test))
# Example coordination competition: positive kinetic energy vs linear candidate-port availability cost.
coord=[]
for d in [2,3,4]:
 for cost in [.05,.2,.4]:
    for sign in [1,-1]:
      ene=[(m,-(min(d,m-1) if sign==1 else m-1)/d+cost*(m-1)) for m in range(1,13)]
      coord.append(dict(d=d,cost=cost,hopping_sign=sign,optimum=min(ene,key=lambda x:x[1])[0],energies=ene))
print(json.dumps(dict(branching_spectrum_checks=branch,coordination_examples=coord,bond_gap=gap,local_selfterm_spectrum=spectrumSelf.tolist(),native_local_positive_reference=smin,binding=binding,graph_holonomy_spectrum=eigh(hol,eigvals_only=True).tolist(),graph_kinetic_spectrum=ep.tolist(),active_geometry_scan=active,quantum_attachment_scan=blank,two_token_chosen_binding=mu,monogamy_collision_min=frustr,monogamy_collision_bound=2*gap/3,two_token_scan=two),indent=2))
