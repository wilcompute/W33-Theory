"""Compare the configuration basis with squared minors, including seed cycles."""
from collections import Counter
from itertools import combinations
import numpy as np
from parent import legal,model,low

def acyclic(x,fixed):
    for v in range(fixed):
        seen=set()
        while v<fixed and x[v]!=v:
            if v in seen:
                return False
            seen.add(v)
            v=x[v]
    return True

def check(fixed,n,E,tree):
    marked=[e for e in E if e not in tree]
    def key(s):
        rows=[]
        deg=[]
        for v,u in enumerate(s):
            if v==u:
                rows.append(v)
            else:
                e=tuple(sorted((v,u)))
                rows.append(n+E.index(e))
                if v>u and e in marked:
                    deg.append(e)
        ix=np.argsort(rows)
        sign=(-1)**(sum(ix[i]>ix[j] for i,j in combinations(range(n),2))+sum(v>u for v,u in enumerate(s)))
        return (tuple(sorted(rows)),tuple(sorted(deg))),int(sign)
    groups=Counter()
    good=[]
    x=legal(n,E)
    for s in x:
        k,sign=key(s)
        groups[k]+=sign
        if acyclic(s,fixed):
            good.append(k)
    assert len(good)==len(set(good))
    assert {k for k,v in groups.items() if v}==set(good)
    assert all(abs(groups[k])==1 for k in good)
    errors=[]
    rng=np.random.default_rng(49)
    for _ in range(5):
        z={e:np.exp(2j*np.pi*rng.integers(3)/3) for e in marked}
        B=np.vstack([np.eye(n),np.zeros((len(E),n))]).astype(complex)
        for i,e in enumerate(E,n):
            B[i,e[0]]=1
            B[i,e[1]]=-z.get(e,1)
        minors=Counter()
        for (rows,deg),sign in groups.items():
            minors[rows]+=sign*np.prod([z[e] for e in deg])
        value=sum(abs(v)**2 for v in minors.values())
        errors.append(float(abs(value/np.linalg.det(B.conj().T@B)-1)))
    assert max(errors)<1e-10
    return [len(x),len(good),max(errors)]

def test():
    E=list(combinations(range(5),2))
    tree={(0,i) for i in range(1,5)}
    a=check(0,5,E,tree)
    b=check(3,5,E,tree|{(1,2)})
    assert a[0]==a[1] and b[1]<b[0]
    S,H,_=model(5,E,dict.fromkeys(E,1.))
    ok=[i for i,s in enumerate(S) if acyclic(s,3)]
    H=H[ok][:,ok]
    from scipy.sparse import diags
    H=H-diags(H@np.ones(len(ok)))
    return dict(tree=a,fixed=b,fixed_gap=float(low(H)[1]))
if __name__=='__main__':
    print(test())
