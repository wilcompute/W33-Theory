
import numpy as np, json
from itertools import product
def hamiltonian(n,p=None,h=(1,2,3),J=((4,5,7),(11,13,17),(19,23,29))):
  # complex integer matrix; finite p uses i^2 = -1 in Fp instead.
  i=1j if p is None else next(k for k in range(p) if k*k%p==p-1)
  dtype=complex if p is None else np.int64
  sig=[np.array([[0,1],[1,0]],dtype=dtype),np.array([[0,-i],[i,0]],dtype=dtype),np.array([[1,0],[0,-1]],dtype=dtype)]
  I=np.eye(2,dtype=dtype); H=np.zeros((2**n,2**n),dtype=dtype)
  def term(s,a,t=None,b=None):
    F=np.array([[1]],dtype=dtype)
    for k in range(n):F=np.kron(F,sig[a] if k==s else sig[b] if k==t else I)
    return F
  for s in range(n):
    for a in range(3):
      H+=h[a]*term(s,a)
      for b in range(3): H+=J[a][b]*term(s,a,(s+1)%n,b)
  return H if p is None else H%p

def rank_mod(M,p):
  M=np.array(M,dtype=np.int64)%p; r=0
  for j in range(M.shape[1]):
    k=np.flatnonzero(M[r:,j])
    if not len(k): continue
    k=k[0]+r
    M[[r,k]]=M[[k,r]]
    M[r,j:]=M[r,j:]*pow(int(M[r,j]),-1,p)%p
    M[r+1:,j:]=(M[r+1:,j:]-M[r+1:,j,None]*M[r,None,j:])%p
    r+=1
    if r==M.shape[0]:break
  return r
def cert(n,p,x0=2,y0=3,shift=2,h=(1,2,3),J=((4,5,7),(11,13,17),(19,23,29))):
  H=hamiltonian(n,p,h,J)
  # A columns are Dicke sums (not normalized); x^N=sum x^a A_a
  A=np.eye(n+1,dtype=np.int64)[[k.bit_count() for k in range(2**n)]]
  M=A.copy(); polys=[]
  # maximum k up to 2^N-1; powers span spectral projectors when simple.
  for k in range(2**n):
    F=A.T@M%p
    polys.append(F)
    M=H@M%p
  vals=np.array([np.array([pow(y0,i,p) for i in range(n+1)])@F@np.array([pow(x0,j,p) for j in range(n+1)])%p for F in polys])
  assert vals[0]
  forms=[(F*vals[0]-polys[0]*v)%p for F,v in zip(polys[1:],vals[1:])]
  # independent forms for efficiency
  nr=rank_mod(np.array([F.ravel() for F in forms]),p)
  selected=[];r=0
  for F in forms:
    rr=rank_mod(np.array([G.ravel() for G in selected+[F]]),p)
    if rr>r:selected.append(F);r=rr
  assert r==nr
  size=n+shift+1; rows=[]
  for F in selected:
    for i,j in product(range(shift+1),repeat=2):
      R=np.zeros((size,size),np.int64);R[i:i+n+1,j:j+n+1]=F;rows.append(R.ravel())
  ideal=rank_mod(rows,p)
  return dict(n=n,p=p,target=[x0,y0],shift=shift,form_rank=nr,rank=ideal,monomials=size*size,defect=size*size-ideal)

def orbits(n):
  unseen=set(range(2**n)); O=[]
  while unseen:
    x=min(unseen);orb=[x]
    y=((x<<1)|(x>>(n-1))) & ((1<<n)-1)
    while y!=x:
      orb.append(y); y=((y<<1)|(y>>(n-1))) & ((1<<n)-1)
    O.append(orb);unseen-=set(orb)
  return O

def charpoly_mod(A,p):
  d=A.shape[0]; assert d<p
  traces=[];M=np.eye(d,dtype=np.int64)
  for k in range(1,d+1):
    M=M@A%p;traces.append(int(np.trace(M))%p)
  c=[1]
  for k in range(1,d+1):
    c.append(-sum(c[k-i]*traces[i-1] for i in range(1,k+1))*pow(k,-1,p)%p)
  return c
def trim(a): 
  i=0
  while i<len(a) and a[i]==0:i+=1
  return a[i:]
def rem(a,b,p):
  a=list(a);lead=pow(b[0],-1,p)
  while len(a)>=len(b):
    x=a[0]*lead%p
    a=trim([(v-x*b[j])%p if j<len(b) else v for j,v in enumerate(a)])
  return a
def gcd(a,b,p):
  while b:a,b=b,rem(a,b,p)
  return a
def disjoint(n,p,h=(1,2,3),J=((4,5,7),(11,13,17),(19,23,29))):
  H=hamiltonian(n,p,h,J); O=orbits(n); d=len(O)
  S=np.zeros((2**n,d),np.int64); B=[]; rows=[]
  # Invariant orbit sums, complement e_b - e_a. Complement coordinates
  # are just entries at all nonrepresentatives because each orbit has zero sum.
  for j,o in enumerate(O):
    S[o,j]=1
    for b in o[1:]:
      v=np.zeros(2**n,np.int64);v[b]=1;v[o[0]]=-1
      B.append(v);rows.append(b)
  K=(H@S%p)[[o[0] for o in O],:]
  assert np.array_equal(H@S%p,S@K%p)
  B=np.array(B).T
  L=(H@B%p)[rows,:]
  assert np.array_equal(H@B%p,B@L%p)
  a,b=charpoly_mod(K,p),charpoly_mod(L,p)
  g=gcd(a,b,p); h0g=gcd(a,[(len(a)-1-j)*c%p for j,c in enumerate(a[:-1])],p)
  return dict(n=n,p=p,d0=d,d0_vs_rest_gcd_degree=len(g)-1,d0_repeated_root_degree=len(h0g)-1)

def quiet(n=5):
  h=(-15,-20,3);J=((2,3,5),(-3,2,7),(11,13,17))
  H=hamiltonian(n,None,h,J); O=orbits(n)
  S=np.zeros((2**n,len(O))); 
  for j,o in enumerate(O): S[o,j]=1/np.sqrt(len(o))
  ev,U=np.linalg.eigh(S.T@H@S); U=S@U
  p=np.zeros(2**n,complex);p[0]=1
  tangent=H@p-(p.conj()@H@p)*p
  assert np.max(np.abs(tangent-np.array([float(k.bit_count()==1) for k in range(2**n)])))<1e-12
  Ai=np.diag(np.array([float(not(k>>(n-1)&1)) for k in range(2**n)]))
  C=1j*(H@Ai-Ai@H); bound=np.linalg.norm(C,2)
  def prod(t):
    x=np.array([np.cos(t),-1j*np.sin(t)])
    p=np.array([1.])
    for _ in range(n): p=np.kron(p,x)
    return p
  def dist(t):
    p=prod(t);q=prod(-t)
    ap=U.conj().T@p;aq=U.conj().T@q
    wp,wq=np.abs(ap)**2,np.abs(aq)**2
    m=np.real(p.conj()@C@p); l=np.real(q.conj()@C@q)
    b1=np.array([.5+m/(2*bound),.5-m/(2*bound)]);b2=np.array([.5+l/(2*bound),.5-l/(2*bound)])
    return dict(t=t,energy_delta=np.linalg.norm(wp-wq),energy_H2=.5*np.sum((np.abs(ap)-np.abs(aq))**2),probe_H2=.5*np.sum((np.sqrt(b1)-np.sqrt(b2))**2),probe_difference=m-l,energy_TV=.5*np.sum(np.abs(wp-wq)))
  rows=[dist(t) for t in [.04,.02,.01,.005,.0025,.00125,.000625,.0003125,.00015625,.000078125]]
  # Exact Taylor coefficients of the chosen product curve in the computational basis.
  # This yields the asymptotic Hellinger coefficient without subtracting close probabilities.
  b=np.array([-1j*float(k.bit_count()==1) for k in range(2**n)])
  c=np.array([-n/2 if k==0 else -float(k.bit_count()==2) for k in range(2**n)])
  d=np.array([1j*((n-1)/2+1/6) if k.bit_count()==1 else 1j*float(k.bit_count()==3) for k in range(2**n)])
  a,b,c,d=[U.conj().T@v for v in (p,b,c,d)]
  r=np.real(np.conj(a)*d+np.conj(b)*c)
  h2_coeff=float(2*np.sum(r*r/np.abs(a)**2))
  probe_coeff=float(2/bound**2)
  assert abs(rows[-1]["energy_H2"]/rows[-1]["t"]**6/h2_coeff-1)<.02
  assert abs(rows[-1]["probe_H2"]/rows[-1]["t"]**2/probe_coeff-1)<.0001
  def slope(key):
    return float(np.polyfit(np.log([x["t"] for x in rows[-4:]]),np.log([x[key] for x in rows[-4:]]),1)[0])
  return dict(n=n,h=h,J=J,energy_H2_coefficient=h2_coeff,probe_H2_coefficient=probe_coeff,full_weight_min=float(np.min(np.abs(U.conj().T@p)**2)),energy_H2_slope=slope("energy_H2"),probe_H2_slope=slope("probe_H2"),energy_delta_slope=slope("energy_delta"),bound=bound,rows=rows)


if __name__=='__main__':
  R=[]
  for n in range(3,9):
    for p in [257,509]:
      x=cert(n,p,shift=4 if n<5 else 2);x.update(disjoint(n,p));R.append(x)
      assert x["defect"]==1 and x["d0_vs_rest_gcd_degree"]==0 and x["d0_repeated_root_degree"]==0
  quietR=[]
  for n in range(3,9):
    for p in [257,509]:
      for shift in [4,7]:
        x=cert(n,p,x0=0,y0=0,shift=shift,h=(-15,-20,3),J=((2,3,5),(-3,2,7),(11,13,17)))
        x.update(disjoint(n,p,h=(-15,-20,3),J=((2,3,5),(-3,2,7),(11,13,17))))
        assert x['defect']==2 and x['d0_vs_rest_gcd_degree']==0 and x['d0_repeated_root_degree']==0
        quietR.append(x)
  Q=[quiet(n) for n in range(3,8)]
  print(json.dumps(dict(projective_fibres=R,quiet_projective_fibres=quietR,quiet_probes=Q),indent=2))

