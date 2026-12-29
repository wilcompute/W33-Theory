"""Universal exact determinant records: Schur support, fixed-copy optimum."""
from fractions import Fraction
from math import factorial, comb, prod
from itertools import combinations, permutations, product
import json
import numpy as np

def parts(n,d,cap=None):
    if n==0:
        yield ()
    elif d:
        for k in range(min(n,cap if cap is not None else n),1-1,-1):
            if k>0:
                for a in parts(n-k,d-1,k):
                    yield (k,)+a

def dims(lam,d):
    n=sum(lam)
    hooks=prod(lam[i]-j+sum(x>j for x in lam[i+1:]) for i in range(len(lam)) for j in range(lam[i]))
    f=factorial(n)//hooks
    l=lam+(0,)*(d-len(lam))
    w=prod(Fraction(l[i]-l[j]+j-i,j-i) for i in range(d) for j in range(i+1,d))
    assert w.denominator==1
    return f,int(w)

def success(n,d):
    rows=[(l,*dims(l,d)) for l in parts(n,d)]
    assert sum(f*w for _,f,w in rows)==d**n
    return Fraction(sum(f*w for l,f,w in rows if len(l)==d),d**n)

def rsk_rows(word):
    rows=[]
    for x in word:
        for row in rows:
            j=next((i for i,y in enumerate(row) if y>x),len(row))
            if j==len(row):
                row.append(x);break
            row[j],x=x,row[j]
        else: rows.append([x])
    return len(rows)

def anti_matrix(D,n,S):
    a=np.zeros((D**n,D**n))
    idx=np.arange(D**n)
    letters=np.array(np.unravel_index(idx,(D,)*n))
    for p in permutations(range(len(S))):
        sign=(-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
        out=letters.copy()
        out[list(S)]=letters[[S[j] for j in p]]
        a[np.ravel_multi_index(out,(D,)*n),idx]+=sign/factorial(len(S))
    return a

def main():
    formula=0
    for d in range(2,7):
        for n in range(1,61 if d<=3 else 26):
            p=success(n,d)
            if d==2: assert p==1-Fraction(n+1,2**n);formula+=1
            if d==3: assert p==1-Fraction((n*n+3*n+8)*2**n,8*3**n);formula+=1
    rsk_count=0
    for d,nmax in [(2,10),(3,8),(4,6)]:
        for n in range(1,nmax+1):
            c=sum(rsk_rows(w)==d for w in product(range(d),repeat=n)); rsk_count+=d**n
            assert Fraction(c,d**n)==success(n,d)
    spectra=[]
    for d,n in [(2,2),(2,4),(2,7),(3,3),(3,4),(3,5),(3,6),(4,4)]:
        ps=[anti_matrix(d,n,S) for S in combinations(range(n),d)]
        A=sum(ps); ev,Q=np.linalg.eigh(A)
        good=ev>1e-8
        inv=(Q[:,good]/np.sqrt(ev[good]))@Q[:,good].T
        total=inv@A@inv
        target=Q[:,good]@Q[:,good].T
        assert abs(np.trace(total)-d**n*float(success(n,d)))<1e-7
        assert np.max(abs(total-target))<1e-9
        spectra.append(dict(d=d,n=n,rank=int(good.sum()),min_nonzero=float(min(ev[good])),kraus_residual=float(np.max(abs(total-target))),p=float(success(n,d))))
    # Unknown embedded 3-plane in C^4: physical instrument on n=4,
    # compare full antisym output against wedge of random isometry.
    D,d,n=4,3,4
    subsets=list(combinations(range(n),d)); ps=[anti_matrix(D,n,S) for S in subsets]
    A=sum(ps);ev,Q=np.linalg.eigh(A);good=ev>1e-8
    inv=(Q[:,good]/np.sqrt(ev[good]))@Q[:,good].T
    rng=np.random.default_rng(13139); trials=[]
    for _ in range(12):
        V=np.linalg.qr(rng.normal(size=(D,d))+1j*rng.normal(size=(D,d)))[0]
        P=V@V.conj().T/d
        rho=P
        for j in range(n-1):rho=np.kron(rho,P)
        term=np.kron(np.kron(V[:,0],V[:,1]),V[:,2])
        w=anti_matrix(D,d,tuple(range(d)))@term*np.sqrt(factorial(d))
        assert abs(np.linalg.norm(w)-1)<1e-10
        target=np.outer(w,w.conj());total=0; out_total=np.zeros_like(target)
        for S,proj in zip(subsets,ps):
            K=proj@inv; R=K@rho@K.conj().T
            order=list(S)+[k for k in range(n) if k not in S]
            R=R.reshape((D,)*(2*n)).transpose(order+[n+k for k in order]).reshape(D**d,D,D**d,D)
            out=np.trace(R,axis1=1,axis2=3)
            total+=np.trace(out).real;out_total+=out
        assert abs(total-float(success(n,d)))<1e-10
        res=np.max(abs(out_total-total*target));assert res<1e-10
        trials.append(float(res))
    thresholds={}
    for d in [2,3,4,5]:
        thresholds[str(d)]={}
        for threshold in [Fraction(9,10),Fraction(99,100),Fraction(999,1000)]:
            n=d
            while success(n,d)<threshold:n+=1
            thresholds[str(d)][str(float(threshold))]=[n,float(success(n,d))]
    # Unequal spectral weights: exact Jacobi-Trudi for failed 2-row shapes.
    biased=[]
    for probs in [(Fraction(1,2),Fraction(1,3),Fraction(1,6)),(Fraction(9,10),Fraction(9,100),Fraction(1,100)),(Fraction(4,10),Fraction(3,10),Fraction(3,10))]:
        h=[sum(probs[0]**a*probs[1]**b*probs[2]**(k-a-b) for a in range(k+1) for b in range(k-a+1)) for k in range(42)]
        for n in range(1,41):
            fail=Fraction(0)
            for j in range(n//2+1):
                f=comb(n,j)-(comb(n,j-1) if j else 0)
                schur=h[n-j]*h[j]-(h[n-j+1]*h[j-1] if j else 0)
                fail+=f*schur
            base=1-min(probs)
            assert base**n<=fail<=min(1,(n+3)**3*base**n)
            if n in [10,20,40]: biased.append(dict(p=[float(x) for x in probs],n=n,fail=float(fail),failure_root=float(fail)**(1/n)))
    # n=3 direct versus disjoint independent triples vs collective.
    compare=[dict(n=n,optimal=float(success(n,3)),disjoint=float(1-Fraction(26,27)**(n//3))) for n in [3,6,9,15,22,29,36,60]]
    print(json.dumps(dict(formula_checks=formula,rsk_words=rsk_count,dense_spectra=spectra,embedded_planes=len(trials),embedded_residual=max(trials),thresholds=thresholds,comparison=compare,biased_spectra=biased),indent=2))
if __name__=='__main__':main()
