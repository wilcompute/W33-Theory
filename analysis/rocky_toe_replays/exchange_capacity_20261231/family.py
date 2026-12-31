"""One generation in left-handed conventions, SU(N) x SU(2) x U(1)."""
import json,sympy as s
from math import comb

def run():
    n,h=s.symbols('N h',integer=True,positive=True)
    # q=1 and the SU(2)^2 Y equation give L=-N. Yukawa couplings give the singlets.
    charges=[1,-1-h,-1+h,-n,n+h]
    dims=[2*n,n,n,2,1]
    linear=s.factor(sum(d*y for d,y in zip(dims,charges)))
    cubic=s.factor(sum(d*y**3 for d,y in zip(dims,charges)))
    assert s.expand(linear-h+n)==0 and s.expand(cubic-(h-n)**3)==0
    rows=[]
    for N in (3,5,7,9):
        y=[int(s.sympify(v).subs({n:N,h:N})) for v in charges]
        # color center z^a, weak center (-1)^b, hyperphase pi*c/N
        central=[]
        for a in range(N):
            for b in range(2):
                for c in range(2*N):
                    if all((2*a*t+b*N*d+c*q)%(2*N)==0 for t,d,q in
                           zip([1,-1,-1,0,0,0],[1,0,0,1,0,1],y+[N])):
                        central.append((a,b,c))
        assert len(central)==2*N and ((N-1)//2,1,1) in central
        singlets=(comb(2*N,N)//(N+1))**2
        rows.append(dict(N=N,charges=y,kernel=len(central),joint=singlets))
    return dict(linear=str(linear),cubic=str(cubic),rows=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))
