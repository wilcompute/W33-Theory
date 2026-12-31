import json,math
from itertools import combinations,product
import numpy as np
from scipy.special import logsumexp
I=list(combinations(range(4),2))
def P(k):
    g=np.exp(1j*k)-1; lam=np.vdot(g,g).real
    if lam<1e-20:return np.eye(6,dtype=complex)
    d=np.zeros((6,4),complex)
    for i,(a,b) in enumerate(I):d[i,b]=g[a]; d[i,a]=-g[b]
    return np.eye(6)-d@d.conj().T/lam
def sigma(K,b):
    A=np.zeros((6,6),complex)
    for alias in product(range(b),repeat=4):
        k=(K+2*np.pi*np.asarray(alias))/b
        S=np.array([sum(np.exp(1j*k[a]*r) for r in range(b)) for a in range(4)])
        w=np.array([np.exp(1j*(b-1)*(k[a]+k[c]))*
                    np.prod([S[j] for j in range(4) if j not in (a,c)])/(b*b)
                    for a,c in I])
        A+=w[:,None]*P(k)*w.conj()[None,:]
    pc=P(K)
    assert np.max(abs(A-pc@A@pc))<2e-10
    assert np.linalg.eigvalsh(A).max()<=b*b+1e-10
    eig=np.linalg.eigvalsh(A)
    return {'projection_error':float(np.max(abs(A-pc))),
            'nonzero_eigs':eig[eig>1e-9].tolist()}
def dimension_check(d,b):
    I0=list(combinations(range(d),2)); K=np.arange(1,d+1)*1e-4
    A=np.zeros((len(I0),len(I0)),complex)
    for alias in product(range(b),repeat=d):
        k=(K+2*np.pi*np.asarray(alias))/b; g=np.exp(1j*k)-1
        M=np.zeros((len(I0),d),complex)
        for i,(a,c) in enumerate(I0):M[i,a]=-g[c];M[i,c]=g[a]
        Q=np.eye(len(I0))-M@M.conj().T/np.vdot(g,g).real
        v=np.array([sum(np.exp(1j*k[a]*r) for r in range(b)) for a in range(d)])
        w=np.array([np.exp(1j*(b-1)*(k[a]+k[c]))*np.prod([v[j] for j in range(d) if j not in (a,c)])/b**(d/2)
                   for a,c in I0])
        A+=w[:,None]*Q*w.conj()[None,:]
    es=np.linalg.eigvalsh(A); es=es[es>1e-9]
    expected=b**(d-4)
    assert np.allclose(es,expected,rtol=2e-5)
    return {'expected':expected,'nonzero_eigs':es.tolist()}
def chain(b):
    # Direct chain identity on individual fine plaquettes and explicit section.
    def boundary(x,J):
        C={}
        for j,a in enumerate(J):
            I=J[:j]+J[j+1:]
            y=list(x);y[a]+=1
            C[(tuple(y),I)]=(-1)**j
            C[(x,I)]=(-1)**(j+1)
        return C
    def add(C,k,v):
        if k is None:return
        C[k]=C.get(k,0)+v
        if C[k]==0:del C[k]
    def coarse(x,J):
        if any(x[a]%b!=b-1 for a in J):return None
        return tuple(a//b for a in x),J
    n=0
    for J in I:
        for x in product(range(2*b),repeat=4):
            left={}
            for (y,K),v in boundary(x,J).items():add(left,coarse(y,K),v)
            c=coarse(x,J);right={} if c is None else boundary(*c)
            assert left==right;n+=1
        im={}
        for aa,cc in product(range(b),repeat=2):
            x=[0]*4;x[J[0]]=aa;x[J[1]]=cc
            add(im,coarse(tuple(x),J),1)
        assert im=={((0,)*4,J):1}
    return n
def theta_example(beta,s):
    n=np.arange(-1000,1001,dtype=float);w=np.exp(-n*n/(2*beta));w/=w.sum()
    var=w@(n*n)
    hessian=1/beta+s*s*(1/beta-var/beta**2)
    # p(y) from actual two independent coordinates is exactly discrete Gaussian
    vals=[]
    for y in range(-4,5):
        theta=logsumexp(-(n+s*y)**2/(2*beta))-logsumexp(-n**2/(2*beta))
        vals.append(abs(theta))
    assert max(vals)<1e-12
    return {'coarse_variance':float(var),'Taylor_precision_of_chosen_extension':float(hessian),
            'max_integer_theta_log_correction':float(max(vals))}
out={'dimension_scaling':{d:{b:dimension_check(d,b) for b in (2,3)} for d in (3,4,5)},'chain_checks':{b:chain(b) for b in (2,3,4)},
    'aliases':{b:{str(k):sigma(np.array([k,.7*k,-.3*k,.2*k]),b) for k in (.5,.1,.01,.001)}
               for b in (2,3,4,8)},
    'harmonic_at_K_zero':{b:sigma(np.zeros(4),b) for b in (2,3,4,8)},
    'section_example':{str(beta):{s:theta_example(beta,s) for s in (0,1,10,100)} for beta in (.2,.5,1)}}
print(json.dumps(out,indent=2))
