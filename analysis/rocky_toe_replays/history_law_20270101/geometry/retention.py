"""Exact branching bound for independently retained binary exchange events."""
import numpy as np,math,json
from fractions import Fraction
from pathlib import Path
rng=np.random.default_rng(20270102)
def catalan(n):return math.comb(2*n,n)//(n+1)
def infinite_probs(p,L):
    # root has two child paths; complete binary tree
    return [Fraction(catalan(l-1))*p**l*(1-p)**(l-2) for l in range(2,L+1)]
def finite_pgf(p,h):
    # distribution branch leaves with at most h levels beneath root child.
    # At last level hidden branch yields no further leaves.
    f=np.array([1-p,p])
    for _ in range(h-1):
        a=(1-p)*np.convolve(f,f);a[1]+=p;f=a
    out=np.convolve(f,f);return out
def tree_checks():
    rows=[]
    for p in (.2,.35,.5,.6,.75,.9):
      for h in (1,2,4,7,10):
        dist=finite_pgf(p,h);assert abs(sum(dist)-1)<1e-9
        m=np.dot(np.arange(len(dist)),dist)
        e=2*p*sum((2*(1-p))**j for j in range(h))
        assert abs(m-e)<1e-9*max(1,e)
        rows.append(dict(p=p,h=h,mean=float(m),analytic_mean=e,prob_ge_8=float(sum(dist[8:])),prob_ge_64=float(sum(dist[64:])),max_support=len(dist)-1))
    exact=[]
    for p in (Fraction(1,5),Fraction(7,20),Fraction(1,2),Fraction(3,5),Fraction(3,4),Fraction(9,10)):
        probs=infinite_probs(p,1000);sm=sum(probs);ext=Fraction(1) if p>=Fraction(1,2) else (p/(1-p))**2
        assert sm<=ext
        # coefficient recursion verifies the Catalan formula via exact branch PGF
        f=infinite_probs(p,25)
        # single child coeffs C_{l-1} p^l (1-p)^{l-1}
        child=[Fraction(0)]+[catalan(l-1)*p**l*(1-p)**(l-1) for l in range(1,26)]
        assert all(sum(child[k]*child[l-k] for k in range(1,l))==f[l-2] for l in range(2,26))
        exact.append(dict(p=str(p),finite_probability=str(ext),infinite_probability=float(1-ext),partial_probability_le_1000=float(sm),
                          unconditional_mean_if_finite_a_s=(float(2*p/(2*p-1)) if p>Fraction(1,2) else None)))
    return dict(finite_checks=rows,exact_infinite=exact)

def dag_controls():
    # Binary DAG on a "diamond chain": each level has two vertices, all four
    # cross links, so both incoming and outgoing degrees two. In contrast to tree,
    # common successors cause coalescence and drive fewer visible covers.
    rows=[]
    for p in (.2,.35,.5,.6,.75,.9):
      for h in (4,10,40):
        vals=[];upper=[]
        for _ in range(1000):
            retained=rng.random((h,2))<p
            # all earlier levels causal to all later ones; covers from root =
            # retained events in first nonempty observed level.
            a=retained.sum(1);i=np.flatnonzero(a);L=int(a[i[0]]) if len(i) else 0
            vals.append(L)
            # explicit ideal-tree generation for matching depth, avoid enormous
            # p<1/2 trees by capped exploration for h=40; h≤10 exact.
            if h<=10:
                live=2;leaf=0
                for _j in range(h):
                    stop=rng.binomial(live,p);leaf+=stop;live=2*(live-stop)
                upper.append(leaf)
        mean=float(np.mean(vals))
        expected=(2*p/(1-(1-p)**2))*(1-((1-p)**2)**h)
        assert abs(mean-expected)<.08
        rows.append(dict(p=p,h=h,mean_dag=mean,exact_mean=expected,max_dag=max(vals),mean_binary_tree=float(np.mean(upper)) if upper else None))
    return rows

if __name__=='__main__':
    out=dict(tree=tree_checks(),dag=dag_controls())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',len(out['tree']['finite_checks']),len(out['dag']))
