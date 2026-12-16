"""Sign enclosures for all 139 edges whose two endpoints retain degree four.
The gap lemma uses only binary supports and integral zero relations.
The independent C++ recurrence uses 6x6 Gram matrices instead of row lists.
"""
from pathlib import Path
import ctypes, subprocess, tempfile, json, math
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
from toe_20261215_certified_continuum_tail import (C,Z,convcoef,adjacent_tail,single_tail,
        comps,census,graph,SCALE)
from toe_20261215_sixth_continuum import harmonic
P=Path(__file__).parent
def compile_dp(tmp):
    file=Path(tmp)/'gram.so'
    subprocess.run(['g++','-std=c++17','-O3','-fPIC','-shared','-ffp-contract=off',
                    str(P/'toe_20261215_sixth_gram.cpp'),'-o',str(file)],check=True)
    lib=ctypes.CDLL(str(file))
    fn=lib.eval6
    fn.restype=None
    fn.argtypes=[np.ctypeslib.ndpointer(dtype=np.int64,flags='C_CONTIGUOUS')]*3+[
        ctypes.c_int,np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')]
    return fn

@lru_cache(None)
def grid(K,n,d):
    X,Z0=harmonic(K,n,d)
    assert (X[:,0]!=0).all()
    # Global sign symmetry and equal-link permutations preserve the value.
    # For the first block, use the sign of the *net* instead, so it
    # stays invariant under permutations of its individual frequencies.
    ok=Z0[:,0]>0
    i=0
    for m in n:
        if m>1:ok &= np.all(np.diff(X[:,i:i+m],axis=1)>=0,axis=1)
        i+=m
    X=np.ascontiguousarray(X[ok],dtype=np.int64)
    w=np.full(len(X),2,np.int64)
    i=0
    for m in n:
        if m==2:w*=np.where(X[:,i]==X[:,i+1],1,2)
        if m==3:
            a,b,c=X[:,i:i+3].T
            w*=np.where(a==c,1,np.where((a==b)|(b==c),3,6))
        assert m<=3
        i+=m
    assert int(w.sum())==len(ok)
    return X,w,Z0[ok,0]**2

@lru_cache(None)
def bounds(K,n,d,kind):
    if kind=='adjacent':
        b=adjacent_tail(K)
        a=2*(Z*F(12,5)+F(8,3)**2)
    else:
        b=single_tail(n,d,K)
        a=math.prod(convcoef(m) for m in n[:d])*2*(1+F(1,2*d-3))
        if len(n)>d:a*=Z**(n[d]-1)
    factor=F(C,46**5*math.prod(math.factorial(m) for m in n))
    return factor*4*b/K**2,factor*a

@lru_cache(None)
def bits(n):
    return (np.arange(1,1<<n)[:,None]>>np.arange(n))&1

def gap_lemma(A,relations):
    # Columns at most six. Reduce the integer coefficient vector mod 2.
    # Every zero parity shift is generated mod 2 by the supplied integral
    # kernel relations. Subtract those relations and divide by 2, or a
    # nonzero binary support gives a lower bound on the squared norm.
    assert not np.any(A@relations.T)
    B=bits(A.shape[1])
    T=(B@A.T)%2
    weights=T.sum(1)
    assert set(map(tuple,B[weights==0]))==set(map(tuple,bits(len(relations))@relations%2))
    assert len(set(map(tuple,B[weights==0])))==2**len(relations)-1
    return int(weights[weights>0].min())

def compute(K,fn):
    assert 4<=K<=24
    E,marks,adj,L=graph()
    cuts,checked=census(E,marks,adj)
    target={j for j,(a,b) in enumerate(E) if j not in marks and len(adj[a])==len(adj[b])==4}
    assert len(target)==139
    low=[i for i,z in enumerate(adj) if len(z)==3]
    anc=[[] for _ in E]
    count=[0]*160
    total=0
    gapmin=1000
    gaps={}
    def add(S,A,n,d,kind,relations,grid_data=None):
        nonlocal total,gapmin
        if relations is not None:
            g=gap_lemma(A,relations)
            assert g>=46
            gapmin=min(gapmin,g)
            gaps[tuple(S)]=g
        g=gaps[tuple(S)]
        pos=np.repeat(np.arange(len(n)),n)
        G=np.ascontiguousarray((A.T@A)[np.ix_(pos,pos)],dtype=np.int64)
        if grid_data is None:X,w,net=grid(K,n,d)
        else:X,w,net=grid_data
        out=np.empty(len(w))
        fn(G,X,w,len(w),out)
        total+=len(w)
        t,a=bounds(K,n,d,kind)
        col=int(np.diag(A.T@A).min())
        t*=F(46**5,g**4*col)
        a*=F(46**5,g**5)
        den=math.prod(math.factorial(m) for m in n)
        if net.ndim==1:v=np.repeat(float(np.sum(out*net))/den,d)
        else:v=np.sum(out[:,None]*net,axis=0)/den
        for j,e in enumerate(S[:d]):
            if e in target:
                anc[e].append((F.from_float(float(v[j])),t,a))
                count[e]+=len(w)
    for V,S in cuts:
        if not target.intersection(S):continue
        d=len(S)
        assert d>=4 and not (d==6 and len(V)==2 and all(i in low for i in V))
        A=L[:,S]*np.array([1 if E[i][0] in V else -1 for i in S])
        R=np.ones((1,d),int)
        for j,n in enumerate(comps(6,d)):
            add(S,A,n,d,'bond',R if j==0 else None)
        if d==4:
            common=np.any(A!=0,axis=1)
            for i in range(len(E)):
                if i in marks or i in S or not np.any(common&(L[:,i]!=0)):continue
                B=np.column_stack([A,L[:,i]])
                add(S+[i],B,(1,1,1,1,2),4,'extra',np.array([[1,1,1,1,0]]))
    for a in low:
        for b,_ in adj[a]:
            S=sorted({i for j in [a,b] for v,i in adj[j]})
            assert len(S)==6
            R=np.array([[int(E[i][0]==v)-int(E[i][1]==v) for i in S] for v in [a,b]])
            ks=np.arange(-K,K+1)
            X=np.stack(np.meshgrid(ks,ks),axis=-1).reshape(-1,2)@R
            X=np.ascontiguousarray(X[np.all((X!=0)&(abs(X)<=K),axis=1)],dtype=np.int64)
            add(S,L[:,S],(1,)*6,6,'adjacent',R,(X,np.ones(len(X),np.int64),X**2))
    # Standard IEEE path majorant. No term contains more than 6 factors
    # and five gaps. 2000 local operations cover the 64-node recurrence.
    # Sum paths bounded by the recorded per-edge row count, even for
    # serial summation. Outer sums here use exact rational numbers.
    assert max(count)<9_000_000
    gamma=F(10_000_000,2**52-10_000_000)
    rows=[]
    for e in sorted(target):
        v,t,a=map(sum,zip(*anc[e]))
        lo=v-t-gamma*a
        hi=v+t+gamma*a
        rows.append(dict(edge=e,patterns=len(anc[e]),samples=count[e],center=str(v),tail=str(t),
                        rounding=str(gamma*a),lower=str(lo),upper=str(hi),
                        scaled_center=float(v)*SCALE,scaled_radius=float(t+gamma*a)*SCALE,
                        sign=1 if lo>0 else -1 if hi<0 else 0))
    return dict(cutoff=K,cut_search_counts=checked,total_reduced_words=total,
                minimum_binary_support=gapmin,max_samples_per_edge=max(count),
                negative=[r['edge'] for r in rows if r['sign']==-1],
                inconclusive=[r['edge'] for r in rows if not r['sign']],rows=rows)

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        fn=compile_dp(tmp)
        test=compute(4,fn)
        old=json.loads((P/'toe_20261215_sixth_continuum_K4_results.json').read_text())
        old={v['edge']:v['sixth'] for v in old['edges']}
        delta=max(abs(r['scaled_center']-old[r['edge']]) for r in test['rows'])
        print('K4 maximum difference',delta,flush=True)
        assert delta<1e-32
        result=compute(24,fn)
    assert result['negative']==[39] and not result['inconclusive']
    result['K4_max_difference']=delta
    result['scope']='All retained degree-four to degree-four links. Same support census and continuum labeled recurrence as edge 39. Exact rational cutoff bounds and IEEE binary64 rounding model. Positive scale omitted from exact intervals.'
    print(result['negative'],result['inconclusive'],result['total_reduced_words'],flush=True)
    (P/'toe_20261215_regular_signs_results.json').write_text(json.dumps(result,indent=2)+'\n')
