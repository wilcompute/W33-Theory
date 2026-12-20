"""A four-SUM encoded Bell factory from three independently heralded qutrit pairs."""
import numpy as np,json,itertools,math
def run():
    out=[]
    for a,b,c in itertools.product(range(3),repeat=3):
        x=[a,a,b,b,c,c]
        for i,j,k in [(4,1,1),(5,3,1),(0,4,-1),(2,5,-1)]:x[j]=(x[j]+k*x[i])%3
        y=[x[0],x[1],-x[4]%3,x[2],x[3],-x[5]%3]
        assert y==[a,(a+c)%3,(a-c)%3,b,(b+c)%3,(b-c)%3]
        out.append(y)
    assert len(set(map(tuple,out)))==27
    # Ordered two-photon removal amplitudes in distinct share modes.
    def spectrum(words):
        eig=[]
        for i,j in itertools.combinations(range(6),2):
            M=np.zeros((9,81))
            for w in words:
                r=[d for k,d in enumerate(w) if k not in [i,j]]
                M[3*w[i]+w[j],np.dot(r,[27,9,3,1])]+=1
            eig.extend(np.linalg.eigvalsh(M@M.T/len(words)))
        return dict(rank=int(sum(np.array(eig)>1e-8)),purity=float(np.dot(eig,eig)/225))
    raw=spectrum([[a,a,b,b,c,c] for a,b,c in itertools.product(range(3),repeat=3)])
    target=spectrum(out)
    assert (raw['rank'],target['rank'])==(111,135)
    rows=[]
    for a in json.load(open('encoded_route.json'))['rows']:
        if a['passes']:continue
        q=a['source_good'];g=a['pair'];h=a['herald'];f=q/h
        for n in [3,12,24,48]:
            atleast=lambda k:sum(math.comb(n,j)*q**j*(1-q)**(n-j) for j in range(k,n+1))
            def yield_for(k):
                return g**(7-k)*f**k*sum(math.comb(n,j)*h**j*(1-h)**(n-j) for j in range(k,n+1))
            hybrid=0
            for j in range(n+1):
                k=min(j,3) if f>g else 0
                hybrid+=math.comb(n,j)*h**j*(1-h)**(n-j)*g**(7-k)*f**k
            rows.append(dict(hybrid=hybrid,fixed=[yield_for(k) for k in range(4)],C=a['C'],sigma=a['sigma'],ports=n,
                three_pairs=atleast(3)*g**4,one_pair=atleast(1)*g**6,
                per_source_three=q*g**4/3,per_source_one=q*g**6))
    return dict(raw=raw,target=target,rows=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))
