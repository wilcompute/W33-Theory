"""Geometric rotation vs the controlled monomial representation on nonzero twists."""
from collections import Counter
from itertools import product
import json

def mul(f,g):
    p,a=f
    q,b=g
    return tuple(p[i] for i in q),tuple((b[i]+a[q[i]])%3 for i in range(3))

I=(0,1,2)
zero=(0,0,0)
one=(I,zero)

def closure(*gens):
    queue=[one]
    seen=set(queue)
    for a in queue:
        for b in gens:
            c=mul(a,b)
            if c not in seen:
                seen.add(c)
                queue.append(c)
    return seen

def main():
    # Cycle coordinates use the dual action of the Eisenstein matrix [[0,-1],[1,-1]].
    def rotate(t):a,b=t;return ((a+b)%2,a)
    def reflect(t):a,b=t;return (a,(a+b)%2)
    first=(0,1)
    twists=[first,rotate(first),rotate(rotate(first))]
    assert rotate(twists[2])==first and len(set(twists))==3
    X=(tuple(twists.index(rotate(x)) for x in twists),zero)
    R=(tuple(twists.index(reflect(x)) for x in twists),zero)
    # Positive Wilson projector (1+W_x)/2, pulsed for phase 2pi/3.
    D=(I,tuple(1-a for a,b in twists))
    Z=(I,(0,1,2))
    assert D==(I,(1,0,0)) and R==((0,2,1),zero)
    assert mul(Z,X)==mul((I,(1,1,1)),mul(X,Z))
    G=closure(X,R,D)
    assert len(G)==162 and G==closure(X,Z,R,D)
    assert len(closure(X,Z))==27
    assert len(closure(X,D))==81
    assert len(closure(X,R))==6
    # Character of a signed sector on E[2] summed over the three nonidentity translations.
    sectors=[(0,0)]+twists
    K=[sum((-1)**(a*i+b*j) for i,j in twists) for a,b in sectors]
    assert K==[3,-1,-1,-1]
    # Restrict both to a common C3. Maximal intertwiner rank is the common multiplicity.
    ranks=[]
    for phase in range(3):
        flux=Counter((i+phase)%3 for i in D[1])
        ranks.append(sum(min(1,flux[j]) for j in I))
    assert ranks==[2]*3
    print(json.dumps(dict(twists=twists,deck=K,rotation=X,reflection=R,phase=D,
        bare_group=6,controlled=162,heisenberg=27,rotation_intertwiner_max_rank=ranks)))
if __name__=='__main__':main()
