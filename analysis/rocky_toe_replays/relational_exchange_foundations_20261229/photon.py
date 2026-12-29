"""Exact coherent Wilson path comparator, with finite current-cutoff replays.
Full model theorem uses untruncated compact rotors; truncations are numerical controls.
Run OPENBLAS_NUM_THREADS=1 python photon.py
"""
import itertools,json,math
import numpy as np
from scipy.sparse import coo_matrix,eye
from scipy.sparse.linalg import eigsh,expm_multiply
def mat(n,edges,q,M,K):
    states=[]
    for a in itertools.product(range(-M,M+1),repeat=n-1):
        b=q-sum(a)
        if abs(b)<=M: states.append(a+(b,))
    lookup={a:i for i,a in enumerate(states)}
    I=[];J=[];V=[]
    for i,a in enumerate(states):
        I.append(i);J.append(i);V.append(sum(x*x for x in a)/2)
        for x,y in edges:
            for s in (-1,1):
                b=list(a); b[x]+=s;b[y]-=s
                j=lookup.get(tuple(b))
                if j is not None:I.append(j);J.append(i);V.append(-K/2)
    A=coo_matrix((V,(I,J)),shape=(len(states),len(states))).tocsr()
    return A,states,lookup
def gs(A):
    e,v=eigsh(A,k=1,which='SA',v0=np.ones(A.shape[0]),tol=2e-12)
    v=v[:,0];v*=np.sign(v.sum())
    return e[0],v
def trial(n,edges,K,M,deliberate_cutoff_failure=False):
    A,v0,_=mat(n,edges,0,M,K)
    B,v1,ix=mat(n,edges,1,M+1,K)
    E,a=gs(A);F,b=gs(B)
    d=F-E
    S=np.zeros((len(v1),n))
    for j,v in enumerate(v0):
        for i in range(n):
            w=list(v);w[i]+=1
            S[ix[tuple(w)],i]=a[j]
    f=S.mean(axis=1);p=float(f@f)
    direct=float(f@(B@f)-E*p)/p
    ideal=1/(2*n*p)
    G=np.zeros((n,n))
    for i,j in edges:G[i,j]=G[j,i]=1
    lap=G.sum(axis=1)
    lam=np.linalg.eigvalsh(np.diag(lap)-G)[1]
    c=max(0.,1-(M*M/K+float(lap[0])*math.sin(math.pi/(2*M+2))**2)/lam) if K else 0.
    if K:
        c=max([0.]+[1-(m*m/K+float(lap[0])*math.sin(math.pi/(2*m+2))**2)/lam for m in range(1,100)])
    vals=[]
    for t in (.2,1.,3.):
        X=expm_multiply(-t*(B-E*eye(len(v1),format='csr')),S[:,0],traceA=-t*(B.diagonal().sum()-E*len(v1)))
        bare=float(S[:,0]@X)
        lower=p*math.exp(-t*direct)
        assert bare+1e-11>=lower,(n,K,M,t,bare,lower)
        vals.append([t,bare,lower,p*math.exp(-t*ideal)])
    if not deliberate_cutoff_failure:
        assert d>=1/(2*n)-5e-4,(n,K,M,d)
        assert abs(direct-ideal)<5e-4,(n,K,M,direct,ideal)
        assert all(v[1]<=1+1e-8 for v in vals)
    else:
        assert d<0 and vals[-1][1]>1 # deliberately underconverged, not physical
    assert d<=direct+1e-9
    assert p+1e-8>=c
    return dict(deliberate_cutoff_failure=deliberate_cutoff_failure,n=n,K_over_U=K,cutoff=M,n0=len(v0),n1=len(v1),graph_gap=float(lam),p=p,analytic_p_lower=c,charge_gap=d,flat_lower=1/(2*n),upper_ideal=ideal,upper_cutoff=direct,trial_defect=direct-ideal,ground_overlap2=float((S[:,0]@b)**2),wilson=vals)
out=[]
for n,name,edges,M in [(2,'K2',[(0,1)],20),(3,'K3',list(itertools.combinations(range(3),2)),18),(4,'C4',[(0,1),(1,2),(2,3),(3,0)],17),(4,'K4',list(itertools.combinations(range(4),2)),17),(6,'K33',[(i,j) for i in range(3) for j in range(3,6)],4)]:
    for K in ([.3,2.,10.,30.,100.] if n<5 else [.3,1.]):
        t=trial(n,edges,K,M);t['graph']=name;out.append(t)
bad=trial(6,[(i,j) for i in range(3) for j in range(3,6)],30.,3,True);bad['graph']='K33';out.append(bad)
# Analytic constants for degree-six Ramanujan Cayley family, no large-graph ED claimed.
const=[]
d=6;lam=6-2*math.sqrt(5)
for K in [30.,50.,100.,200.,500.,1000.]:
    cand=[(1-(m*m/K+d*math.sin(math.pi/(2*m+2))**2)/lam,m) for m in range(1,1000)]
    c,m=max(cand)
    const.append(dict(K_over_U=K,lambda_min=lam,m=m,c=c,per_length_at_T_equals_W=(math.log(1/c)+1/(2*c)) if c>0 else None))
# Certified pointwise Poincare identity tested on finite transitive examples.
rng=np.random.default_rng(20261229)
tests=0;maxp=0
for n,edges in [(4,[(0,1),(1,2),(2,3),(3,0)]),(6,[(i,j) for i in range(3) for j in range(3,6)]),(12,list({tuple(sorted((i,(i+k)%12))) for i in range(12) for k in [1,3]}))]:
    G=np.zeros((n,n))
    for i,j in edges:G[i,j]=G[j,i]=1
    lam=np.linalg.eigvalsh(np.diag(G.sum(axis=1))-G)[1]
    for _ in range(1000):
        z=np.exp(2j*math.pi*rng.random(n));lhs=sum(abs(z[i]-z[j])**2 for i,j in edges);rhs=lam*(n-abs(z.sum())**2/n)
        assert lhs+1e-12>=rhs;tests+=1;maxp=max(maxp,rhs-lhs)
# Check the finite square-torus shell bound in the established IR estimate.
square=[]
for L in [4,8,16,32,64,128,256,512]:
    q=2*math.pi*np.fft.fftfreq(L)
    E=2-np.cos(q[:,None])-np.cos(q[None,:])
    E[0,0]=np.inf
    S=float(np.sum(E**(-.5))/L**2)
    assert S<=math.sqrt(2)+1e-12
    square.append(dict(L=L,W=L*L,IR_sum=S,uniform_bound=math.sqrt(2),p_lower_at_K_over_U_8=1-S/math.sqrt(8)))
print(json.dumps(dict(cases=out,ramanujan_constants=const,poincare_tests=tests,poincare_max_violation=maxp,square_IR=square),indent=2))
