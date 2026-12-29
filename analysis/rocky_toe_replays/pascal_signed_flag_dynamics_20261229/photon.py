#!/usr/bin/env python3
"""Numerical controls for localized Ginibre tilts and full high-flux cluster bound."""
import numpy as np
from itertools import product, permutations
from scipy.special import ive
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh, expm_multiply
from scipy.linalg import expm
import json
pi=np.pi
rng=np.random.default_rng(20261229)
# Classical arbitrary integer characters on a 3-dimensional torus; one
# quadrature grid, no Monte Carlo. These tests are not needed for the proof.
q=48
theta=np.array(list(product(range(q),repeat=3)))*2*pi/q
min_cov=1.;min_mon=1.;tests=0
for trial in range(25):
    chars=rng.integers(-2,3,(7,3))
    obs=rng.integers(-2,3,(5,3))
    co=np.cos(theta@chars.T); oo=np.cos(theta@obs.T)
    g=rng.uniform(.1,1.8,7);delta=rng.uniform(0,.8,7)
    def av(g):
        lw=co@g; w=np.exp(lw-lw.max());w/=w.sum()
        a=w@oo;b=w@co
        cv=(oo.T*w)@co-np.outer(a,b)
        return a,cv
    a,cv=av(g);b,_=av(g+delta)
    min_cov=min(min_cov,float(cv.min()));min_mon=min(min_mon,float((b-a).min()))
    tests+=cv.size+len(a)
assert min_cov>-1e-10 and min_mon>-1e-10
# Verify native two triangle orbits, inversion exchanges ordered a,b,
# coordinate permutations act on masks.
pairs={(a,b) for a in range(1,8) for b in range(1,8) if a&b==0}
def pm(a,p):
    return sum(1<<p[j] for j in range(3) if a>>j&1)
orbs=[]
while pairs:
    s=min(pairs);orb={(pm(a,p),pm(b,p)) for p in permutations(range(3)) for a,b in [s,s[::-1]]}
    orbs.append(sorted(orb));pairs-=orb
assert sorted(map(len,orbs))==[6,6]
# Single tetrahedron compact rotor, four spatial face characters and three
# exact integer cycle coordinates. Physical link U=1.
def tetra_ops(N):
    C0=np.array([[1,-1,0,1,0,0],[1,0,-1,0,1,0],[0,1,-1,0,0,1]])
    g=C0@C0.T
    v=np.array(list(product(range(-N,N+1),repeat=3)));s=2*N+1;idx=np.arange(len(v)).reshape(s,s,s)
    kin=diags(.5*np.einsum('bi,ij,bj->b',v,g,v)).tocsr()
    V=[]
    for sh in np.vstack([np.eye(3,dtype=int),[1,-1,1]]):
        base=tuple(slice(max(-d,0),min(s-d,s)) for d in sh)
        dest=tuple(slice(max(d,0),min(s+d,s)) for d in sh)
        a,b=idx[base].ravel(),idx[dest].ravel()
        h=coo_matrix((np.full(len(a),-.5),(a,b)),shape=kin.shape).tocsr()
        V.append(diags(np.ones(len(v))).tocsr()+h+h.T)
    return kin,V
def tetra(N):
    kin,V=tetra_ops(N)
    def H(k):return kin+sum(float(x)*v for x,v in zip(k,V))
    def gs(k):
        e,p=eigsh(H(k),k=1,which="SA",tol=1e-10,v0=np.ones(kin.shape[0]));p=p[:,0]
        return float(e[0]),p,np.array([float(p@(v@p)) for v in V])
    rows=[]
    for K in [.3,1.,3.,8.]:
        E,p,v=gs([K]*4);E0,p0,v0=gs([K/2]*4)
        # Ground monotonicity comparisons with deliberately asymmetric weakening.
        mins=[]
        for f in [[.5,1,1,1],[.6,.5,.7,1],[1,1,.5,.5],[.5,.8,.9,.5]]:
            _,_,vh=gs(K*np.array(f));mins.append(float(np.min(v0-vh)))
        # Four time blocks, arbitrary recurring faces and overlapping supports.
        active=[[0,2],[1],[0,1,3],[2,3]]
        h=.13; s=K/2; y=p.copy()
        for sel in active:
            kk=np.full(4,K);kk[sel]-=s
            y=expm_multiply(-h*(H(kk)-E*diags(np.ones(len(p)))),y)
        logmgf=float(np.log(np.dot(p,y)))
        local_bound=float(s*h*sum(v0[j] for cell in active for j in cell))
        assert min(mins)>-1e-7 and logmgf<=local_bound+1e-7
        rows.append(dict(K=K,uniform_energy=E,half_coupling_face_expectation=v0.tolist(),
                         min_monotonicity_margin=min(mins),log_mgf=logmgf,local_bound=local_bound))
    return rows
t5=tetra(5);t7=tetra(7)
# One triangular physical cycle, neutral integer n gives electric coefficient
# 3U/2. Physical link Wilson kernels each contribute I_n/I0; compare finite
# time transfer with exact Hamiltonian limit, including an inhomogeneous tilt.
N=10;n=np.arange(-N,N+1);kin=np.diag(1.5*n*n);V=np.eye(len(n))-.5*(np.eye(len(n),k=1)+np.eye(len(n),k=-1))
vac=np.zeros(len(n));vac[N]=1
dur=[.4,.6,.3,.7];coupl=[4,2,3,4]
v=vac.copy()
for t,k in zip(dur,coupl):v=expm(-t*(kin+k*V))@v
exact=float(v[N]);trs=[]
for a in [.05,.025,.01,.005,.0025]:
    r=ive(abs(n),1/a)/ive(0,1/a);Q=np.diag(r**3)
    y=vac.copy()
    for t,k in zip(dur,coupl):
        M=Q@expm(-a*k*V);y=np.linalg.matrix_power(M,round(t/a))@y
    trs.append(dict(a=a,open_transfer=float(y[N]),exact=exact,absolute_error=float(abs(y[N]-exact))))
assert trs[-1]["absolute_error"]<trs[0]["absolute_error"]
# Direct log-heat-kernel cosine coefficient illustrates why heat-kernel
# Ginibre proof must use Wilson approximation rather than its log.
x=np.linspace(-pi,pi,16384,endpoint=False);a=1.
heat=sum(np.exp(-a*j*j/2)*np.cos(j*x) for j in range(-30,31))
logcoef=[float(2*np.mean(np.log(heat)*np.cos(j*x))) for j in range(1,5)]
assert logcoef[1]<0
# Fully normalized bad-cell cluster bound, optimized epsilon and h.
c0=2**1.5+1;delta=47
Rstar=144*np.sqrt(3)*(2*np.log(delta)+1.75*np.log(2))
formal=[]
for K in [1e3,1e5,1e6,5e6,1e7,1e8]:
    R=np.sqrt(K);h=np.sqrt(3)/36/R
    alpha=R/(72*np.sqrt(3))-1.5*np.log(2)
    beta=R/(72*np.sqrt(3))-1/24
    rate=min(alpha,beta)/2-np.log(2)
    formal.append(dict(K_over_U=K,h=h,alpha=alpha,beta=beta,joint_bad_rate=rate,
                       cluster_net_rate=rate-2*np.log(delta),
                       magnetic_charge_upper=min(1.,4*(4+np.exp(np.sqrt(3)/12))*np.exp(-R/36)),
                       log_cluster16_bound=min(0.,np.log(c0)+30*np.log(delta)-16*rate)))
assert Rstar**2>0 and formal[-1]["cluster_net_rate"]>0
res=dict(classical_controls=dict(tests=tests,min_covariance=min_cov,min_monotonicity=min_mon),
         two_face_orbits=orbs,tetra_cutoff5=t5,tetra_cutoff7=t7,
         tetra_mgf_cutoff_error=max(abs(a["log_mgf"]-b["log_mgf"]) for a,b in zip(t5,t7)),
         temporal_Wilson_limit=trs,heat_kernel_log_cosine_coefficients=logcoef,
         cluster_threshold_K_over_U=float(Rstar**2),formal_bounds=formal,
         scope="Numerical controls for exact inequalities; not a Wilson perimeter or thermodynamic phase simulation.")
print(json.dumps(res,indent=2))

