import sys,json
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root.parent/n) for n in ('record_space_20270101','record_sector_20270101','exchange_hierarchy_20270101','return_gravity_20270101','clock_covariance_20270102')]
import itertools as it
import sympy as s
from collections import defaultdict
def classify(d):
    pairs=list(it.combinations_with_replacement(range(d),2))
    n=len(pairs)
    # coefficients of q^t K(k) q ordered by two field pairs and one momentum pair
    labels=[(i,j,a,b) for i,j in it.combinations_with_replacement(range(n),2) for a,b in pairs]
    eq=defaultdict(lambda:defaultdict(int))
    for col,(i,j,a,b) in enumerate(labels):
        for u,v in {(i,j),(j,i)}:
            x,y=pairs[v]
            for m,l in [(x,y),(y,x)]:
                eq[u,l,tuple(sorted((a,b,m)))][col]+=1
    data=[dict(row) for row in eq.values()]
    def dim(rows):
        from sympy.polys.matrices import DomainMatrix
        A=DomainMatrix({i:r for i,r in enumerate(rows)},(len(rows),len(labels)),s.ZZ)
        return len(labels)-A.rank()
    unrestricted=dim(data)
    # Restrict to signed axis relabelings, leaving time distinguished
    for col,(i,j,a,b) in enumerate(labels):
        if any((pairs[i]+pairs[j]+(a,b)).count(l)%2 for l in range(d)):data.append({col:1})
    idx={q:i for i,q in enumerate(labels)}
    def impose(m):
        for col,(i,j,a,b) in enumerate(labels):
            f=lambda x,y:tuple(sorted((m[x],m[y])))
            l=tuple(sorted([pairs.index(f(*pairs[v])) for v in [i,j]]))+f(a,b)
            if col!=idx[l]:data.append({col:1,idx[l]:-1})
    for i in range(1,d-1):
        m=list(range(d));m[i],m[i+1]=m[i+1],m[i]
        impose(m)
    spatial=dim(data)
    m=list(range(d));m[0],m[1]=1,0
    impose(m)
    isotropic=dim(data)
    out=[len(labels),unrestricted,spatial,isotropic]
    print(d,out,flush=True)
    return out
def symbolism():
    E=s.eye(4)
    pairs=list(it.combinations_with_replacement(range(4),2))
    T=[E[:,i]*E[:,j].T+(E[:,j]*E[:,i].T if i!=j else s.zeros(4)) for i,j in pairs]
    eps={(i,j,k,l):s.LeviCivita(i,j,k,l) for i,j,k,l in it.product(range(4),repeat=4)}
    def symbol(q,M):
        A=[s.Matrix(4,4,lambda i,j:sum(eps[i,j,l,k]*q[l] for l in range(4))) for k in range(4)]
        cols=[]
        for t in T:
            Y=sum((M[i,j]*A[i]*t*A[j].T for i,j in it.product(range(4),repeat=2) if M[i,j]),s.zeros(4))
            cols.append(s.Matrix([Y[i,j]*(1 if i==j else 2) for i,j in pairs]))
        return s.Matrix.hstack(*cols)
    Q=[E[:,i] for i in range(4)]
    C=s.Matrix.hstack(*[s.Matrix.vstack(*[symbol(q,M).reshape(100,1) for q in Q]) for M in T])
    assert C.rank()==10
    out=[]
    for M in [s.diag(-1,1,1,1),E]:
        row=[]
        for q in [s.Matrix([2,1,0,0]),s.Matrix([1,1,0,0]),s.Matrix([3,1,2,2]),s.Matrix([0,1,1,0])]:
            K=symbol(q,M)
            G=s.Matrix(10,4,lambda a,j:q[pairs[a][0]]*int(j==pairs[a][1])+q[pairs[a][1]]*int(j==pairs[a][0]))
            assert G.rank()==4 and K*G==s.zeros(10,4)
            row.append(10-K.rank()-4)
        out.append(row)
    assert out==[[0,2,2,0],[0,0,0,0]]
    return out
if __name__=='__main__':
    out={i:classify(i) for i in (3,4)}
    assert out=={3:[126,1,1,1],4:[550,10,2,1]}
    out['physical']=symbolism()
    (root/'ward.json').write_text(json.dumps(out,indent=1)+'\n')
