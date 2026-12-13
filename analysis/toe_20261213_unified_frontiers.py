"""Exact anomaly and homogeneous spectrum certificates; microscopic paths and bundle reduction."""
import itertools as it
import math,json,sys
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from toe_20261213_bps_rigidity import phi,modrank
rng=np.random.default_rng(20261213)

# Exceptional characters in the SU(3)^3 Cartan coordinates.
w=[(1,0),(-1,1),(0,-1)]
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def conj(a):return Counter({tuple(-x for x in k):v for k,v in a.items()})
def tens(a,b):
    c=Counter()
    for x,m in a.items():
        for y,n in b.items():c[plus(x,y)]+=m*n
    return c
r=Counter()
for s in range(3):
    for u,v in it.product(w,repeat=2):
        x=[0]*6;x[2*s:2*s+2]=u;t=(s+1)%3;x[2*t:2*t+2]=[-a for a in v];r[tuple(x)]+=1
L=list(r.elements());a=Counter(plus(x,y) for x,y in it.combinations(L,2))
s=Counter(plus(x,y) for x,y in it.combinations_with_replacement(L,2))-conj(r)
z=(0,)*6;adj=Counter({z:6})
for i in range(3):
    for u,v in it.permutations(w,2):
        t=[0]*6;t[2*i:2*i+2]=[x-y for x,y in zip(u,v)];adj[tuple(t)]+=1
for u,v,t in it.product(w,repeat=3):
    q=u+v+t;adj[q]+=1;adj[tuple(-x for x in q)]+=1
reps={'27':r,'78':adj,'351':a,'351p':s,'650':tens(r,conj(r))-adj-Counter({z:1})}
assert [sum(R.values()) for R in reps.values()]==[27,78,351,351,650]
H=(1,0,0,0,0,0);J=(1,2,3,4,5,6)
def mom(R,h,k):return sum(m*sum(x*y for x,y in zip(t,h))**k for t,m in R.items())
M=[[sum(R.values()) for R in reps.values()]]+[[mom(R,h,k) for R in reps.values()] for h,k in [(H,2),(H,4),(H,6),(J,6)]]
assert modrank(M)[0]==4
def signed(n,singlet):
    C=Counter({z:singlet})
    for m,R in zip(n,reps.values()):
        for t,v in R.items():C[t]+=m*v
    return {t:v for t,v in C.items() if v}
big=[-13,18,-25,-28,27];small=[-1,1,-1,-1,1]
def polynomial_zero(C,k):
    for indices in it.combinations_with_replacement(range(6),k):
        assert sum(v*math.prod(t[i] for i in indices) for t,v in C.items())==0
for C in [signed(big,0),signed(small,1)]:
    for k in [0,2,4,6]:polynomial_zero(C,k)
for k in [1,3]:polynomial_zero(r,k)
for k in [8]:polynomial_zero(signed(small,1),k)
# First possible even trace difference is order ten, and is nonzero.
assert mom(signed(small,1),(0,0,0,1,1,2),10)!=0
def indexchar(R):
    a=Counter()
    for t,m in R.items():a[t[2:]]+=m*(t[0]+2*t[1])**3
    assert all(v%(-6)==0 for v in a.values())
    a={t:v//(-6) for t,v in a.items()}
    return {t:a.get(t,0)-a.get(tuple(-x for x in t),0) for t in set(a)|{tuple(-x for x in k) for k in a} if a.get(t,0)-a.get(tuple(-x for x in t),0)}
def sym(p,sg=1):return Counter(tuple(sg*sum(v[j] for v in z) for j in range(2)) for z in it.combinations_with_replacement(w,p))
def su3(p,q):
    A=tens(sym(p),sym(q,-1))
    return A-(tens(sym(p-1),sym(q-1,-1)) if p and q else Counter())
def decomp(c):
    c={k:v for k,v in c.items() if v};out={}
    while c:
        k=max(c,key=lambda x:(sum(x),x));v=c[k]
        assert min(k)>=0;out[k]=v
        for a,m in su3(*k[:2]).items():
            for b,n in su3(*k[2:]).items():
                t=a+b;c[t]=c.get(t,0)-v*m*n
                if c[t]==0:del c[t]
    return out
def ledger(n):
    c=Counter()
    for m,R in zip(n,reps.values()):
        for t,v in indexchar(R).items():c[t]+=m*v
    d=decomp(c);out={t:v for t,v in d.items() if v>0}
    for h in [(1,2,0,0),(0,0,1,2)]:
        assert mom(c,h,3)==0
    return [{'dynkin_labels':list(t),'multiplicity':v,'dimension':sum(su3(*t[:2]).values())*sum(su3(*t[2:]).values())} for t,v in sorted(out.items())]
ld=ledger(small);assert sum(r['multiplicity']*r['dimension'] for r in ld)==336
assert sum(r['multiplicity']*r['dimension'] for r in ledger(big))==9300
# SU(3) flux in E8, using E6 x SU3 instead of trinification.
e8H={k:54*(1+(-1)**k)+2**k+(-2)**k+2*(1+(-1)**k) for k in (2,4,6)}
assert e8H=={2:120,4:144,6:240}

# Exact G2 -> SU3 branching via cancellation of long-root denominator.
def refl(v,i):
    x,y=v;return (-x+3*y,y) if i==0 else (x,x-y)
def orbit(v):
    d={v:1};todo=[v]
    while todo:
        a=todo.pop()
        for i in range(2):
            b=refl(a,i)
            if b not in d:d[b]=-d[a];todo.append(b)
    return d
def partition(x,y):return max(0,min(y,x-y)+1) if x>=y>=0 else 0
def branch(p,q,u,v):
    lam=(2*p+3*q,p+2*q);mu=(u+2*v,u+v)
    return sum(s*partition(x-5-mu[0],y-3-mu[1]) for (x,y),s in orbit((lam[0]+5,lam[1]+3)).items())
def dim(p,q):return (p+1)*(q+1)*(p+q+2)*(p+2*q+3)*(p+3*q+4)*(2*p+3*q+5)//120
def cas(p,q):return Q(p*p+3*q*q+3*p*q+5*p+9*q,3)
def cas3(u,v):return Q(u*u+v*v+u*v+3*u+3*v,3)
for p,q in it.product(range(5),repeat=2):
    if p+q>4:continue
    bs=[(u,v,branch(p,q,u,v)) for u,v in it.product(range(10),repeat=2) if branch(p,q,u,v)]
    assert sum((u+1)*(v+1)*(u+v+2)//2*m for u,v,m in bs)==dim(p,q)
kk={}
for name,(u,v) in [('singlet',(0,0)),('fundamental',(1,0)),('adjoint',(1,1))]:
    vals=Counter()
    for p,q in it.product(range(16),repeat=2):
        m=branch(p,q,u,v)
        if m:vals[3*(cas(p,q)-cas3(u,v))]+=m*dim(p,q)
    kk[name]=[[int(e),m] for e,m in sorted(vals.items())[:8]]
assert kk['fundamental'][:3]==[[2,7],[8,14],[10,27]]
assert kk['adjoint'][:3]==[[3,14],[5,27],[12,128]]

# Positive two-plaquette interference amplitude; ideal constant curvature holonomies.
def su():
    a=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));a=a-a.conj().T
    return (a-np.trace(a)*np.eye(3)/3)/np.linalg.norm(a)
def U(F,e):
    t,V=np.linalg.eigh(1j*F);return (V*np.exp(-1j*e*t))@V.conj().T
def tf(a):return a-np.trace(a)*np.eye(3)/3
F=[su() for _ in range(6)];pairs=[(0,1,1),(2,3,-1),(4,5,1)]
target=tf(sum(s*(F[a]@F[b]+F[b]@F[a]) for a,b,s in pairs));loop=[]
for e in [.2,.1,.05,.025]:
    V=[U(f,e*e) for f in F];D=[(v-v.conj().T)/2 for v in V]
    q=sum(s*(D[a]@D[b]+D[b]@D[a]) for a,b,s in pairs);terms=[]
    for a,b,s in pairs:
        for i,j in [(a,b),(b,a)]:
            for x,y in it.product([1,-1],repeat=2):
                terms.append(s*x*y*(V[i] if x==1 else V[i].conj().T)@(V[j] if y==1 else V[j].conj().T))
    lcu=sum(terms)/24
    assert np.max(abs(lcu-q/6))<1e-14
    prob=np.linalg.norm(tf(lcu))**2/3
    loop.append({'spacing':e,'joint_probability':float(prob),'normalized_continuum_error':float(np.linalg.norm(tf(q)/e**4-target))})
assert loop[-1]['normalized_continuum_error']<1e-6

# Local graph embedding: six normal second fundamental forms span spatial symmetric tensors.
ps=list(it.combinations_with_replacement(range(4),2))
Ks=[]
for i,j in it.combinations_with_replacement(range(1,4),2):
    A=np.zeros((4,4),int);A[i,j]=A[j,i]=1;Ks.append(A)
def flat(a):return [a[i,j] for i,j in ps]
W=np.array([flat(a) for a in Ks]).T
symbol=[]
for k in [np.array([1,0,0,0]),np.array([1,0,0,1]),np.array([0,0,0,1])]:
    gauge=np.array([flat(np.outer(k,e)+np.outer(e,k)) for e in np.eye(4,dtype=int)]).T
    symbol.append(modrank(np.column_stack([W,gauge]))[0]-modrank(gauge)[0])
assert symbol==[6,6,3]
gauss1212=-sum(int(K[1,1]*K[2,2]-K[1,2]**2) for K in Ks)
assert gauss1212==1

# Explicit numerical candidate for six-section rank reduction of stable rank11 bundle.
I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
G=np.array([np.kron(X,I),np.kron(Y,X),np.kron(Y,Y),np.kron(Y,Z),np.kron(Z,I)])
b=1j*np.eye(7)[-1]
def P4(n):return (np.eye(4)-np.einsum('...i,ijk->...jk',n,G))/2
def P6(n):
    p=(np.eye(7)-n[...,None]*n[...,None,:]+1j*np.einsum('...i,ijk->...kj',n,phi))/2
    v=n-b;u=np.eye(7)-v[...,None]*v[...,None,:].conj()/(1-n@b.conj())[...,None,None]
    return (u@p@u.conj().swapaxes(-1,-2))[...,:6,:6]
def proj(n,m):
    p=P4(n);q=P6(m);a=np.zeros(n.shape[:-1]+(34,34),complex)
    a[...,:24,:24]=np.einsum('...ij,...kl->...ikjl',p,q).reshape(n.shape[:-1]+(24,24))
    a[...,24:28,24:28]=p;a[...,28:,28:]=q
    return a
rng=np.random.default_rng(20261213)
def pts(n):
    x=rng.normal(size=(n,5));y=rng.normal(size=(n,7))
    return x/np.linalg.norm(x,axis=1)[:,None],y/np.linalg.norm(y,axis=1)[:,None]
def gram(w,c):return c.conj().T@w@c
p=proj(*pts(512));best=None
for seed in range(24):
    c=np.random.default_rng(seed).normal(size=(34,6))+1j*np.random.default_rng(seed+200).normal(size=(34,6))
    c=np.linalg.qr(c)[0];score=np.min(np.linalg.eigvalsh(gram(p,c)))
    if best is None or score>best[0]:best=(score,seed,c)
assert best[1]==16
c=best[2];n,m=pts(4096);p=proj(n,m);vals=np.linalg.eigvalsh(gram(p,c))[:,0]
q=p[:128]@c;H=c.conj().T@q
R=p[:128]-q@np.linalg.solve(H,q.conj().swapaxes(-1,-2))
res=max(np.max(abs(R@R-R)),np.max(abs(np.trace(R,axis1=1,axis2=2)-5)))
assert min(vals)>0 and res<1e-10
local=[]
try:
    from scipy.optimize import minimize
except ImportError:
    minimize=None
if minimize is not None:
    def obj(z):
        n=z[:5];m=z[5:]
        return np.linalg.eigvalsh(gram(proj(n/np.linalg.norm(n),m/np.linalg.norm(m)),c))[0]
    for i in np.argsort(vals)[:20]:
        sol=minimize(obj,np.r_[n[i],m[i]],method='BFGS',options={'gtol':1e-8,'maxiter':350})
        local.append(float(sol.fun))
# Sampling and optimization are explicitly NOT a global certificate.
out=dict(anomaly_trace_table=M,anomaly_relation_without_singlet=big,
         anomaly_relation_with_one_singlet=small,
         exact_zero_polynomial_degrees=[0,2,4,6],small_relation_also_degree8=True,
         small_relation_index_ledger=ld,large_relation_index_ledger=ledger(big),
         E8_internal_trace=e8H,KK_covariant_scalar_towers=kk,
         loop_interference=loop,equal_weight_radius_over_spacing=(25/144)**.25,
         embedding_quotient_ranks=symbol,embedding_gauss_1212=gauss1212,
         rank5_candidate_seed=best[1],rank5_candidate_training_min=float(best[0]),
         rank5_candidate_test_min=float(min(vals)),rank5_candidate_residual=float(res),
         rank5_candidate_local_minima=local,rank5_globally_certified=False)
print(json.dumps({k:v for k,v in out.items() if k not in ['large_relation_index_ledger','small_relation_index_ledger','rank5_candidate_local_minima']},indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
