"""Fixed-volume Dirac charge+Casimir central holonomy co-selection and robust metric stress."""
import json, math
from collections import Counter
from itertools import product
from pathlib import Path
import numpy as np
from scipy.special import kv,zeta
from scipy.linalg import expm
from scipy.integrate import quad
from mpmath import iv
V=21*np.sqrt(3)/2;m=.7;C=V/(4*np.pi**2)
H=[np.diag([1.,-1.,0.])/np.sqrt(2),np.diag([-1.,-1.,2.])/np.sqrt(6)]
for i,j in [(0,1),(0,2),(1,2)]:
    a=np.zeros((3,3));a[i,j]=a[j,i]=1/np.sqrt(2);H.append(a)
H=np.array(H);Q=np.array([[2*(a@b+b@a) for b in H] for a in H])
def normalize(B):return np.array(B,float)*(V/abs(np.linalg.det(B)))**(1/3)
FCC=normalize([[0,1,1],[1,0,1],[1,1,0]])
BCC=normalize([[-1,1,1],[1,-1,1],[1,1,-1]])
CUBE=normalize(np.eye(3))
def grid(N):
    X=np.indices((2*N+1,)*3).reshape(3,-1).T-N
    return X[np.any(X,axis=1)]
def moments(B,N=15,theta=(0,0,0)):
    n=grid(N);w=n@B.T;r2=np.einsum('ni,ni->n',w,w);r=np.sqrt(r2);z=m*r
    phase=np.cos(2*np.pi*n@np.asarray(theta))
    f=m*m*kv(2,z)/r2;fp=-m**3*kv(3,z)/(2*r**3);fpp=m**4*kv(4,z)/(4*r**4)
    E=C*np.sum(phase*f)
    D=2*np.einsum('ni,aij,nj->na',w,H,w);A=np.einsum('ni,abij,nj->nab',w,Q,w)
    grad=C*np.einsum('n,na->a',phase*fp,D)
    hess=C*(np.einsum('n,na,nb->ab',phase*fpp,D,D)+np.einsum('n,nab->ab',phase*fp,A))
    return E,grad,hess
def tail(B,N):
    sig=np.linalg.svd(B,compute_uv=False)[-1]
    def KB(nu,z):return np.exp(-z+nu*nu/(2*z))*np.sqrt(np.pi/(2*z))
    def E(j):
        r=sig*j;return (24*j*j+2)*m*m/r**2*KB(2,m*r)*C
    def HH(j):
        r=sig*j;return (24*j*j+2)*(m**4*KB(4,m*r)+2*m**3/r*KB(3,m*r))*C
    return E(N+1)+quad(E,N+1,np.inf,epsabs=1e-16)[0],5*(HH(N+1)+quad(HH,N+1,np.inf,epsabs=1e-16)[0])
def intervals():
    iv.dps=45
    Vp=21*iv.sqrt(3)/2;mp=iv.mpf(7)/10;Cp=Vp/(4*iv.pi**2)
    s=(Vp/2)**(iv.mpf(1)/3);a=2*Vp/(iv.pi*iv.sqrt(3))
    def khalf(z):return iv.sqrt(iv.pi/(2*z))*iv.exp(-z)
    def upper(z):
        b=1/z
        return khalf(z)*iv.sqrt((1+b)*(1+3*b+3*b*b))
    def lower(z):
        t=1+1/z
        return khalf(z)*(2*t-iv.sqrt(t))
    # K2 order log convex gives upper geometric mean K1.5,K2.5.
    # Convexity gives K2>=2K1.5−K1>=2K1.5−sqrt(K.5*K1.5).
    Nw=10;hist=Counter()
    for i,j,k in product(range(-Nw,Nw+1),repeat=3):
        if i or j or k:hist[(j+k)**2+(i+k)**2+(i+j)**2]+=1
    F=iv.mpf(0)
    for q,n in sorted(hist.items()):
        r=s*iv.sqrt(q);F+=n*mp**2*upper(mp*r)/(r*r)
    F*=64*Cp
    z=mp*s*(Nw+1)
    # sigma_min=s, shell count <=26 j² and decreasing prefactor; K2<=K2.5 for the tail.
    tbound=64*Cp*mp*mp*26/(s*s)*iv.sqrt(iv.pi/(2*z))*(1+3/z+3/z**2)*iv.exp(-z)/(1-iv.exp(-mp*s))
    upperE=F+tbound
    assert upperE<iv.mpf('5.720')
    def vac(p):
        r=iv.sqrt(a*p);return 128*Cp*mp*mp*lower(mp*r)/(r*r)
    def kinetic(p,N):return N*(iv.sqrt(mp*mp+p*p)-mp)
    rows=[]
    for N in [11,12,16]:
        minlower=1000.;small=iv.mpf(1)/20;large=iv.mpf(2)
        assert vac(small)>iv.mpf('5.720')
        assert kinetic(large,N)>iv.mpf('5.720')
        pos=None
        for i in range(50,2000):
            p1=iv.mpf(i)/1000;p2=iv.mpf(i+1)/1000
            lb=vac(p2)+kinetic(p1,N)
            assert lb>iv.mpf('5.970') if N==11 else lb>iv.mpf('5.720')
            if float(lb.a)<minlower:minlower=float(lb.a);pos=i
        rows.append(dict(charge=N,global_lower_bound_round_down=math.floor(minlower*1e6)/1e6,
            minimizing_interval=[pos/1000,(pos+1)/1000],tails=[float(vac(small).a),float(kinetic(large,N).a)]))
    gu=iv.mpf('5.720');gl=iv.mpf('5.970');A=iv.mpf(5)/1000;kap=iv.mpf(1)
    penalty=12*A*(iv.exp(kap)-1)
    assert gl-gu-penalty>iv.mpf('.14')
    return dict(numerical_precision=45,FCC_q_shells=len(hist),FCC_finite_upper=float(F.b),
        FCC_analytic_shell_tail=float(tbound.b),certified_FCC_energy_upper=5.720,
        twisted_bound=rows,global_sector_margin_at_N11=.250,
        optional_local_exchange_amplitude=.005,optional_exchange_max_adverse_difference=float(penalty.b),
        optional_global_sector_margin_at_N11_lower=.14)
def nearest_momentum(B,theta):
    u=grid(6);u=np.vstack([np.zeros((1,3)),u])
    w=2*np.pi*(u+np.array(theta))@np.linalg.inv(B)
    return float(np.min(np.linalg.norm(w,axis=1)))
def phase_metrics():
    rows=[]
    for name,B in [('FCC',FCC),('BCC',BCC),('cubic',CUBE)]:
        E,g,Hess=moments(B);te,th=tail(B,15)
        row=dict(name=name,periodic_energy_over_rest=64*E,
                 estimated_tail_bound=64*te,hessian_eigenvalues=(64*np.linalg.eigvalsh(Hess)).tolist(),
                 hessian_tail_bound=64*th,gradient_norm=64*np.linalg.norm(g),positive_central_twists=[])
        for k in product([0,.5],repeat=3):
            if not any(k):continue
            E2=moments(B,theta=k)[0];p=nearest_momentum(B,k)
            row['positive_central_twists'].append(dict(theta=k,shifted_momentum_sample=p,
                vacuum=32*(E+E2),charge11_energy_over_rest=32*(E+E2)+11*(np.sqrt(m*m+p*p)-m)))
        rows.append(row)
    assert rows[0]['hessian_eigenvalues'][0]>rows[0]['hessian_tail_bound']
    # Supplied local FCC bond exchange comparator, isotropically averaged over cubic symmetry.
    dirs=[]
    for i,j in [(0,1),(0,2),(1,2)]:
        for x,y in product([-1,1],repeat=2):
            q=np.zeros(3);q[i]=x;q[j]=y;dirs.append(q/np.sqrt(2))
    dirs=np.array(dirs);K=.005;kappa=1.
    D=2*np.einsum('ni,aij,nj->na',dirs,H,dirs);DD=np.einsum('ni,abij,nj->nab',dirs,Q,dirs)
    g=K*kappa*np.sum(D,axis=0);h=K*(kappa*np.sum(DD,axis=0)-kappa*kappa*D.T@D)
    assert np.linalg.norm(g)<1e-12
    assert np.max(abs(np.linalg.eigvalsh(h)-sorted([.060,.060,.040,.040,.040])))<1e-12
    E,gg,HH=moments(FCC);local=np.linalg.eigvalsh(64*HH+h)
    return dict(candidates=rows,root_exchange_local_metric_gradient=g.tolist(),
       root_exchange_hessian=h.tolist(),root_exchange_hessian_eigenvalues=np.linalg.eigvalsh(h).tolist(),
       combined_FCC_hessian_eigenvalues=local.tolist())
def collapse():
    # For one antiperiodic primitive direction n, set its length ell and transverse periods sqrt(V/ell).
    # Parallel sum is leading and massive transverse corrections exponentially small.
    n=np.arange(1,6000,dtype=float);rows=[]
    const=V/(4*np.pi*np.pi);N=11
    for alpha in [0.,.5,.875,1.]:
        for ell in [.5,.25,.125,.0625,.03125]:
            r=ell*n;K=m*m*kv(2,m*r)/(r*r);chi=(-1.)**n
            vacuum=64*C*np.sum((alpha+chi)*K)
            lead=128*C*zeta(4)*(alpha-7/8)/ell**4
            sub=-32*C*m*m*zeta(2)*(alpha-.5)/ell**2
            # Correct coefficient: pair ± + Dirac 8-color factor32 times -m²/(2 r²).
            charge=N*(np.sqrt(m*m+(np.pi/ell)**2)-m)
            rows.append(dict(neutral_ratio=alpha,ell=ell,parallel_vacuum=vacuum,
                             leading=lead,subleading=sub,parallel_plus_charge_over_rest=vacuum+charge))
    # Exact signs and threshold are analytic; numerical parallel winding trends illustrate.
    assert [r for r in rows if r['neutral_ratio']==.875][-1]['parallel_plus_charge_over_rest']<0
    return dict(samples=rows,minimum_neutral_colors=8,threshold_ratio=7/8,threshold_leading_cancels=True)
if __name__=='__main__':
    out=dict(global_certificate=intervals(),metric_and_stress=phase_metrics(),collapse=collapse())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
