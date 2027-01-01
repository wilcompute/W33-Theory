"""Exchange chronology, causal set obstruction, and operational eligibility.
Requires numpy/scipy. Fixed RNG. Writes causal_foundation.json."""
from pathlib import Path
import itertools as it, json, math
from fractions import Fraction
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma, exp1
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
rng=np.random.default_rng(20270101)

def poset(events):
    # events are identified physical pair exchanges in chronological order.
    # Past closure and Hasse parents from predecessor on each of two factors.
    last={};past=[];parents=[]
    for i,(u,v) in enumerate(events):
        p={last[x] for x in (u,v) if x in last}
        a=0
        for j in p:a|=past[j]|(1<<j)
        pred=[j for j in p if not any((past[k]>>j)&1 for k in p)]
        parents.append(pred);past.append(a)
        last[u]=last[v]=i
    return past,parents

def full_past(events):
    past=[]
    for i,e in enumerate(events):
        a=0
        for j,f in enumerate(events[:i]):
            if set(e)&set(f):a|=past[j]|(1<<j)
        past.append(a)
    return past

def width(past):
    n=len(past)
    # Dilworth: width=number of vertices-minimum chain cover match
    a=np.zeros((n,n),np.int8)
    for j,p in enumerate(past):
        for i in range(j):
            a[i,j]=(p>>i)&1
    match=maximum_bipartite_matching(csr_matrix(a),perm_type='column')
    return n-int(np.count_nonzero(match>=0))

def blank_events(n,b,m):
    blank=list(range(b));tile=list(range(b,n));events=[]
    for _ in range(m):
        i=rng.integers(b);j=rng.integers(n-b)
        u,v=blank[i],tile[j];events.append((u,v));blank[i],tile[j]=v,u
    return events

def exchange_checks():
    rows=[];count=0;checks=0;max_in=max_out=0
    for n in (4,6,10):
      for m in (20,64,100):
        for b in (None,1,2,3):
          ww=[]
          for k in range(20):
            if b is not None: ev=blank_events(n,b,m)
            else: ev=[tuple(map(int,rng.choice(n,2,replace=False))) for _ in range(m)]
            past,parents=poset(ev);assert past==full_past(ev)
            children=[0]*m
            for j,pp in enumerate(parents):
                for i in pp:children[i]+=1
            mi=max(map(len,parents));mo=max(children);max_in=max(mi,max_in);max_out=max(mo,max_out)
            assert mi<=2 and mo<=2
            w=width(past);ww.append(w)
            if b is not None:assert w<=b
            if b==1:assert w==1 and sum(p.bit_count() for p in past)==m*(m-1)//2
            for j in range(m-1):
                if set(ev[j])&set(ev[j+1]):continue
                new=ev[:];new[j],new[j+1]=new[j+1],new[j]
                p2,_=poset(new);mapping=list(range(m));mapping[j],mapping[j+1]=mapping[j+1],mapping[j]
                def rel(p,k,l):return bool((p[l]>>k)&1)
                # Only rows/columns on swapped pair can change bit positions.
                for k in (j,j+1):
                    for l in range(m):
                        assert rel(past,k,l)==rel(p2,mapping[k],mapping[l])
                        assert rel(past,l,k)==rel(p2,mapping[l],mapping[k])
                checks+=1
            count+=1
          rows.append(dict(n=n,m=m,blanks=b,width_min=min(ww),width_max=max(ww),width_mean=float(np.mean(ww))))
    return dict(histories=count,commuting_neighbor_reorderings=checks,max_hasse_in=max_in,max_hasse_out=max_out,width_controls=rows)

def E_links(d,l):
    if d==2:return float(math.log(l)+np.euler_gamma+exp1(l))
    # Substituting y=lambda*s^(d/2), numerical integral near zero
    a=2/d
    return float((d-1)*a*l**(1-a)*quad(lambda x: (1-(x/l)**a)**(d-2)*x**(a-2)*(-math.expm1(-x)),0,l,
            epsabs=1e-8,epsrel=1e-8,points=([1] if l>1 else None),limit=1000)[0])

def sprinkle(d,l):
    n=rng.poisson(l)
    v=rng.random(n)**(1/d)
    s=1-rng.random(n)**(1/(d-1))
    u=v*s;t=(v+u)/2;r=(v-u)/2
    if d==2:norm=rng.choice([-1.,1.],size=(n,1))
    else:
        norm=rng.normal(size=(n,d-1));norm/=np.linalg.norm(norm,axis=1)[:,None]
    xyz=norm*r[:,None]
    idx=np.argsort(t);t=t[idx];xyz=xyz[idx]
    # Every nonminimal predecessor descends from a minimal predecessor.
    # Minimal set is enough to determine count of root links.
    mt=np.empty(n);mx=np.empty((n,d-1));j=0
    for a,p in zip(t,xyz):
        if j and np.any((a-mt[:j])**2>=np.sum((p-mx[:j])**2,axis=1)):continue
        mt[j]=a;mx[j]=p;j+=1
    # Construct a verified spacelike antichain from points within thin time band.
    # Keep widely separated equal-spaced bins, parity sublattice chosen via occupancy.
    eps=max(.025, .4*max(n,1)**(-1/d))
    mask=(abs(t-.5)<=eps/2);X=xyz[mask]
    # cube width 2eps, use bins with same coordinate parity => separation >= 2eps.
    bins=np.floor((X+.5)/(2*eps)).astype(int) if len(X) else np.empty((0,d-1),int)
    groups={}
    for x in bins:
        tuple_bin=tuple(map(int,x));groups.setdefault(tuple(k%2 for k in tuple_bin),set()).add(tuple_bin)
    width_lower=max(map(len,groups.values()),default=0)
    # Verify actual picked antichain points randomly/fully via spatial distances.
    if groups:
        chosen=max(groups,key=lambda k:len(groups[k]));seen=set();pts=[];tt=[]
        for k,p,ts in zip(bins,X,t[mask]):
            a=tuple(map(int,k))
            if a in seen or tuple(x%2 for x in a)!=chosen:continue
            seen.add(a);pts.append(p);tt.append(ts)
        for i in range(len(pts)):
            assert np.all(np.sum((np.array(pts[i+1:])-pts[i])**2,axis=1)>(np.array(tt[i+1:])-tt[i])**2) if i+1<len(pts) else True
    return n,j,width_lower

def poisson_checks():
    rows=[]
    for d in (2,3,4,5):
        for l in (10,100,1000,10000,100000,1000000):
            exact=E_links(d,l)
            asym=math.log(l)+np.euler_gamma if d==2 else (d-1)*2/(d-2)*gamma(2/d)*l**(1-2/d)
            # Large lambda integral adaptive accuracy; compare alternate variable substitution.
            def alt(x):
                if x==0:return 0
                return (d-1)*(1-x)**(d-2)*(-math.expm1(-l*x**(d/2)))/x**(d/2)
            chk=quad(alt,0,1,epsabs=1e-9,epsrel=1e-8,limit=1000)[0]
            assert abs(exact-chk)<=1e-6*max(1,exact),(d,l,exact,chk)
            rows.append(dict(d=d,expected_events=l,expected_root_links=exact,asymptotic=asym,ratio=exact/asym))
    mc=[]
    for d in (2,3,4):
        for l,reps in ((100,100),(1000,80),(5000,30),(20000,8)):
            a=np.array([sprinkle(d,l) for _ in range(reps)])
            avg=np.mean(a[:,1]);sd=np.std(a[:,1],ddof=1);err=sd/math.sqrt(reps)
            expect=E_links(d,l); assert abs(avg-expect)<max(6*err,1), (d,l,avg,expect,err)
            mc.append(dict(d=d,lambda_=l,reps=reps,mean_n=float(np.mean(a[:,0])),expected_links=expect,mean_links=float(avg),std_links=float(sd),
                           mean_antichain_lower_bound=float(np.mean(a[:,2])),min_links=int(np.min(a[:,1])),fraction_more_than_two=float(np.mean(a[:,1]>2))))
    return dict(integrals=rows,monte_carlo=mc)

def epidemic():
    rows=[]
    # Exact distribution of infection hitting times as sum independent geometrics
    for N in (32,128,512,2048,8192,32768):
        k=np.arange(1,N,dtype=float);prob=k*(N-k)/(N*(N-1)/2)
        mean=sum(1/prob);theory=(N-1)*sum(1/i for i in range(1,N))
        assert abs(mean-theory)<1e-8*mean
        vals=np.sum(rng.geometric(prob[None,:],size=(128,N-1)),axis=1)
        sweeps=2*mean/N
        rows.append(dict(N=N,expected_ticks=float(mean),expected_sweeps=float(sweeps),empirical_mean_ticks=float(np.mean(vals)),empirical_std=float(np.std(vals)),
                         exact_std=float(math.sqrt(sum((1-prob)/prob**2))),expected_sweeps_over_logN=float(sweeps/math.log(N))))
    return rows

def eligibility():
    # Enumerate all 3-type symmetric binary adjacency laws and multiplicity 1..4.
    K=3;edges=list(it.combinations_with_replacement(range(K),2));count=0
    for sizes in it.product(range(1,5),repeat=K):
      tags=np.repeat(np.arange(K),sizes);N=len(tags)
      for mask in range(1<<len(edges)):
        a=np.zeros((K,K),dtype=bool)
        for j,(u,v) in enumerate(edges):a[u,v]=a[v,u]=bool((mask>>j)&1)
        G=a[np.ix_(tags,tags)].copy();np.fill_diagonal(G,False)
        degrees=G.sum(1);delta=max(degrees)
        reached=G.copy();np.fill_diagonal(reached,True)
        for i in range(N):reached|=reached[:,i,None]&reached[i,None,:]
        if not np.all(reached):continue
        assert N<=K*delta
        reach=G.copy();np.fill_diagonal(reach,True)
        for _ in range(max(K-1,2)-1):reach=(reach.astype(int)@G.astype(int)>0)|reach
        assert np.all(reach)
        count+=1
    # Quantum link state explicit reduced density matrices. One site local dim 2^p;
    # Bell links can be given by pairing ports without any prescribed coordinate.
    # For pair with m Bell links and n unmatched ports, marginals exactly flat.
    fits=[]
    for p in (1,2,3):
      for m in range(p+1):
        bell=np.array([1,0,0,1])/np.sqrt(2)
        r=np.outer(bell,bell);rho=np.array([[1.]])
        for _ in range(m):rho=np.kron(rho,r)
        for _ in range(2*(p-m)):rho=np.kron(rho,np.eye(2)/2)
        e=np.linalg.eigvalsh(rho);e=e[e>1e-12]
        S=-float(np.sum(e*np.log2(e)));I=2*p-S
        assert abs(I-2*m)<1e-12
        fits.append(dict(ports_per_site=p,links=m,mi_bits=I))
    # Equal priors: trace-distance 3/4 of perfect Bell vs I4/4; finite copy
    # false edge probability 4^-k if acceptance requires identifying Bell each copy.
    rho=np.outer(bell,bell)
    d=.5*np.sum(abs(np.linalg.eigvalsh(rho-np.eye(4)/4)))
    assert abs(d-.75)<1e-12
    return dict(endpoint_law_connected_censuses=count,joint_bell_port_controls=fits,helstrom_single_copy=(1-d)/2,finite_copy_errors=[dict(copies=k,error=.5*4**(-k)) for k in range(1,9)])

if __name__=='__main__':
    print('exchange...',flush=True);a=exchange_checks()
    print('poisson...',flush=True);b=poisson_checks()
    print('epidemic...',flush=True);c=epidemic()
    print('eligibility...',flush=True);d=eligibility()
    out=dict(event_order=a,poisson=b,anonymous_mixing=c,eligibility=d)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',a['histories'],len(b['monte_carlo']),len(c),d['endpoint_law_connected_censuses'])
