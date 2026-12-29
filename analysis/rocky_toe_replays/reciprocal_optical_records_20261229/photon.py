"""Weighted Hodge finite-radius and all-loop bounds: exact heat-kernel reference controls."""
import numpy as np,json
from scipy.linalg import eigh,solve
from scipy.optimize import brentq
from itertools import product
from collections import defaultdict
from math import pi
rng=np.random.default_rng(20261229)

def rect(mu,nu,m,n):
    j={}
    for t in range(m):
        x=[0,0,0];x[mu]=t;j[(*x,mu)]=1
        x[nu]=n;j[(*x,mu)]=-1
    for t in range(n):
        x=[0,0,0];x[nu]=t;x[mu]=m;j[(*x,nu)]=1
        x[mu]=0;j[(*x,nu)]=-1
    div=defaultdict(int)
    for (*x,d),s in j.items():
        div[tuple(x)]+=s;x[d]+=1;div[tuple(x)]-=s
    assert not any(div.values())
    assert all(sum(s for e,s in j.items() if e[3]==d)==0 for d in range(3))
    return j
def shifts(A,B):
    ds=defaultdict(int)
    for e,s in A.items():
        for f,t in B.items():
            if e[3]==f[3]:ds[tuple(e[i]-f[i] for i in range(3))]+=s*t
    return {r:d for r,d in ds.items() if d}
Rmax=6
J=[];desc=[]
for R in range(1,Rmax+1):
    for mu,nu in [(0,1),(0,2),(1,2)]:
        for m in range(1,R+1):
            for n in range(1,R+1):
               if max(m,n)==R:J.append(rect(mu,nu,m,n));desc.append((R,mu,nu,m,n))
N=len(J);lens=np.array([len(a) for a in J]);cache={}
for i,A in enumerate(J):
 for j in range(i,N):
    ds=shifts(A,J[j]);x=np.array([r[0] for r in ds],int);d=np.array(list(ds.values()),float)
    cache[i,j]=(x,d)
# exact infinite-volume nonwrapping Gram for finitely supported rectangles: only overlapping shifts contribute.
def gram(a,k,N):
    G=np.zeros((N,N),complex);b=np.zeros((N,2),complex)
    for i,A in enumerate(J[:N]):
      for e,s in A.items():
        if e[3] in (1,2):b[i,e[3]-1]+=s*np.exp(-1j*k*e[0])*np.exp(-a*lens[i]/2)
      for j in range(i,N):
         x,d=cache[i,j];g=np.sum(d*np.exp(-a*(lens[i]+lens[j])/2)*np.cosh(a*d)*np.exp(1j*k*x))
         G[i,j]=g;G[j,i]=g.conjugate()
    # Sign convention b is <f,grad> per basis. Min energy improvement uses conjugated vector b.
    return G,b.conjugate()
loops=[]
for a in [.3,1,2,3,4]:
 for R in [1,2,3,4,6]:
    if a==.3 and R>3:continue
    N0=3*R*R;q=np.exp(-a)
    lb=lens[:N0]*(1-q)**lens[:N0]*(1+q**lens[:N0])/2
    for L in [32,64,128,256,512,1024]:
        k=2*pi/L;G,b=gram(a,k,N0)
        e=eigh(G-np.diag(lb),eigvals_only=True)[0]
        assert e>=-1e-9,(a,R,L,e)
        # Solve complex Hermitian Gram.
        X=solve(G,b,assume_a='pos')
        gain=b.conjugate().T@X
        assert np.max(abs(gain-gain.conjugate().T))<1e-10
        assert np.max(abs(gain-np.eye(2)*gain[0,0]))<1e-8
        assert -.0001<=gain[0,0].real<=1.0001
        loops.append(dict(a=a,R=R,L=L,shapes=N0,k=k,gain=float(gain[0,0].real),gain_over_k2=float(gain[0,0].real/k**2),anova_lower_residual=float(e),solve_residual=float(np.max(abs(G@X-b)))))
# explicit finite translation check on torus, R=2, small subset.
def torus(A,L,shift):
    return {((e[0]+shift[0])%L,(e[1]+shift[1])%L,(e[2]+shift[2])%L,e[3]):s for e,s in A.items()}
torus_checks=0;terr=0
for a in [.5,2,4]:
 for L in [10,12]:
    k=2*pi/L;G,b=gram(a,k,12)
    for i in range(12):
     A=torus(J[i],L,(0,0,0))
     for j in range(i,12):
      dg=0j
      for x in product(range(L),repeat=3):
       B=torus(J[j],L,x);d=sum(v*B.get(e,0) for e,v in A.items())
       if d:dg+=d*np.exp(-a*(lens[i]+lens[j])/2)*np.cosh(a*d)*np.exp(1j*k*x[0])
      terr=max(terr,abs(G[i,j]-dg));torus_checks+=1
assert terr<1e-11
# arbitrary harmonics centered covariance exact one-link, tensorized top ANOVA Gram.
harmonic=[];modes=np.array([*range(-5,0),*range(1,6)])
def hmin(a):
    # wrapped heat kernel minimum at antipode (Jacobi triple product monotonicity); use dense quadrature control.
    return sum(np.sqrt(2*pi/a)*np.exp(-(pi+2*pi*k)**2/(2*a)) for k in range(-12,13))
for a in [.3,.5,1,2,2.5,3,4]:
    q=np.exp(-a);hm=hmin(a)
    M=np.exp(-a*(modes[:,None]-modes[None,:])**2/2)-np.exp(-a*(modes[:,None]**2+modes[None,:]**2)/2)
    min_e=eigh(M,eigvals_only=True)[0];assert min_e>=hm-1e-12
    # for a simple loop, top ANOVA covariance between nth and mth Fourier modes is M_nm^length
    for l in [4,6,8,12,20]:
        T=M**l;mn=eigh(T,eigvals_only=True)[0];assert mn>=hm**l-1e-12
        harmonic.append(dict(a=a,length=l,hmin=hm,one_link_min=float(min_e),top_gram_min=float(mn),theorem_lower=float(hm**l)))
thresholds=[]
for d in [2,3,4,5,6]:
    x=brentq(lambda a:(2*d-1)*np.exp(-a)-hmin(a),.1,10)
    thresholds.append(dict(d=d,arbitrary_harmonic_threshold=x,first_harmonic_threshold=np.log(2*d)))
# count-based all-loop prefactors: sum_{ell>=1} ell^3 r^ell = r(1+4r+r^2)/(1-r)^4.
bounds=[]
for a in [2.5,3,4,5]:
    d=3;hm=hmin(a);q=np.exp(-a);r=(2*d-1)*q/hm
    if r<1:
      constant=(2/(1-q**3))*(2*d/(2*d-1))*r*(1+4*r+r*r)/(1-r)**4
      bounds.append(dict(a=a,r=r,C=float(constant)))
# Actual compact pure gauge decorated model: root-attached leaf plaquettes.
# Backbone Gauss currents and leaf cycle currents factor; latter are Mathieu rotors.
def leaf(K,M=50):
    n=np.arange(-M,M+1,dtype=float)
    H=np.diag(2*n*n+K)-K/2*(np.diag(np.ones(2*M),1)+np.diag(np.ones(2*M),-1))
    e,v=eigh(H);g=e[1:]-e[0];w=v[:,0];weights=np.abs(v[:,1:].T@(n*w))**2
    im=np.sum(weights/g);m1=np.sum(weights*g)
    cos=np.dot(w[:-1],w[1:]);assert abs(m1-K*cos/2)<2e-10
    # normalized divergence-free E probes: backbone contribution 1/5, leaf current norm4.
    rows=[]
    for L in [16,32,64,128,256,512,1024]:
      k=2*pi/L;eta=.25;d=4*np.sin(k*eta/2)**2;fac=d/(1+d/4)
      # The two independent y/z responses have same leaf oscillator weights and zero cross.
      rows.append(dict(L=L,k=k,first_moment_eigenvalue=float(fac*m1),inverse_moment_eigenvalue=float(fac*im),inverse_over_k2=float(fac*im/k**2),lowest_visible_gap=float(g[np.where(weights>1e-12)[0][0]]),visible_spectral_weight=float(fac*weights.sum())))
    return dict(K=K,M=M,local_gap=float(g[0]),mean_cos=float(cos),inverse_moment=float(im),first_moment=float(m1),mode_rows=rows)
decorated=[leaf(K) for K in [.3,1,3,10]]

print(json.dumps(dict(decorated=decorated,rectangle_results=loops,torus_checks=torus_checks,torus_max_error=float(terr),harmonic_tests=harmonic,thresholds=thresholds,strong_all_loop_bounds=bounds),indent=2))
