"""Replicate the sign test across every three-flag matching orbit.
A second cut enumeration uses the expansion bound of the original graph.
Only regular-to-regular charge coefficients are included.
"""
import itertools as it, math,json,tempfile
from collections import Counter
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
from toe_20261215_regular_signs import compile_dp,grid,comps,gap_lemma,bounds,SCALE
from toe_20261215_spectral_w33 import read,graph,adjacency
P=Path(__file__).parent

def original(E):
    G=adjacency(E)
    H=np.zeros((40,40),int)
    for i,j in E:H[i,j-40]=1
    A=H.T@H
    assert np.array_equal(A@A,6*A+4*np.ones_like(A))
    rows=[]
    idx={e:i for i,e in enumerate(E)}
    def visit(path):
        a=path[-1]
        if len(path)==8:
            if path[0] in G[a] and path[1]<a:
                row=np.zeros(160,np.int64)
                for i,j in zip(path,path[1:]+path[:1]):
                    row[idx[min(i,j),max(i,j)]]=1 if i<j else -1
                rows.append(row)
            return
        for b in G[a]:
            if b>path[0] and b not in path:visit(path+[b])
    for v in range(80):visit([v])
    assert len(rows)==1620
    return np.array(rows)

def patterns(E,L0,marks):
    L=L0[~np.any(L0[:,marks],axis=1)]
    # Rank lower bound mod 2. The real upper bound follows from the
    # oriented boundary and connectivity.
    basis={}
    for row in np.packbits(L!=0,axis=1):
        r=int.from_bytes(row,'little')
        while r and r.bit_length() in basis:r ^= basis[r.bit_length()]
        if r:basis[r.bit_length()]=r
    assert len(basis)==78
    S=[set() for _ in range(80)]
    for e,(i,j) in enumerate(E):
        if e not in marks:S[i].add(e);S[j].add(e)
    low={v for v in range(80) if len(S[v])==3}
    assert len(low)==6
    target={e for e,(a,b) in enumerate(E) if e not in marks and a not in low and b not in low}
    # Enumerate all small connected shores meeting a regular target.
    # Disconnected shores <=6 can only be pairs of degree-three vertices.
    shores={frozenset([i]) for i in range(80)}
    for e,(a,b) in enumerate(E):
        if e in marks:continue
        shores.add(frozenset([a,b]))
        for c in S[b]-{e}:shores.add(frozenset([a,b,*E[c]]))
        for c in S[a]-{e}:shores.add(frozenset([a,b,*E[c]]))
    jobs=[]
    for V in sorted(shores,key=lambda z:tuple(sorted(z))):
        T=set()
        for i in V:T^=S[i]
        if len(T)>6 or not T&target:continue
        U=sorted(T)
        d=len(U)
        assert d>=4
        A=L[:,U]*np.array([1 if E[e][0] in V else -1 for e in U])
        jobs.append((U,A,'bond',np.ones((1,d),int)))
        if d==4:
            # Include even disconnected extra columns if their Gram
            # cross term is nonzero. When zero, the quadratic recurrence
            # splits and the linked mixed coefficient vanishes exactly.
            sel=np.flatnonzero(np.any(A.T@L,axis=0))
            for j in sel:
                if j not in T:
                    jobs.append((U,np.column_stack([A,L[:,j]]),'extra',np.array([[1,1,1,1,0]])))
    for a in sorted(low):
        for e in sorted(S[a]):
            b=sum(E[e])-a
            if b in low:continue
            U=sorted(S[a]|S[b])
            if not target.intersection(U):continue
            assert len(U)==6
            R=np.array([[int(E[i][0]==v)-int(E[i][1]==v) for i in U] for v in (a,b)])
            jobs.append((U,L[:,U],'adjacent',R))
    return L,target,jobs

@lru_cache(None)
def swap_table(d):
    return np.array(list(it.permutations(range(d))))

def key(G,d,kind):
    # Canonicalize a bond only. The sum includes all multiplicity vectors.
    if kind!='adjacent' and d==4:
        perm=swap_table(d)
        if kind=='extra':
            perm=np.column_stack([perm,np.full(len(perm),4)])
        trials=G[perm[:,:,None],perm[:,None,:]].copy()
        if kind=='extra':
            c=trials[:,:4,4]
            mask=c[np.arange(len(c)),np.argmax(c!=0,axis=1)]<0
            trials[mask,:4,4]*=-1
            trials[mask,4,:4]*=-1
        return min(map(bytes,trials))
    return G.tobytes()

def assess(E,L0,row,fn,cache,K,only=None):
    L,target,jobs=patterns(E,L0,row['deleted'])
    if only is not None:target&=set(only)
    gamma=F(10_000_000,2**52-10_000_000)
    sums={e:[F(0),F(0),F(0),0] for e in target}
    smallest=999
    for U,A,kind,R in jobs:
        if not target.intersection(U):continue
        d=len(U)
        H=A.T@A
        g=gap_lemma(A,R)
        assert g>=1
        smallest=min(smallest,g)
        col=int(np.diag(H).min())
        k=(K,kind,key(H,d,kind),R.tobytes() if kind=='adjacent' else b'')
        if k not in cache:
            nlist={'adjacent':[(1,)*6],'extra':[(1,1,1,1,2)]}.get(kind,comps(6,d))
            v=[F(0)]*d
            t=a=F(0)
            count=0
            for n in nlist:
                if kind=='adjacent':
                    ks=np.arange(-K,K+1)
                    X=np.stack(np.meshgrid(ks,ks),axis=-1).reshape(-1,2)@R
                    X=np.ascontiguousarray(X[np.all((X!=0)&(abs(X)<=K),axis=1)],dtype=np.int64)
                    w=np.ones(len(X),np.int64)
                    net=X**2
                else:X,w,net=grid(K,n,d)
                ix=np.repeat(np.arange(len(n)),n)
                G=np.ascontiguousarray(H[np.ix_(ix,ix)],dtype=np.int64)
                out=np.empty(len(w))
                fn(G,X,w,len(w),out)
                count+=len(w)
                den=math.prod(math.factorial(m) for m in n)
                if net.ndim==1:z=[float(np.sum(out*net))/den]*d
                else:z=np.sum(out[:,None]*net,axis=0)/den
                for j in range(d):v[j]+=F.from_float(float(z[j]))
                tail,major=bounds(K,n,d,kind)
                t+=tail
                a+=major
            cache[k]=v,t,a,count
        v,t,a,count=cache[k]
        for j,e in enumerate(U):
            if e not in target:continue
            r=sums[e]
            r[0]+=v[j]
            r[1]+=t*F(46**5,g**4*col)
            r[2]+=a*F(46**5,g**5)*gamma
            r[3]+=count
    assert max(x[-1] for x in sums.values())<9_000_000
    return len(L),smallest,sums

def main():
    E,M,_,L=graph()
    L0=original(E)
    assert np.array_equal(L,L0[~np.any(L0[:,sorted(M)],axis=1)])
    src=read('matching_law')
    cache={}
    rows=[]
    with tempfile.TemporaryDirectory() as tmp:
        fn=compile_dp(tmp)
        for row in sorted(src['orbits'],key=lambda r:not r['joining_edges']):
            m=row['deleted']
            n,g,X=assess(E,L0,row,fn,cache,24)
            ref={e:24 for e in X}
            for K in (32,48):
                need=[e for e,(v,t,a,c) in X.items() if abs(v)<=t+a]
                if not need:break
                _,_,Y=assess(E,L0,row,fn,cache,K,need)
                X.update(Y)
                for e in need:ref[e]=K
            neg=sorted(e for e,(v,t,a,c) in X.items() if v< -t-a)
            uns=sorted(e for e,(v,t,a,c) in X.items() if abs(v)<=t+a)
            def detail(e):
                v,t,a,c=X[e]
                return dict(edge=e,K=ref[e],center=str(v),tail=str(t),rounding=str(a),
                     scaled_center=float(v)*SCALE,scaled_radius=float(t+a)*SCALE)
            if set(m)==M:
                prior=read('regular_signs')['rows']
                assert set(X)=={r['edge'] for r in prior}
                assert max(abs(float(X[r['edge']][0])*SCALE-r['scaled_center']) for r in prior)<1e-32
            critical=min(X,key=lambda e:abs(X[e][0])-X[e][1]-X[e][2])
            pos=[e for e,(v,t,a,c) in X.items() if v>t+a]
            minpos=min(pos,key=lambda e:X[e][0]-X[e][1]-X[e][2])
            margins=[float(abs(X[e][0])-X[e][1]-X[e][2])*SCALE for e in sorted(X)]
            rows.append(dict(deleted=m,orbit_size=row['orbit_size'],octagons=n,
                         number_regular=len(X),minimum_binary_support=g,joining=row['joining_edges'],
                         negative=neg,undecided=uns,max_samples=max(x[-1] for x in X.values()),
                         minimum_positive=detail(minpos),closest_to_zero=detail(critical),
                         special=[detail(e) for e in sorted(set(neg+uns+row['joining_edges']))],
                         edges=sorted(X),scaled_centers=[float(X[e][0])*SCALE for e in sorted(X)],
                         scaled_margins=margins))
            print(m,'joined',row['joining_edges'],'negative',neg,'uncertain',uns,
                  'K',max(ref.values()),'cache',len(cache),flush=True)
    return dict(orbit_representatives=rows,
                matching_count=sum(r['orbit_size'] for r in rows),
                regular_instances=sum(r['orbit_size']*r['number_regular'] for r in rows),
                negative_instances=sum(r['orbit_size']*len(r['negative']) for r in rows),
                undecided_instances=sum(r['orbit_size']*len(r['undecided']) for r in rows),
                disagreements=[r['deleted'] for r in rows if r['joining']!=r['negative']],
                scope='All three-flag matchings, all regular retained targets. Exact rational absolute tails and standard IEEE rounding model. Edge-wise displayed margins omit the sign. Exact closest and exceptional intervals stored per orbit.')
if __name__=='__main__':
    r=main()
    (P/'toe_20261215_all_matching_signs_results.json').write_text(json.dumps(r,indent=2)+'\n')
