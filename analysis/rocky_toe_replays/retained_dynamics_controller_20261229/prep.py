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

def make_h(N,M,J,C):
    Es,Vs,_,_=C
    omega=1/max(N*math.sqrt(N*(M-N+1)),(M+1)/2)
    sizes=[len(Es[min(m,N)]) for m in range(M+1)]
    offsets=np.r_[0,np.cumsum(sizes)]
    # block sparse construction via triplets (avoid quadratic lists)
    rr=[];cc=[];vv=[]
    for m in range(M+1):
        sl=offsets[m]+np.arange(sizes[m])
        rr.extend(sl);cc.extend(sl);vv.extend(J*Es[min(m,N)])
        if m==M:break
        projected=omega*math.sqrt((m+1)*(M-m))
        if m<N:
            cap=omega*math.sqrt(N)*(m+1)*math.sqrt((M-m)/(N-m))
            assert cap<=1+1e-12
            B=-cap*Vs[m]
            nz_i,nz_j=np.nonzero(np.abs(B)>1e-13)
            # only numerical round-off cutoff; bound discarded matrix norms
            drop=np.where(np.abs(B)<=1e-13,B,0)
            assert np.linalg.norm(drop)<1e-10
            r=offsets[m+1]+nz_i;c=offsets[m]+nz_j;v=B[nz_i,nz_j]
        else:
            assert projected<=1+1e-12
            r=offsets[m+1]+np.arange(sizes[m]);c=sl;v=-projected*np.ones(sizes[m])
        rr.extend(r);cc.extend(c);vv.extend(v);rr.extend(c);cc.extend(r);vv.extend(v)
    H=csr_matrix((vv,(rr,cc)),shape=(offsets[-1],offsets[-1]))
    return H,omega,offsets

def exact_avg(N,M):
    c=lambda n: math.exp(gammaln(2*n+1)-2*gammaln(n+1)-n*math.log(4))
    return 1-sum(c(m)*c(M-m) for m in range(N))

def bound(N,M,J,omega):
    delta=2*J*(2-2*math.cos(math.pi/N))
    q=omega*N**1.5*math.sqrt(M)
    return 2*q/delta+10*q*q*(math.pi*math.sqrt(2*(N+1))+2*math.pi**1.5)/(delta*omega*math.sqrt(M))
def test(N,M,J,C,frac,dense=False):
    H,om,off=make_h(N,M,J,C);D=H.shape[0];col_idx=off[:-1]
    t=np.array(frac)*math.pi/om
    radius=2*(N-1)*J+2;center=radius-2
    if dense:
        E,U=eigh(H.toarray())
        V=(np.exp(-1j*t[:,None]*E)*(U[0,:]))@U.T
        tail=0.
    else:
        # Chebyshev over whole spectral enclosure, evaluated simultaneously
        X=(H-center*eye(D))/radius
        x=radius*t;K=math.ceil(max(x)+25*max(x)**(1/3)+100)
        orders=np.arange(K+1);coeff=jv(orders[:,None],x[None,:])*((-1j)**orders[:,None]);coeff[1:]*=2
        a=math.acosh(K/max(x));tail=2*math.exp(max(x)*math.sinh(a)-(K+1)*a)/(1-math.exp(-a))
        assert tail<1e-13
        p=np.zeros(D);p[0]=1;q=X@p
        V=coeff[0,:,None]*p[None,:]+coeff[1,:,None]*q[None,:]
        for k in range(2,K+1):
            z=2*(X@q)-p;V+=coeff[k,:,None]*z[None,:];p,q=q,z
        V*=np.exp(-1j*center*t[:,None])
    out=[]
    for f,psi in zip(frac,V):
        norm=np.linalg.norm(psi)**2
        pp=abs(psi[col_idx])**2
        ideal=binom.pmf(np.arange(M+1),M,math.sin(math.pi*f)**2)
        # compare exact ideal phases (negative offdiagonal gives i^m)
        y=np.sqrt(ideal)*1j**np.arange(M+1)*np.sign(math.cos(math.pi*f))**(M-np.arange(M+1))
        # sin>=0 over first cycle, initial phase fixed
        allcol=psi[col_idx]
        normerr=math.sqrt(max(0, np.linalg.norm(allcol-y)**2+norm-pp.sum()))
        retained=pp[N:].sum()
        leak=1-pp.sum()
        assert abs(norm-1)<1e-7
        assert normerr<=bound(N,M,J,om)+1e-7
        out.append(dict(frac=f,norm=float(norm),retention=float(retained),ideal_retention=float(ideal[N:].sum()),leakage=float(leak),vector_error=float(normerr)))
    return dict(N=N,M=M,J=J,dimension=D,Omega=om,period=math.pi/om,ideal_average=exact_avg(N,M),uniform_norm_bound=bound(N,M,J,om),tail_bound=tail,rows=out)

result={"colour_checks":[],"actual":[],"asymptotic":[]}
for N in [2,3,4,6]:
    C=colour(N);result["colour_checks"].append(dict(N=N,defect=C[2],gap=C[3]))
    if N==2:cases=[(16,2),(64,2),(256,2),(512,2)]
    elif N==3:cases=[(12,5),(48,5),(192,5),(512,5)]
    elif N==4:cases=[(16,5),(64,5),(128,5)]
    else:cases=[(18,10),(36,10)]
    for M,J in cases:
        res=test(N,M,J,C,[0.05,0.1,0.2,0.35,0.5,0.65,0.8,0.9,0.95] if N<6 else [0.1,0.35,0.5,0.65,0.9],dense=N<6)
        result["actual"].append(res)

# Pascal averaged exact and numerical quadrature for ideal model.
nodes,w=leggauss(256);theta=(nodes+1)*math.pi/4
for N in [2,3,6,10]:
    for M in [max(2*(N+1),16),64,256,1024,4096,65536,2**20]:
        omega=1/max(N*math.sqrt(N*(M-N+1)),(M+1)/2)
        avg=exact_avg(N,M)
        direct=np.sum(w*betainc(N,M-N+1,np.sin(theta)**2))/2
        if M<=4096:assert abs(avg-direct)<1e-7
        result["asymptotic"].append(dict(N=N,M=M,ideal_average=avg,quadrature=float(direct),uniform_bound=bound(N,M,10,omega),omega=omega))
from scipy.special import betaln
def sharp_bound(N,M,J):
  om=1/max(N*math.sqrt(N*(M-N+1)),(M+1)/2)
  b=[om*math.sqrt(N)*(m+1)*math.sqrt((M-m)/(N-m)) for m in range(N)]
  b.append(om*math.sqrt((N+1)*(M-N)))
  us=[];integral=0
  for m in range(1,N):
    a2=(N-m)/(N*(m+1));d=2*J*(2-2*math.cos(math.pi/(m+1)))
    u=b[m]*math.sqrt(1-a2)/d
    logC=gammaln(M+1)-gammaln(m+1)-gammaln(M-m+1)
    maxamp=math.exp(.5*(logC+m*math.log(m/M)+(M-m)*math.log1p(-m/M)))
    I=math.exp(.5*logC+betaln((m+1)/2,(M-m+1)/2))/om
    residual=u*(4*maxamp+math.hypot(b[m],b[m+1])*I)
    us.append(u);integral+=residual
  return max(us)+integral
rows=[]
for N in [2,3,6,10]:
 for M in [max(2*(N+1),16),64,256,1024,4096,65536,2**20,2**24,2**28]:
  for J in [2,10]:
   x=sharp_bound(N,M,J)
   rows.append(dict(N=N,M=M,J=J,bound=x,scaled=x*math.sqrt(M)))
result["sharp_bounds"]=rows
for x in result["actual"]:
    x["sharp_bound"]=sharp_bound(x["N"],x["M"],x["J"])
    assert max(y["vector_error"] for y in x["rows"])<=x["sharp_bound"]+1e-7
print(json.dumps(result,separators=(",",":")))
