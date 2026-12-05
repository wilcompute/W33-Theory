"""Exact one-round paired-only terminal syndrome control through weight three."""
from joint_noisy_checks import add, packed, css, quotient, csaszar, square
from itertools import product, combinations

def paired_terminal(faces):
    V,F=css(faces); n=len(V[0]); C,D=quotient(V,n),quotient(F,n)
    G=[]
    for i in range(n):
        G.append([(packed([r[i]*z%3 for r in V]+[r[i]*x%3 for r in F]),
                   C[i] if x==1 else C[i][::-1], D[i] if z==1 else D[i][::-1], (i,x,z))
                  for x,z in product((1,2),repeat=2)])
    bins={}
    for w in range(4):
        for group in combinations(G,w):
            for parts in product(*group):
                S=A=B=(0,0)
                for s,a,b,_ in parts:
                    S,A,B=add(S,s),add(A,a),add(B,b)
                p=tuple(i for _,_,_,i in parts)
                old=bins.setdefault(S,((A,B),p))
                if old[0]!=(A,B):
                    return w,old[1],p
    return None

if __name__=='__main__':
    c,s=paired_terminal(csaszar()),paired_terminal(square())
    assert c==(3,((0,1,1),(1,1,2),(6,1,1)),((0,1,2),(1,1,1),(6,1,2)))
    assert s is None
    print('Csaszar paired weight-three witness:',c)
    print('Square paired data patterns of weight at most three: no conflicting cosets')
