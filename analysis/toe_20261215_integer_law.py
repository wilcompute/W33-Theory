"""All matching orbits. Enclose each finite sum by exact dyadic arithmetic,
then add the exact rational majorant for the infinite tail. No floating-point
value is used to decide a sign or to choose a support.
"""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import ctypes,json,math,subprocess,tempfile
import numpy as np
from toe_20261215_all_matching_signs import original,patterns,key,graph,read,comps,grid,bounds,gap_lemma
P=Path(__file__).parent
K=24
unit=10**18

def build(directory):
    path=Path(directory)/'rigor.so'
    subprocess.run(['g++','-std=c++17','-O3','-fPIC','-shared','-ftrapv',
                    str(P/'toe_20261215_integer_enclosure.cpp'),'-o',str(path)],check=True)
    fn=ctypes.CDLL(str(path)).certify
    arg=np.ctypeslib.ndpointer(dtype=np.int64,flags='C_CONTIGUOUS')
    fn.argtypes=[arg,arg,arg,ctypes.c_int,arg]
    fn.restype=None
    return fn

def exact(job,fn,cache,targets):
    U,A,kind,R=job
    d=len(U)
    H=A.T@A
    g=gap_lemma(A,R)
    assert g>=30
    col=int(np.diag(H).min())
    k=(kind,key(H,d,kind),R.tobytes() if kind=='adjacent' else b'')
    if k not in cache:
        nlist={'adjacent':[(1,)*6],'extra':[(1,1,1,1,2)]}.get(kind,comps(6,d))
        lo=hi=t=F(0)
        for n in nlist:
            if kind=='adjacent':
                ks=np.arange(-K,K+1)
                X=np.stack(np.meshgrid(ks,ks),axis=-1).reshape(-1,2)@R
                X=np.ascontiguousarray(X[np.all((X!=0)&(abs(X)<=K),axis=1)],dtype=np.int64)
                # The sole regular targets are unshared edges on the
                # second (degree-four) star, so all have the same net^2.
                idx=[i for i in range(6) if R[0,i]==0]
                assert all(U.index(e) in idx for e in set(U)&targets)
                assert np.all(X[:,idx]**2==X[:,idx[:1]]**2)
                factor=X[:,idx[0]]**2
            else:
                X,w,net=grid(K,n,d)
                factor=w*net
            ix=np.repeat(np.arange(len(n)),n)
            G=np.ascontiguousarray(H[np.ix_(ix,ix)],dtype=np.int64)
            out=np.empty(2,np.int64)
            fn(G,X,np.ascontiguousarray(factor,dtype=np.int64),len(X),out)
            den=2**64*math.prod(math.factorial(m) for m in n)
            lo+=F(int(out[0]),den)
            hi+=F(int(out[1]),den)
            t+=bounds(K,n,d,kind)[0]
        cache[k]=lo,hi,t
    lo,hi,t=cache[k]
    t*=F(46**5,g**4*col)
    return lo,hi,t

def main(fn):
    E,marks,adj,L=graph()
    L0=original(E)
    cache={};rows=[];hist=Counter();matches=0
    old=read('all_matching_signs')['orbit_representatives']
    prior={tuple(r['deleted']):r for r in old}
    for r in sorted(read('matching_law')['orbits'],key=lambda q:not q['joining_edges']):
        m=r['deleted']
        _,targets,jobs=patterns(E,L0,m)
        charges={e:[F(0),F(0),F(0)] for e in targets}
        for job in jobs:
            values=exact(job,fn,cache,targets)
            for e in set(job[0])&targets:
                for j,v in enumerate(values):charges[e][j]+=v
        low={x for i in m for x in E[i]}
        counts=[sum(i not in m and b in low for i,(a,b) in enumerate(E) if a==v)+
                sum(i not in m and a in low for i,(a,b) in enumerate(E) if b==v) for v in range(80)]
        intervals=[];negative=[];join=[];hard=None
        for e in sorted(targets):
            u,v=E[e]
            a,b=counts[u],counts[v]
            lo,hi,t=charges[e]
            lower=math.floor(unit*(lo-t))
            upper=math.ceil(unit*(hi+t))
            assert lower<=upper and (lower>0 or upper<0)
            if upper<0:negative.append(e)
            if a+b==3:join.append(e)
            hist[a,b,1 if lower>0 else -1]+=r['orbit_size']
            intervals.append([e,lower,upper])
            margin=min(abs(lower),abs(upper))
            if hard is None or margin<hard['margin']:
                hard=dict(edge=e,margin=margin,finite_lower=str(lo),finite_upper=str(hi),tail=str(t))
        assert join==r['joining_edges']
        assert negative==prior[tuple(m)]['negative']
        matches+=r['orbit_size']
        rows.append(dict(deleted=m,orbit_size=r['orbit_size'],negative=negative,
                         closest=hard,intervals=intervals))
        print(m,len(cache),negative,hard['margin'],flush=True)
    assert matches==596160
    assert all((sign<0)==(sorted([a,b])==[1,2]) for a,b,sign in hist)
    neg=sum(n for (a,b,s),n in hist.items() if s<0)
    assert neg==160*2*3*3*3**3==77760
    return dict(cutoff=K,orbits=len(rows),matchings=matches,regular_instances=sum(hist.values()),
                negative=neg,positive=sum(hist.values())-neg,canonical_jobs=len(cache),
                sign_table=[dict(left=a,right=b,sign=s,cases=n) for (a,b,s),n in sorted(hist.items())],
                denominator=unit,encoding='[edge, lower, upper], both integers divided by denominator. Positive common scale removed. Closest margin is also an integer in the same units.',
                results=rows,scope='Exact signed integer interval recurrence and rational tails. Only the sixth-order coefficient in the specified continuum model, three disjoint flags removed, both target endpoints regular.')
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:r=main(build(tmp))
    (P/'toe_20261215_integer_law_results.json').write_text(json.dumps(r,indent=2)+'\n')
