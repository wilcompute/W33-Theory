"""Integer certificates for the extremal clock and minimal pin sets."""
from itertools import combinations
from math import comb,factorial
from pathlib import Path
import json
import sympy as s

def clock(N):
    # Unsymmetrized Jacobi recurrence in the binomial basis.
    levels=[N-2*j for j in range(N+1)]
    mass=[comb(N,j) for j in range(N+1)]
    powers=[(-1)**j*v for j,v in enumerate(mass)]
    for k in range(N):
        assert sum(powers)==0
        powers=[a*b for a,b in zip(powers,levels)]
    assert sum(powers)==2**N*factorial(N)
    prev=[0]*(N+1)
    curr=[1]*(N+1)
    for k in range(N+1):
        assert sum(m*v*v for m,v in zip(mass,curr))==2**N*comb(N,k)
        if k==N:break
        nums=[x*v-(N-k+1)*u for x,v,u in zip(levels,curr,prev)]
        assert all(v%(k+1)==0 for v in nums)
        prev,curr=curr,[v//(k+1) for v in nums]
    assert curr==[(-1)**j for j in range(N+1)]
    return [N,2*N,2**N,comb(N,N//2)]

def pins():
    E=list(combinations(range(4),2))*2
    B=s.Matrix([[int(i==a)-int(i==b) for a,b in E] for i in range(4)])
    R=8*s.eye(12)-B.T*B
    assert R*R==8*R
    success=[]
    for T in combinations(range(12),3):
        J=[i for i in range(12) if i not in T]
        G=R.extract(J,J)
        det=G.det(method='domain-ge')
        assert det*128==8**9*B[:3,list(T)].det()**2
        if det:
            assert all(t>0 for t in G.applyfunc(lambda x:int(x!=0))**8)
            success.append(T)
    assert len(success)==128
    return success

if __name__=='__main__':
    report=dict(clock_columns=['distance','bandwidth','mass_denominator','peak_numerator'],
                clocks=[clock(n) for n in list(range(1,65))+[81,128,256,601]],
                omitted_triples=pins())
    print(len(report['clocks']),len(report['omitted_triples']))
    Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
