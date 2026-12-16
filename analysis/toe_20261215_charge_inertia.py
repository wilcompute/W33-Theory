"""Sharpen tails and certify inertia on the neutral regular-vertex charges.
Eigenvectors only propose integer bases. All acceptance tests use exact
integers and fractions. Congruence bounds retain all off-diagonal errors.
"""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter,defaultdict
import numpy as np
import math,json
from toe_20261215_integer_law import unit,graph,read,original,patterns,bounds,comps,K
from toe_20261215_certified_continuum_tail import tail,Z,adjacent_tail
P=Path(__file__).parent

def monomials(slots):
    # Close the indicated pairs and their complements.
    eps=[0]*64
    psi=[1]+[0]*63
    for s in range(1,64):
        total=sum(psi[s^(1<<j)] for j in range(6) if s>>j&1)
        if s in slots or 63-s in slots or s==63:eps[s]=total
        else:psi[s]=total+sum(eps[j]*psi[s^j] for j in range(1,s) if j&s==j)
    return eps[-1]
assert [monomials(t) for t in [[],[3],[3,5]]]==[720,816,912]

@lru_cache(None)
def sharpen(n,d,kind):
    # Bound the sum over all excluded words including the net square.
    # Z=10/3 and Z4=8/3 dominate the two-sided inverse-power sums.
    # C2(h) = 2 Z_exact / h^2 - 6/h^4 for h!=0 by partial fractions.
    Z4=F(8,3)
    if kind=='adjacent':
        # Regular targets use the k^2 numerator. The summand is bounded
        # by |h|^-4 |k|^-4 |h-k|^-2. Union the three cutoff exclusions.
        return 720*((8+32)*Z4*tail(6,K)+32*Z*tail(8,K))
    if kind=='extra':
        return 816*(Z4*tail(6,K)+tail(4,K)*F(12,5))/2
    if d==6:return 720*tail(10,K)
    H=20
    def pair(h):return 2*Z/h**2-F(6,h**4)
    def large(h):return F((K+1)**2,(K+1-h)**2)*tail(4,K)
    def both(f):return 2*sum(f(h) for h in range(1,H+1))
    if d==5:
        # Four singles and one double.
        return 720*(2*Z*tail(8,H)+both(lambda h:2*large(h)/h**6))/2
    assert d==4
    if max(n)==2:
        # Two singles, two doubles. Neither double can have zero net.
        return 720*((2*Z)**2*tail(6,H)+both(lambda h:4*large(h)*pair(h)/h**2))/4
    # One triple. At most two cancelling pairs within it.
    return 912*((4*Z**2+Z4)*tail(6,H)+both(lambda h:6*Z*large(h)/h**4))/6

@lru_cache(None)
def improvement(kind,d,g,col):
    ns={'adjacent':[(1,)*6],'extra':[(1,1,1,1,2)]}.get(kind,comps(6,d))
    old=new=F(0)
    for n in ns:
        old+=bounds(K,n,d,kind)[0]*F(46**5,g**4*col)
        new+=sharpen(n,d,kind)*F(4,g**4*col*K**2)
    assert 0<new<=old
    return old,new

def tails(E,L0,m):
    L,targets,jobs=patterns(E,L0,m)
    masks=[int.from_bytes(row,'little') for row in np.packbits(L.T!=0,axis=1)]
    low={v for i in m for v in E[i]}
    lookup={L[:,k].tobytes():k for k in range(len(E)) if k not in m}
    assert len(lookup)==157
    sums=defaultdict(lambda:[F(0),F(0)])
    for U,A,kind,R in jobs:
        ids=U
        if kind=='extra':
            j=lookup[A[:,-1].tobytes()]
            ids=U+[j]
        vec=[0]
        for i in ids:vec.extend([x^masks[i] for x in vec])
        g=min(x.bit_count() for x in vec if x)
        col=min(masks[i].bit_count() for i in ids)
        old,new=improvement(kind,len(U),g,col)
        freq=Counter(x for e in U for x in E[e])
        R=sorted(x for x,t in freq.items() if t>=2 and x not in low)
        for i in R:
            for j in R:
                if j>=i:
                    sums[i,j][0]+=old
                    sums[i,j][1]+=new
    return sums

def index(K):
    n=len(K)
    Q=np.linalg.qr(np.vstack([np.eye(n-1),-np.ones(n-1)]))[0]
    ev,Y=np.linalg.eigh(Q.T@K.astype(float)@Q)
    B=np.rint((Q@Y)*10**9).astype(np.int64)
    B[-1]=-np.sum(B[:-1],axis=0)
    assert not np.any(B.sum(0))
    Z=B.astype(object)
    A=Z.T@K.astype(object)@Z
    d=A.diagonal()
    margin=2*abs(d)-abs(A).sum(1)
    assert min(margin)>0
    return int(sum(d<0)),str(min(margin))

def main():
    E,_,_,_=graph()
    L0=original(E)
    rows=[];hist=Counter()
    for r in read('charge_response')['rows']:
        m=r['deleted'];V=r['regular_vertices']
        sums=tails(E,L0,m)
        A=np.zeros((74,74),np.int64)
        B=np.zeros_like(A)
        vals=[]
        for a,b,lo,hi,v in r['entries']:
            old,new=sums[a,b]
            assert hi-lo>=2*old*unit
            # Remove only the analytically known old tails. Preserve
            # already outward rounded finite-sum intervals.
            delta=math.floor((old-new)*unit)
            lo+=delta;hi-=delta
            assert lo<=v<=hi
            i,j=V.index(a),V.index(b)
            A[i,j]=A[j,i]=v
            B[i,j]=B[j,i]=max(v-lo,hi-v)
            vals.append([a,b,lo,hi])
        assert np.all(A-B>=0) and np.all(np.diag(A-B)>0)
        R=np.diag(B.sum(1))
        high,gh=index(A-R)
        low,gl=index(A+R)
        Q=np.linalg.qr(np.vstack([np.eye(73),-np.ones(73)]))[0]
        vals0,Y=np.linalg.eigh(Q.T@A@Q)
        # Search for a small integer neutral witness. Add +/-1 on
        # balanced sets of sites ranked by the lowest eigenvector.
        y=np.argsort(Q@Y[:,0])
        witness=None
        for k in range(1,38):
            z=np.zeros(74,dtype=np.int64);z[y[:k]]=-1;z[y[-k:]]=1
            c=int(z@(A+R)@z)
            if c<0:
                witness=dict(plus=[V[i] for i in y[-k:]],minus=[V[i] for i in y[:k]],upper=c)
                break
        if witness is None:
            z=np.rint((Q@Y[:,0])*200).astype(np.int64)
            z[-1]=-sum(z[:-1]);c=int(z@(A+R)@z)
            assert c<0
            witness=dict(values=z.tolist(),upper=c)
        hist[low,high]+=r['orbit_size']
        rows.append(dict(deleted=m,orbit_size=r['orbit_size'],index_lower=low,index_upper=high,
                         lower_test_margin=gl,upper_test_margin=gh,negative_witness=witness,
                         intervals=vals))
        print(m,low,high,'radius',max(R.diagonal())/1e10,flush=True)
    return dict(denominator=unit,index_histogram=[dict(lower=a,upper=b,matchings=n) for (a,b),n in sorted(hist.items())],
        rows=rows,scope='Inertia of the sixth-order form on the 73-dimensional neutral subspace supported on regular vertices. No statement about positivity of the total energy, convergence at physical coupling, or dynamical ghosts.')
if __name__=='__main__':
    r=main()
    (P/'toe_20261215_charge_inertia_results.json').write_text(json.dumps(r,separators=(',',':'))+'\n')
