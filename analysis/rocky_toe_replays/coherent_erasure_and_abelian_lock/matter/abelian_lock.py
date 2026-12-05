"""Opposite-flux locking of the two-ended SU(2) link: exact H2/H4 and sparse physical ED."""
from itertools import product, permutations
import sympy as sy
from math import sqrt
import numpy as np
from scipy.linalg import polar
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh

def analytical():
    u,m,d,M=sy.symbols('u m d M', positive=True)
    p={0:u*m*m,1:(1-u*m*(m+1))/2,-1:(1-u*m*(m-1))/2}
    r=sy.factor(sum(p[a]*p[-b]/(d+M*(a+b)**2) for a,b in product(p,repeat=2)))
    assert sy.factor(sy.diff(r,m,4)/24)==6*M**2*u**2/(d*(d+M)*(d+4*M))
    r0=sy.factor(sy.limit(r,M,sy.oo)*d)
    assert sy.expand(r0-(sy.Rational(1,2)+(-u+u*u/2)*m*m+3*u*u*m**4/2))==0
    for S,x,y in [(1,0,1),(sy.Rational(3,2),sy.Rational(1,2),sy.Rational(3,2))]:
        print('finite lock return difference spin',S,sy.factor((r.subs(m,y)-r.subs(m,x)).subs(u,1/(S*(S+1)) if not isinstance(S,int) else sy.Rational(1,S*(S+1)))))
    # Independent path count of the pure circulating offdiagonal. Prefixes explicitly
    # accumulate two endpoint shifts on each edge and the matter occupancy on each site.
    denom={}
    for order in permutations(range(4)):
        o=set(); ev=[]
        for e in order[:-1]:
            o.symmetric_difference_update((e,(e+1)%4)); ev.append(len(o))
        denom[tuple(ev)]=denom.get(tuple(ev),0)+1
    assert denom=={(2,2,2):16,(2,4,2):8}
    pref=sum(sy.Rational(n,np.prod(q)) for q,n in denom.items())
    assert pref/16==sy.Rational(5,32)
    print('square path denominators',denom,'prefactor',-pref/16)

def physical(S,M):
    a=int(2*S)
    # state: incoming-link end 2m, outgoing-link end 2m, vacuum=None or triplet charge q
    V=[(x,y,q) for x,y in product(range(-a,a+1,2),repeat=2) for q in (None,-1,0,1)
       if x+y+2*(q or 0)==0]
    ix={st:i for i,st in enumerate(V)}
    K=S*(S+1)
    trans={}
    for i,(x,y,q) in enumerate(V):
        for j,z in enumerate((x,y)):
            m=z/2
            out=[]
            for s in (-1,0,1):
                if abs(z+2*s)>a or (q is not None and q!=s):continue
                w=list((x,y));w[j]+=2*s
                v=(w[0],w[1],-s if q is None else None)
                norm=m if not s else sqrt(K-m*(m+s))/sqrt(2)*(s if q is None else -s)
                if norm:out.append((ix[v],norm/sqrt(K)))
            trans[i,j]=out
    Q=list(product(range(len(V)),repeat=4)); L=len(Q)
    ids={q:i for i,q in enumerate(Q)}
    R=[];C=[];W=[];E=[]
    band=[ids[(ix[(-m,m,None)],)*4] for m in range(-a,a+1,2)]
    for j,q in enumerate(Q):
        E.append(sum(V[i][2] is not None for i in q)+M*sum(((V[q[e]][1]+V[q[(e+1)%4]][0])/2)**2 for e in range(4)))
        for e in range(4):
            f=(e+1)%4
            for l,z in trans[q[e],1]:
                for r,w in trans[q[f],0]:
                    q1=list(q);q1[e]=l;q1[f]=r
                    R.append(ids[tuple(q1)]);C.append(j);W.append(-z*w)
    H=coo_matrix((W,(R,C)),shape=(L,L)).tocsr()
    assert abs(H-H.T).max()<1e-14
    return H,np.array(E),band

def check_ED():
    for S,M in [(0.5,1),(1.,1),(1.,4)]:
        H,E,ix=physical(S,M)
        print('sector',S,M,'dimension',len(E),'band',len(ix))
        for h in (.06,.03,.015):
            values,W=eigsh(diags(E)+h*H,k=len(ix),which='SA',tol=2e-14,v0=np.linspace(1,2,len(E)))
            Q,_=polar(W[ix,:])
            HE=(Q*values)@Q.T
            ring=np.diag(HE,1)/h**4
            m=np.arange(-S,S)
            expected=-5/32*(1-m*(m+1)/(S*(S+1)))**4
            print('h',h,'scaled ring',ring,'error',max(abs(ring-expected)))
        assert max(abs(ring-expected))<.005

def strict_ED():
    h=.015
    for S,K0,diag0 in [(.5,-10/9,[1/81,1/81]),(1.,-1.,[-1/32,1/8,-1/32])]:
        H,E,ix=physical(S,100.)
        loc=np.flatnonzero(E<=4)
        ii=np.searchsorted(loc,ix)
        ei,W=eigsh(diags(E[loc])+h*H[loc][:,loc],k=len(ix),which='SA',tol=2e-14,
                   v0=np.linspace(1,2,len(loc)))
        Q,_=polar(W[ii,:])
        H4=((Q*ei)@Q.T-K0*h*h*np.eye(len(ix)))/h**4
        print('strict num',S,'dimension',len(loc),'4th diag',H4.diagonal(),'exact',diag0)
        assert max(abs(H4.diagonal()-diag0))<.0006

if __name__=='__main__':
    analytical()
    check_ED()
    strict_ED()
