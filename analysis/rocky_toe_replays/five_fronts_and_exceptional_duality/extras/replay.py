from itertools import permutations, product
from math import prod, sqrt, exp

def group(double):
    def canon(p,s):
        return (p,tuple(s[0]*x for x in s) if double else s)
    p0=tuple(range(4))
    s0=(1,)*4
    elements=[canon(p,s) for p in permutations(range(4))
              for s in product((-1,1),repeat=4)
              if (s[0]==1 if double else prod(s)==1)]
    idx={a:i for i,a in enumerate(elements)}
    unit=idx[p0,s0]
    def mul(a,b):
        p,s=a; q,t=b
        return idx[canon(tuple(p[i] for i in q),tuple(t[j]*s[q[j]] for j in range(4)))]
    table=[[mul(a,b) for b in elements] for a in elements]
    inv=[row.index(unit) for row in table]
    return table,inv,unit

def classes(T,I,G):
    todo=set(G); out=[]
    while todo:
        a=min(todo)
        cl={T[T[g][a]][I[g]] for g in G}
        todo.difference_update(cl); out.append(cl)
    return out

def sector_stats(quotient):
    T,I,e=group(quotient); G=range(len(T))
    reps=[min(c) for c in classes(T,I,G)]
    def nsector(n):
        result=0
        for g in reps:
            C=[h for h in G if T[h][g]==T[g][h]]
            a=e
            for _ in range(n): a=T[a][g]
            z=e
            K=[]
            while z not in K:
                K.append(z); z=T[z][a]
            # For a quotient by a central cyclic subgroup, each quotient
            # class is the union of the lifts of that class.
            todo=set(C)
            while todo:
                x=min(todo)
                cl={T[T[h][x]][I[h]] for h in C}
                todo.difference_update(T[y][k] for y in cl for k in K)
                result+=1
        return result
    out={}
    for n in (1,2,3,4,6,12):
        out[n]=nsector(n)-sum(v for k,v in out.items() if n%k==0)
    # All elements satisfy g^12=1; hence no other spin orders occur.
    for g in G:
        a=e
        for _ in range(12): a=T[a][g]
        assert a==e
    assert sum(out.values())==146
    return out

def elasticity():
    A,B=1.75,.8
    R=[tuple(s[j]/sqrt(2) if j not in excluded else 0. for j in range(3))
       for excluded in [(0,),(1,),(2,)] for s in product((-1,1),repeat=3)
       if s[excluded[0]]==1]
    P=[tuple(s if j==k else 0. for j in range(3)) for k in range(3) for s in (-1,1)]
    def val(y): return exp(A*y+(B-A*A)*y*y/2)
    def mean(h):
        h0,h1,h2=h
        def y(n):
            from math import log
            return .5*log(sum(ni*ni*exp(hi) for ni,hi in zip(n,h)))
        return sum(val(y(n))/15 for n in R)+sum(val(y(n))/30 for n in P)
    for t in (.01,.002,.0004):
        h=(t,-t,0.)
        h2=sum(x*x for x in h)
        quad=(mean(h)+mean(tuple(-x for x in h))-2)/(2*h2)
        assert abs(quad-(B+3*A)/60)<2e-6
        print("elastic quadratic coefficient",t,quad)
    transverse=(B+3*A)/(5*(3-A)); longitudinal=(3*B-A)/(5*(3-A))
    assert abs(transverse-.968)<1e-12 and abs(longitudinal-.104)<1e-12
    print("elastic w, transverse², longitudinal²", -A/3,transverse,longitudinal)

if __name__=="__main__":
    print("exact topological spin-order counts G, W(D4):")
    g,d=sector_stats(True),sector_stats(False)
    print(g)
    print(d)
    assert g==d
    elasticity()
