import math, json, itertools
import numpy as np
from scipy.linalg import cholesky, eigh, solve_triangular
from scipy.special import jv, betainc, gammaln
from scipy.sparse import diags, bmat, csr_matrix, eye
from scipy.stats import binom
from numpy.polynomial.legendre import leggauss

def sign(p):
    return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
def cyc(p):
    seen=set(); k=0
    for i in range(len(p)):
        if i not in seen:
            k+=1;j=i
            while j not in seen:
                seen.add(j);j=p[j]
    return k

# Fully invariant physical colour block at each occupancy, not just column state.
def colour(N):
    Ws=[];Es=[];Vs=[];defect=0.;gap=1e100
    perms=[list(itertools.permutations(range(m))) for m in range(N+1)]
    maps=[{p:i for i,p in enumerate(ps)} for ps in perms]
    for m,ps in enumerate(perms):
        d=len(ps);ix=maps[m];cycles={p:cyc(p) for p in ps}
        G=np.empty((d,d));A=np.zeros((d,d))
        for j,p in enumerate(ps):
            inv=[0]*m
            for a,b in enumerate(p):inv[b]=a
            for i,q in enumerate(ps):
                G[j,i]=N**(cycles[tuple(inv[x] for x in q)]-m)
            A[j,j]=2*max(0,m-1)
            for a in range(m-1):
                l=tuple(a+1 if x==a else a if x==a+1 else x for x in p)
                r=list(p);r[a],r[a+1]=r[a+1],r[a]
                A[ix[l],j]+=1;A[ix[tuple(r)],j]+=1
        R=cholesky(G,lower=False)
        H=solve_triangular(R.T,(R@A).T,lower=True).T
        defect=max(defect,np.max(np.abs(H-H.T)))
        E,U=eigh((H+H.T)/2)
        assert abs(E[0])<1e-10
        if d>1:gap=min(gap,E[1])
        E[0]=0
        W=U.T@R
        # align column sign under physical Gram so each create overlap positive
        cc=np.array([sign(p)*N**(m/2)/(math.factorial(m)*math.sqrt(math.comb(N,m))) for p in ps])
        x=W@cc
        assert abs(abs(x[0])-1)<1e-10 and np.linalg.norm(x[1:])<1e-10
        if x[0]<0:W[0,:]*=-1
        Ws.append(W);Es.append(E)
        if m>0:
            ps0=perms[m-1];ext=np.zeros((d,len(ps0)));rem=np.zeros((len(ps0),d))
            for j,p in enumerate(ps0):ext[ix[p+(m-1,)],j]=1
            for j,p in enumerate(ps):
                q=list(p[:-1]);fac=1
                if p[-1]!=m-1:q[p.index(m-1)]=p[-1];fac=1/N
                rem[maps[m-1][tuple(q)],j]=fac
            B=np.linalg.solve(Ws[m-1].T,(W@ext).T).T
            Bback=np.linalg.solve(W.T,(Ws[m-1]@rem).T).T
            defect=max(defect,np.max(abs(B-Bback.T)))
            assert abs(B[0,0]-math.sqrt((N-m+1)/(N*m)))<1e-10
            Vs.append(B)
    assert defect<1e-8
    assert abs(gap-2*(2-2*math.cos(math.pi/N)))<1e-8
    return Es,Vs,float(defect),float(gap)


from scipy.linalg import eigh_tridiagonal
from scipy.special import logsumexp
from scipy.sparse import coo_matrix
def tail_self(E,Es,Omega,J):
    x=E-J*Es
    z=np.zeros(len(x),complex)
    middle=np.abs(x)<2*Omega
    z[middle]=(x[middle]-1j*np.sqrt(4*Omega**2-x[middle]**2))/2
    r=~middle
    if r.any():
      z[r]=2*Omega**2/(x[r]+np.sign(x[r])*np.sqrt(np.maximum(0,x[r]**2-4*Omega**2)))
    return z
def density(E,N,J,C,Omega):
    Es,Vs,_,_=C
    b=[Omega*math.sqrt(N*(m+1)/(N-m)) for m in range(N)]
    z=E-J*Es[N]-tail_self(E,Es[N],Omega,J)
    for m in range(N-1,-1,-1):
      B=-b[m]*Vs[m]
      X=B/z[:,None] if z.ndim==1 else np.linalg.solve(z,B)
      z=np.diag(E-J*Es[m])-B.T@X
    return -np.imag(1/z[0,0])/math.pi
def cert(N,J,C,Omega):
    Delta=J*C[3];Ecut=(Delta-2)/2
    eta=N*(N+1)*(1-1/N**2)/(2*Omega*Ecut) if Ecut>0 else math.inf
    b1=Omega*math.sqrt(2*N/(N-1))
    return Ecut,eta,(Omega**4+Omega**2*b1*b1)/Ecut**4 if Ecut>0 else math.inf

def spectral(N,J,C):
    O=1/N;Ecut,eta,pbad=cert(N,J,C,O)
    vals=[]
    for Q in [48,96]:
      nodes,w=leggauss(Q);theta=(nodes+1)*math.pi/2
      es=-2*O*np.cos(theta)
      d=np.array([density(e,N,J,C,O) for e in es])
      assert min(d)>=-1e-11
      vals.append(float(np.sum(w*d*2*O*np.sin(theta))*math.pi/2))
    if eta<1 and Ecut>2*O:
      assert vals[-1]>=1-pbad-1e-8 and vals[-1]<=1+1e-8
    return dict(N=N,J=J,Omega=O,Ecut=Ecut,eta=eta,high_bound=pbad,AC_band_mass=vals[-1],quadrature_diff=abs(vals[0]-vals[1]),certified=eta<1 and Ecut>2*O)

def projected(N,L,angles):
    O=1/N;n=N+L+1
    E,U=eigh_tridiagonal(np.zeros(n),-O*np.ones(n-1))
    out=[]
    for x in angles:
      psi=U@(np.exp(-1j*E*x/O)*U[0,:])
      m=np.arange(n);ideal=1j**m*(m+1)/x*jv(m+1,2*x)
      outside=max(0.,float(1-np.vdot(ideal,ideal).real))
      err=float(math.sqrt(max(0,np.linalg.norm(psi-ideal)**2+outside)))
      # finite/infinite interaction-picture Dyson tail (L+1 transitions to cross)
      K=L+1;q=math.e*2*x/K
      bound=2*q**K/(1-q) if q<1 else 2.
      assert err<=bound+1e-6
      out.append(dict(N=N,L=L,x=x,retention=float(np.sum(abs(psi[N:])**2)),ideal_retention=float(1-np.sum(abs(ideal[:N])**2)),vector_error=err,tail_bound=bound))
    return out

def make_h(N,L,J,C):
    Es,Vs,_,_=C
    M=N+L;O=1/N
    sizes=[len(Es[min(m,N)]) for m in range(M+1)]
    off=np.r_[0,np.cumsum(sizes)]
    rr=[];cc=[];vv=[]
    for m in range(M+1):
        sl=off[m]+np.arange(sizes[m]);rr.extend(sl);cc.extend(sl);vv.extend(J*Es[min(m,N)])
        if m==M:break
        if m<N:
          B=-O*math.sqrt(N*(m+1)/(N-m))*Vs[m]
          i,j=np.nonzero(abs(B)>1e-13);v=B[i,j];r=off[m+1]+i;c=off[m]+j
          assert np.linalg.norm(np.where(abs(B)>1e-13,0,B))<1e-10
        else:r=off[m+1]+np.arange(sizes[m]);c=sl;v=-O*np.ones(sizes[m])
        rr.extend(r);cc.extend(c);vv.extend(v);rr.extend(c);cc.extend(r);vv.extend(v)
    H=csr_matrix((vv,(rr,cc)),shape=(off[-1],off[-1]))
    return H,O,off
def microscope(N,L,J,C,x,dense=True):
    H,O,off=make_h(N,L,J,C);D=H.shape[0];ts=np.array(x)/O
    if dense:
      E,U=eigh(H.toarray());V=(np.exp(-1j*ts[:,None]*E)*U[0,:])@U.T;tail=0
    else:
      radius=2*(N-1)*J+2;center=radius-2
      X=(H-center*eye(D))/radius;xx=radius*ts;K=math.ceil(max(xx)+25*max(xx)**(1/3)+100)
      orders=np.arange(K+1);coeff=jv(orders[:,None],xx[None,:])*((-1j)**orders[:,None]);coeff[1:]*=2
      a=math.acosh(K/max(xx));tail=2*math.exp(max(xx)*math.sinh(a)-(K+1)*a)/(1-math.exp(-a))
      assert tail<1e-13
      p=np.zeros(D);p[0]=1;q=X@p
      V=coeff[0,:,None]*p[None,:]+coeff[1,:,None]*q[None,:]
      for k in range(2,K+1):
        z=2*(X@q)-p;V+=coeff[k,:,None]*z[None,:];p,q=q,z
      V*=np.exp(-1j*center*ts[:,None])
    rows=[]
    for y,psi in zip(x,V):
      norm=np.linalg.norm(psi)**2;pp=abs(psi[off[:-1]])**2
      ret=pp[N:].sum();ideal=1-sum(abs((m+1)/y*jv(m+1,2*y))**2 for m in range(N))
      assert abs(norm-1)<1e-7
      rows.append(dict(x=y,retention=float(ret),ideal_retention=float(ideal),leakage=float(1-pp.sum()),norm=float(norm)))
    return dict(N=N,L=L,J=J,dimension=D,tail_bound=tail,rows=rows)

def head_energies(n):
  mu=-2*math.cos(math.pi/n);delta=2*(1-math.cos(math.pi/n))
  return mu,delta
def thermal(n,beta):
  mu,delta=head_energies(n)
  total=[]
  for parity in [0,1]:
    alpha=.5 if parity==0 else 0
    eps=-2*np.cos(2*np.pi*(np.arange(n)+alpha)/n)-mu
    # elementary symmetric polynomial in e^-beta epsilon, log domain
    d=np.full(n+1,-np.inf);d[0]=0
    for j,e in enumerate(eps):
      d[1:j+2]=np.logaddexp(d[1:j+2],d[:j+1]-beta*e)
    total.extend(d[parity::2])
  logZ=logsumexp(total);E1=-2-mu
  p=math.exp(-beta*E1-logZ)
  return p
def verify_head(n):
  mu,delta=head_energies(n);ground=[];allE=[]
  for m in range(n+1):
    configs=list(itertools.combinations(range(n),m));bs=[sum(1<<x for x in c) for c in configs];index={q:i for i,q in enumerate(bs)}
    H=np.diag(np.full(len(bs),-mu*m))
    for j,q in enumerate(bs):
      for i in range(n):
        k=(i+1)%n
        if ((q>>i)^(q>>k))&1:H[index[q^(1<<i)^(1<<k)],j]-=1
    E,U=eigh(H)
    want=-2*math.sin(m*math.pi/n)/math.sin(math.pi/n)-mu*m
    assert abs(E[0]-want)<1e-10
    ground.append(float(E[0]));allE.extend(E)
    if m==1:assert abs(abs(sum(U[:,0])/math.sqrt(n))-1)<1e-10
  allE=sorted(allE)
  assert abs(allE[1]-allE[0]-delta)<1e-10
  beta=10
  p=math.exp(-beta*allE[0]-logsumexp([-beta*e for e in allE]))
  assert abs(p-thermal(n,beta))<1e-10
  return dict(n=n,mu=mu,delta=delta,sector_grounds=ground,thermal_beta10=p)

result={"colour":[],"spectral":[],"projected":[],"microscope":[],"head":[],"thermal":[]}
for N in [2,3,4,6]:
  C=colour(N);result["colour"].append(dict(N=N,defect=C[2],gap=C[3]))
  for J in ({2:[2,5,10],3:[10,20,50],4:[30,100,200],6:[10,600,1000]}[N]):
    result["spectral"].append(spectral(N,J,C))
  if N<6:
    for L,J in [(32,5),(64,10)]:
      result["microscope"].append(microscope(N,L,J,C,[2,4,8,12],dense=True))
  else:
    result["microscope"].append(microscope(N,32,10,C,[2,4,8],dense=False))
  for L in [16,64,128,256]:
    result["projected"].extend(projected(N,L,[2,8,16,32]))
for n in [3,4,5,6,7,8,9,10]:
  result["head"].append(verify_head(n))
for n in [7,16,32,64,128]:
  mu,d=head_energies(n)
  for y in [.5,2,5,8,12]:
    p=thermal(n,y/d)
    result["thermal"].append(dict(n=n,beta_gap=y,beta=y/d,mu=mu,gap=d,p=p,p_at_fixed_beta10=thermal(n,10)))
# Explicit independent thermal charging obstruction for a head work ladder.
# Bare ladder levels 0,...,N, unit energy epsilon. Pure charged-state free energy
# relative to Gibbs is N eps + log Z / beta; probability at top exp(-beta N eps)/Z.
result["work_resource"]=[]
for N in [2,6,10]:
  for beta in [1.,10.,40.]:
    logZ=logsumexp(-beta*np.arange(N+1))
    logp=-beta*N-logZ
    result["work_resource"].append(dict(N=N,beta=beta,log_charged_probability=float(logp),charged_probability=math.exp(logp),free_energy_cost=float(N+logZ/beta)))
# Universal finite-dimensional return time-average inverse-participation lower bound.
# All tested finite projected walks have D simple spectra and exactly obey this.
result["return_average"]=[]
for N in [2,6]:
  for L in [0,16,64,256]:
    D=N+L+1
    weights=2/(D+1)*np.sin(np.pi*np.arange(1,D+1)/(D+1))**2
    avg=float(np.sum(weights**2))
    assert abs(avg-3/(2*(D+1)))<1e-12 and avg>=1/D-1e-12
    result["return_average"].append(dict(N=N,L=L,D=D,return_average=avg,generic_lower=1/D))
print(json.dumps(result,separators=(",",":")))
