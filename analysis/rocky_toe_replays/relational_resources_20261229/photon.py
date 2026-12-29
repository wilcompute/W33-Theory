"""Nonuniform EIT bridge and translated compact-loop Hodge controls.
Actual standalone source; theorem uses BPP predictability profile, not MC fitting."""
import numpy as np,json,math
from itertools import product
from collections import defaultdict
rng=np.random.default_rng(20261229)
def spin_leaves(h,N):
    v=np.ones((N,1),dtype=np.int8)
    for _ in range(h):
        w=np.empty((N,3*v.shape[1]),dtype=np.int8)
        w[:,::3]=v;w[:,1::3]=v;w[:,2::3]=2*rng.integers(0,2,v.shape,dtype=np.int8)-1
        v=w
    return v
# BPP monotone increments e1/e2/e3 mapped into 3 of 4 transverse diagonal steps.
# odd updates coordinate1, even coordinate2; + spin increments selected coordinate; - chooses third.
def bpp_steps(h,N):
    p=spin_leaves(h,N);q=spin_leaves(h,N);m=p.shape[1]*2
    s=np.empty((N,m,2),dtype=np.int8)
    s[:,::2,0]=np.where(p>0,1,-1);s[:,::2,1]=np.where(p>0,1,1)
    s[:,1::2,0]=np.where(q>0,1,-1);s[:,1::2,1]=np.where(q>0,-1,1)
    return s
# The mapping is e1=(+,+), e2=(+,-), e3=(-,+).
def mirror(s):
    return np.concatenate([s,-s[:,::-1,:]],axis=1)
def common(A,B):
    same=np.all(np.cumsum(A.astype(np.int16),axis=1)==np.cumsum(B.astype(np.int16),axis=1),axis=2)
    same_step=np.all(A==B,axis=2)
    starts=np.concatenate([np.ones((len(A),1),dtype=bool),same[:,:-1]],axis=1)
    return np.sum(starts&same_step,axis=1)
# exact branching tree probability sequences on small h.
def enum_spin(h):
    v=[np.ones(1,dtype=np.int8)]
    for _ in range(h):
        out=[]
        for x in v:
            for z in product([-1,1],repeat=len(x)):
                w=np.empty(3*len(x),dtype=np.int8)
                w[::3]=x;w[1::3]=x;w[2::3]=z;out.append(w)
        v=out
    return np.array(v)
def enum_steps(h):
    v=enum_spin(h);s=[]
    for p in v:
      for q in v:
        x=np.empty((2*len(p),2),dtype=np.int8)
        x[::2,0]=p;x[::2,1]=1;x[1::2,0]=q;x[1::2,1]=-q
        s.append(x)
    return np.array(s)
def weighted(c,a):
    c=np.asarray(c,dtype=float);x=a*c;m=x.max();w=np.exp(x-m)
    logZ=float(m+np.log(w.mean()));mom=float(np.dot(w,c)/w.sum())
    ess=float(w.sum()**2/np.dot(w,w))
    return dict(a=a,log_mgf=logZ,energy_over_U=mom/2,ess=ess,max_overlap=int(c.max()),mean_overlap=float(c.mean()))
exact=[]
for h in [0,1,2]:
    p=enum_steps(h);n=len(p);m=p.shape[1]
    # enumerate every ordered pair, in batches
    counts=[]
    for i in range(n):
       counts.extend(common(np.repeat(p[i:i+1],n,axis=0),p).tolist())
    counts=np.array(counts);mir=mirror(p)
    for i in range(n):assert np.array_equal(common(np.repeat(mir[i:i+1],n,axis=0),mir),2*counts[i*n:(i+1)*n])
    # verify exact same-edge heat kernel formula: C enters renormalized norm and energy.
    exact.append(dict(h=h,path_length=2*m,paths=n,pairs=n*n,moments=[weighted(2*counts,a) for a in [.005,.02,.05,.1]],hist=np.bincount(2*counts).tolist()))
# Monte Carlo long paths, compare exactly same diagonal embedding but iid increments.
mc=[]
for h in [2,3,4,5,6]:
    m=2*3**h;N=12000 if h<=4 else 5000
    all_b=[];all_u=[]
    for i in range(0,N,500):
       n=min(500,N-i)
       a=bpp_steps(h,n);b=bpp_steps(h,n);x=2*common(a,b)
       # iid 3-choice monotone comparison, reflected same endpoint.
       dirs=np.array([[1,1],[1,-1],[-1,1]],dtype=np.int8)
       u=dirs[rng.integers(0,3,(n,m))];v=dirs[rng.integers(0,3,(n,m))]
       y=2*common(u,v)
       all_b.extend(x);all_u.extend(y)
    mc.append(dict(h=h,length=2*m,N=N,bpp=[weighted(all_b,a) for a in [.005,.02,.05]],iid=[weighted(all_u,a) for a in [.005,.02,.05]]))
# Explicit BPP theorem constants from characteristic-function bound, b=3, inherit 2.
alpha=math.log(2)/math.log(3);s=2*alpha
C=1+sum(2**j*math.cos(math.pi/4)**(3**(j-1)) for j in range(1,15))
assert C<5
# Take C0=5, PRE_Gamma(kT)<=C0²(4b)^(2alpha)(kT)^(-2alpha) for even T.
D=25*12**s
T=2*math.ceil((2*D*(1+1/(s-1)))**(1/s)/2)
beta=math.exp(-math.log(2)/(2*T));a_bridge=math.log(2)/(2*T);a_loop=math.log(2)/(64*T)
assert D*T**(-s)*(1+1/(s-1))<=.5
constants=dict(alpha=alpha,C_character=C,C_upper=5,s=s,D=D,T=T,beta=beta,a_bridge_strict=a_bridge,a_loop_strict=a_loop)
# Scale-growing compact neutral loop corrector using upper/lower deterministic drift.
# Realize a path of length R=4m, random step then drift, reflect transverse steps.
def detour(S,side):
    m=len(S);d=np.empty((2*m,2),dtype=int);d[::2]=S;d[1::2]=[side,1]
    return np.concatenate([d,-d[::-1]],axis=0)
def loop_current(up,low):
    J=defaultdict(int)
    for s,sgn in [(up,1),(low,-1)]:
       y=z=0
       for t,(u,v) in enumerate(s):
          e=(t,y,z,int(u),int(v));J[e]+=sgn;y+=u;z+=v
       assert y==0 and z==0
    return {e:v for e,v in J.items() if v}
def sym_paths(h):
    p=enum_steps(h);out=[]
    for x in p:
       for signs in product([-1,1],repeat=2):out.append(x*np.array(signs))
    return np.array(out)
def draw_paths(h,N):
    p=bpp_steps(h,N);return p*(2*rng.integers(0,2,(N,1,2),dtype=np.int8)-1)
def overlap_shifts(J,K):
    d=defaultdict(int)
    for e,v in J.items():
       for f,w in K.items():
          if e[3:]==f[3:]:d[(e[0]-f[0],e[1]-f[1],e[2]-f[2])]+=v*w
    return d
def gram_pair(J,K,k,a):
    d=overlap_shifts(J,K)
    return sum(v*np.cosh(a*v)*np.exp(1j*k*r[0]) for r,v in d.items() if v)
def signal(J,k):
    return sum(v*e[3]*np.exp(-1j*k*e[0]) for e,v in J.items())/2
def sig_formula(m,k):
    return (np.exp(-1j*k*m)-np.exp(-1j*k*(3*m-1)))*np.sin(m*k)/np.sin(k)
loop_results=[]
for h in [0,1,2]:
    m=2*3**h;R=4*m;k=2*np.pi/(16*R)
    if h==0:
       p=sym_paths(h);loops=[loop_current(detour(x,1),detour(y,-1)) for x in p for y in p]
       pairs=[(J,K) for J in loops for K in loops];signals=[signal(J,k) for J in loops]
       mode='exact'
    else:
       N=800 if h==1 else 220
       P=[draw_paths(h,N) for _ in range(4)]
       L1=[loop_current(detour(x,1),detour(y,-1)) for x,y in zip(P[0],P[1])]
       L2=[loop_current(detour(x,1),detour(y,-1)) for x,y in zip(P[2],P[3])]
       pairs=list(zip(L1,L2));signals=[signal(J,k) for J in L1+L2];mode='MC'
    sf=sig_formula(m,k);sm=np.mean(signals)
    if mode=='exact':assert abs(sf-sm)<1e-12
    data=[]
    for a in [0,.005,.02,.05]:
       o=np.array([gram_pair(J,K,k,a) for J,K in pairs])
       G=float(o.real.mean());se=float(o.real.std()/np.sqrt(len(o)))
       if mode=='exact':assert abs(o.imag.mean())<1e-10 and G>abs(sf)**2-1e-8
       # MC can underestimate Gram; explicitly do not certify gain from noisy point estimate.
       data.append(dict(a=a,gram=G,gram_over_R2=G/R**2,gram_SE=se,imag_mean=float(o.imag.mean()),gain_point=float(abs(sf)**2/G) if G>0 else None))
    loop_results.append(dict(h=h,R=R,k=k,mode=mode,pair_count=len(pairs),signal_formula=[sf.real,sf.imag],signal_sample=[sm.real,sm.imag],signal_over_R=float(abs(sf)/R),rows=data))
print(json.dumps(dict(constants=constants,exact=exact,mc=mc,loop_results=loop_results),indent=2))

