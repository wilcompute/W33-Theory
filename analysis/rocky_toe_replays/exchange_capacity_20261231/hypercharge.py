"""Add one delocalized compensating charge. Exact Gram ranks of the enlarged code."""
from singlet import run,json
import sympy as s
def test():
    J=s.ones(6);I=s.eye(6)
    mats=[J,I.copy(),I.copy(),I.copy()]
    for (i,j),row in run()['pairs_numerators_over_144']:
        c,w,b=[s.Rational(z,144) for z in row]
        for M,v in zip(mats[1:],[(3*c-1)/8,(2*w-1)/3,(6*b-3*c-2*w+1)/24]):
            M[i,j]=M[j,i]=v
    # Build the one-excitation rail errors on the 64-dimensional auxiliary register.
    vectors=[]
    for k in range(6):
        v=s.zeros(64,4)
        for j in range(6):
            v[1<<j,0]=1
            v[1<<j,1]=1-6*int(j==k)
            if j!=k:v[(1<<j)+(1<<k),2]=1
            else:v[0,3]=1
        vectors.append(v)
    R=s.Matrix.hstack(*vectors)
    G=R.T*R/6
    blocks=[J,6*I-J,(4*I+J)/6,J/6]
    assert all(G[i::4,j::4]==(blocks[i] if i==j else s.zeros(6)) for i in range(4) for j in range(4))
    rows=[[M.multiply_elementwise(R).rank() for R in blocks] for M in mats]
    n=sum(d*sum(row) for d,row in zip((1,8,3,24),rows))
    assert n==831
    return dict(ranks=rows,syndromes=n)
if __name__=='__main__':print(json.dumps(test(),indent=2))
