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



def modes(n):
    K=np.arange(n//2+1)
    deg=np.full(len(K),2);deg[0]=1
    if n%2==0:deg[-1]=1
    lam=2-2*np.cos(2*np.pi*K/n)
    assert deg.sum()==n
    return K,deg,lam
def spec_params(N,J,k):
    O=1/N
    delta=min(2*J*(2-2*math.cos(math.pi/N)),k*(2-2*math.cos(2*math.pi/(N+1))))
    Ecut=(delta-2)/2
    eta=(N+1)*(N+2)*(1-1/N**2)/(2*O*Ecut) if Ecut>0 else None
    b1=O*math.sqrt(2*N/(N-1))
    high=(O**4+O**2*b1*b1)/Ecut**4 if Ecut>0 else None
    return O,delta,Ecut,eta,high
def tail_self(E,Es,Omega,J,k,deg,lam):
    result=np.zeros(len(Es),complex)
    for d,l in zip(deg,lam):
      x=E-J*Es-k*l
      z=np.zeros(len(x),complex)
      middle=np.abs(x)<2*Omega
      z[middle]=(x[middle]-1j*np.sqrt(4*Omega**2-x[middle]**2))/2
      r=~middle
      if r.any():z[r]=2*Omega**2/(x[r]+np.sign(x[r])*np.sqrt(np.maximum(0,x[r]**2-4*Omega**2)))
      result+=d*z
    return result
def density(E,N,J,k,C,O):
    Es,Vs,_,_=C;K,deg,lam=modes(N+1)
    b=[O*math.sqrt(N*(m+1)/(N-m)) for m in range(N)]
    z=E-J*Es[N]-tail_self(E,Es[N],O,J,k,deg,lam)
    for m in range(N-1,-1,-1):
      B=-b[m]*Vs[m];X=B/z[:,None] if z.ndim==1 else np.linalg.solve(z,B)
      z=np.diag(E-J*Es[m])-B.T@X
    return -np.imag(1/z[0,0])/math.pi
def spectral(N,J,k,C):
    O,delta,Ecut,eta,high=spec_params(N,J,k)
    vals=[]
    for Q in [48,96]:
      nodes,w=leggauss(Q);theta=(nodes+1)*math.pi/2;es=-2*O*np.cos(theta)
      d=np.array([density(e,N,J,k,C,O) for e in es])
      assert min(d)>=-1e-10
      vals.append(float(np.sum(w*d*2*O*np.sin(theta))*math.pi/2))
    cert=eta is not None and eta<1 and Ecut>2*O
    if cert:assert vals[-1]>=1-high-1e-8 and vals[-1]<=1+1e-8
    return dict(N=N,J=J,kappa=k,Omega=O,delta=delta,Ecut=Ecut,eta=eta,high_bound=high,low_band_mass=vals[-1],quadrature_diff=abs(vals[1]-vals[0]),certified=cert)
def setup(N,M,J,k,C):
    n=N+1;K,deg,lam=modes(n);Es,Vs,_,_=C;d=len(Es[N]);Knum=len(K)
    O=1/max(N*math.sqrt(N*(M-N+1)),n*math.sqrt(M-N),(M+1)/2)
    sizes=[len(Es[m]) if m<=N else d*Knum for m in range(M+1)]
    off=np.r_[0,np.cumsum(sizes)]
    rr=[];cc=[];vv=[]
    for m in range(M+1):
      sl=off[m]+np.arange(sizes[m]);ener=J*Es[m] if m<=N else np.concatenate([J*Es[N]+k*l for l in lam])
      rr.extend(sl);cc.extend(sl);vv.extend(ener)
      if m==M:break
      t=O*math.sqrt((m+1)*(M-m))
      if m<N:
        b=t*math.sqrt(N*(m+1)/(N-m));assert b<=1+1e-12
        B=-b*Vs[m];ii,jj=np.nonzero(abs(B)>1e-13);v=B[ii,jj];r=off[m+1]+ii;c=off[m]+jj
        assert np.linalg.norm(np.where(abs(B)>1e-13,0,B))<1e-10
      elif m==N:
        assert t*math.sqrt(n)<=1+1e-12
        r=off[m+1]+np.arange(d*Knum);c=off[m]+np.tile(np.arange(d),Knum);v=-t*np.repeat(np.sqrt(deg),d)
      else:r=off[m+1]+np.arange(d*Knum);c=sl;v=-t*np.ones(d*Knum)
      rr.extend(r);cc.extend(c);vv.extend(v);rr.extend(c);cc.extend(r);vv.extend(v)
    H=csr_matrix((vv,(rr,cc)),shape=(off[-1],off[-1]))
    return H,O,off,K,deg,lam
def cert_bound(N,M,J,k,O):
    delta=min(2*J*(2-2*math.cos(math.pi/N)),k*(2-2*math.cos(2*math.pi/(N+1))))
    if delta==0:return None
    q=O*max(N**1.5,N+1,math.sqrt(N+2))*math.sqrt(M)
    eps=2*q/delta+10*q*q*(math.pi*math.sqrt(2*(N+1))+2*math.pi**1.5)/(delta*O*math.sqrt(M))
    return eps
def finite(N,M,J,k,C,fracs,dense):
    H,O,off,K,deg,lam=setup(N,M,J,k,C);D=H.shape[0];d=len(C[0][N]);n=N+1
    ts=np.array(fracs)*math.pi/O
    if dense:
      E,U=eigh(H.toarray());V=(np.exp(-1j*ts[:,None]*E)*U[0,:])@U.T;tail=0
    else:
      center=2*(N-1)*J+2*k;radius=center+2;X=(H-center*eye(D))/radius;xx=radius*ts;Q=math.ceil(max(xx)+25*max(xx)**(1/3)+100)
      orders=np.arange(Q+1);coeff=jv(orders[:,None],xx[None,:])*((-1j)**orders[:,None]);coeff[1:]*=2
      a=math.acosh(Q/max(xx));tail=2*math.exp(max(xx)*math.sinh(a)-(Q+1)*a)/(1-math.exp(-a));assert tail<1e-13
      p=np.zeros(D);p[0]=1;q=X@p;V=coeff[0,:,None]*p[None,:]+coeff[1,:,None]*q[None,:]
      for z in range(2,Q+1):
        w=2*(X@q)-p;V+=coeff[z,:,None]*w[None,:];p,q=q,w
      V*=np.exp(-1j*center*ts[:,None])
    out=[]
    for f,psi in zip(fracs,V):
      norm=np.linalg.norm(psi)**2
      assert abs(norm-1)<1e-7
      # determinant occupancy and reduced coherent-colour fidelity after tracing marker
      head=float(abs(psi[off[N]])**2)
      grouped=np.array([sum(abs(psi[off[m]+j*d])**2 for m in range(N+1,M+1)) for j in range(len(K))])
      wt=np.zeros(n)
      for jj,kk in enumerate(K):
        wt[kk]=grouped[jj]/deg[jj];wt[(-kk)%n]=grouped[jj]/deg[jj]
      occ=head+grouped.sum()
      # reduced density of uniform anchor superposition in completed determinant subspace
      R=np.zeros((n,n),complex)
      for a in range(n):
        for b in range(n):
          R[a,b]=(sum(wt*np.exp(-2j*np.pi*np.arange(n)*(a-b)/n))+(head if a==b else 0))/n
      z=np.ones(n)/math.sqrt(n);fid=float(np.vdot(z,R@z).real)
      assert abs(fid-(grouped[0]+head/n))<1e-10
      assert abs(np.trace(R).real-occ)<1e-10
      assert min(np.linalg.eigvalsh(R))>-1e-10
      # independently reconstruct bath position amplitudes, so translation overlap checks physical
      B=np.zeros((n,M-N),complex)
      for jj,kk in enumerate(K):
        for l,m in enumerate(range(N+1,M+1)):
          B[kk,l]=psi[off[m]+jj*d]/math.sqrt(deg[jj]);B[(-kk)%n,l]=B[kk,l]
      pos=np.fft.ifft(B,axis=0,norm="ortho")
      residual=max(abs(R[a,b]-(np.vdot(np.roll(pos,b,axis=0),np.roll(pos,a,axis=0))+(head if a==b else 0))/n) for a in range(n) for b in range(n))
      assert residual<1e-10
      if k==0:assert abs(fid-occ/n)<1e-10
      ideal=binom.pmf(np.arange(M+1),M,math.sin(math.pi*f)**2)
      idealRet=float(ideal[N+1:].sum())
      idx=np.array([off[m] for m in range(M+1)])
      y=np.sqrt(ideal)*1j**np.arange(M+1)*np.sign(math.cos(math.pi*f))**(M-np.arange(M+1))
      p=psi[idx]
      err=math.sqrt(max(0,np.linalg.norm(p-y)**2+norm-np.linalg.norm(p)**2))
      bound=cert_bound(N,M,J,k,O)
      if bound is not None:assert err<=bound+1e-7
      out.append(dict(frac=f,norm=float(norm),determinant_occupancy=float(occ),unconditional_colour_fidelity=fid,k0_bath=float(grouped[0]),head_determinant=head,ideal_port_retention=idealRet,vector_error=err,translation_density_residual=float(residual),completed_mode_masses=wt.tolist()))
    return dict(N=N,M=M,J=J,kappa=k,dimension=D,Omega=O,period=math.pi/O,analytic_bound=cert_bound(N,M,J,k,O),tail_bound=tail,rows=out)
result={"colour":[],"finite":[],"spectral":[],"asymptotic":[]}
for N in [2,3,4,6]:
  C=colour(N);result["colour"].append(dict(N=N,adjoint_defect=C[2],gap=C[3]))
  if N==2:cases=[(16,5,0),(16,5,5),(16,5,20),(64,5,5),(256,5,5)]
  elif N==3:cases=[(18,10,0),(18,10,10),(64,10,10),(128,10,10)]
  elif N==4:cases=[(16,10,0),(16,10,10),(64,10,10)]
  else:cases=[(12,10,0),(12,10,10),(18,10,10)]
  for M,J,k in cases:
    result["finite"].append(finite(N,M,J,k,C,[.2,.35,.5,.65,.8] if N<6 else [.35,.5,.65],N<4))
  for J,k in ({2:[(10,10),(30,30)],3:[(30,30),(100,100)],4:[(100,100),(300,300)],6:[(10,10),(1000,1000),(2000,2000)]}[N]):
    result["spectral"].append(spectral(N,J,k,C))
for N in [2,6,10]:
  for M in [max(2*(N+1),16),64,1024,2**20,2**28]:
    O=1/max(N*math.sqrt(N*(M-N+1)),(N+1)*math.sqrt(M-N),(M+1)/2)
    c=lambda m: math.exp(gammaln(2*m+1)-2*gammaln(m+1)-m*math.log(4))
    avg=1-sum(c(m)*c(M-m) for m in range(N+1))
    result["asymptotic"].append(dict(N=N,M=M,Omega=O,ideal_coherent_average=avg,uniform_error_bound=cert_bound(N,M,10,10,O)))
print(json.dumps(result,separators=(",",":")))
