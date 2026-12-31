import numpy as np,json
from scipy.optimize import brentq
from fractions import Fraction
rng=np.random.default_rng(98134)
def energy(v):return np.sum(1/np.sqrt(1-v*v))
def momentum(v):return np.sum(v/np.sqrt(1-v*v))
def ghost(x,v,L,T):
    i,j=np.triu_indices(len(x),1);a=(x[i]-x[j])/L;b=a+(v[i]-v[j])*T/L
    return int(np.abs(np.floor(b)-np.floor(a)).sum())
def rate(v,L):
    i,j=np.triu_indices(len(v),1);return np.abs(v[i]-v[j]).sum()/L
def evolve(x,v,T,L,Q,c=None):
    x=x.copy();v=v.copy();n=len(x);c=np.zeros(n,dtype=int) if c is None else c.copy()
    now=0.;cnt=0;er=energy(v);pr=momentum(v);res=0.
    while True:
        gap=np.roll(x,-1)-x;gap[-1]+=L
        approach=v-np.roll(v,-1)
        assert gap.min()>-1e-8
        dt=np.full(n,np.inf);good=approach>1e-13;dt[good]=np.maximum(0,gap[good])/approach[good]
        i=np.argmin(dt);t=dt[i]
        if now+t>=T or not np.isfinite(t):
            x+=(T-now)*v;break
        x+=t*v;now+=t;j=(i+1)%n
        assert abs(x[j]-x[i]+(L if j==0 else 0))<1e-8
        v[i],v[j]=v[j],v[i];c[i]=(c[i]+1)%Q;c[j]=(c[j]+1)%Q;cnt+=1
        res=max(res,abs(energy(v)-er),abs(momentum(v)-pr))
    return x,v,c,cnt,res
cases=[];Q=65537
for n in (4,6,10,20):
 for j in range(12):
    L=1.;x=np.sort(rng.uniform(0,L,n));h=rng.uniform(.03,.95,n//2);v=np.r_[h,-h];rng.shuffle(v)
    T=float(rng.uniform(1,25));x1,v1,c,C,res=evolve(x,v,T,L,Q)
    G=ghost(x,v,L,T);R=rate(v,L);assert C==G
    assert abs(C-R*T)<n*(n-1)/2+1e-10
    assert (sum(c)*pow(2,-1,Q))%Q==C%Q
    # Time reversal involution reflects momentum and modular counter signs.
    x2,v2,c2,C2,res2=evolve(x1,-v1,T,L,Q,(-c)%Q)
    assert C2==C and np.max(abs(x2-x))<1e-7 and np.max(abs(v2+v))<1e-10 and not np.any(c2)
    cases.append({'n':n,'time':T,'count':C,'rate':R,'count_residual':float(C-R*T),'time_reconstruction_error':float(C/R-T),'energy_residual':res,'roundtrip_position_residual':float(np.max(abs(x2-x)))})
# Same total E and P, different exact rates.
a=np.sqrt(1-1/1.5**2);b=np.sqrt(1-1/2**2)
vs=[np.array([-a,-a,a,a]),np.array([-b,0,0,b])]
same=[{'energy':energy(v),'momentum':momentum(v),'rate':rate(v,1)} for v in vs]
assert abs(same[0]['energy']-same[1]['energy'])<1e-12 and abs(same[0]['momentum'])<1e-12 and same[0]['rate']>same[1]['rate']
# Optimal R under fixed E/m=H and zero P, sorted signed coefficients.
def optimal(n,H):
    coeff=2*np.arange(n)-n+1;w=np.abs(coeff)
    def gamma(x):
        if x==0:return 1.
        return brentq(lambda g:g*g*np.sqrt(g*g-1)-x,1,1+max(1,x),xtol=1e-13)
    def gs(lam):return np.array([gamma(x/lam) for x in w])
    lam=brentq(lambda lam:sum(gs(lam))-H,1e-9,1e9,xtol=1e-12)
    g=gs(lam);v=np.sign(coeff)*np.sqrt(1-1/g**2)
    assert abs(sum(g)-H)<1e-7 and abs(momentum(v))<1e-10
    return v,lam
opts=[]
for n in (4,5,6,10,20):
 for ratio in (1.1,1.5,3):
    H=n*ratio;v,lam=optimal(n,H);R=rate(v,1)
    # compare all random velocity banks of same E,P using symmetric +/- pairs
    maxrand=0
    for k in range(100):
        weights=rng.dirichlet(np.ones(n//2))*(H-n)/2
        gs=1+weights;u=np.sqrt(1-1/gs**2)
        vv=np.r_[-u,u,([0] if n%2 else [])]
        assert abs(energy(vv)-H)<1e-10
        maxrand=max(maxrand,rate(vv,1))
    assert maxrand<=R+1e-8
    opts.append({'N':n,'E_over_m':H,'optimal_rate':R,'sampled_max':maxrand,'lambda':lam,'optimal_velocities':v.tolist()})
print(json.dumps({'event_runs':cases,'total_collisions':sum(x['count'] for x in cases),'same_energy_different_rates':same,'optimal_rate_cases':opts,'counter_modulus':Q},indent=2))
