"""Independent enumeration of one plaquette and graph connectivity certificates."""
from collections import deque
from itertools import product
from math import cos, isclose, log

def certificate(L):
    verts = tuple(product(range(L), repeat=3))
    def neighbor(v, j, s=1):
        w=list(v); w[j]=(w[j]+s)%L; return tuple(w)
    removed=set()
    for x,y,z in product(range(0,L,2), repeat=3):
        v=(x,y,z)
        square={(v,0),(v,1),(neighbor(v,0),1),(neighbor(v,1),0)}
        assert len(square)==4 and not square & removed
        removed |= square
    seen={verts[0]}
    todo=deque(seen)
    while todo:
        v=todo.popleft()
        for j,s in product(range(3),(-1,1)):
            w=neighbor(v,j,s)
            if ((v if s>0 else w), j) not in removed and w not in seen:
                seen.add(w); todo.append(w)
    assert len(seen)==len(verts)
    return len(removed)//4

if __name__ == "__main__":
    for theta in (.015,.08,.2,.7,1.7,3.14):
        p=((5+4*cos(theta))/9,*(2*((2-2*cos(theta))/9,)))
        probs=[0.,0.,0.]
        for a,b,c,d in product(range(3),repeat=4):
            probs[(a+b-c-d)%3]+=p[a]*p[b]*p[c]*p[d]
        s=(1+2*((1+2*cos(theta))/3)**4)/3
        assert isclose(probs[0],s,abs_tol=1e-14)
        assert isclose(probs[1],(1-s)/2,abs_tol=1e-14)
        assert isclose(probs[2],(1-s)/2,abs_tol=1e-14)
        print(f"theta={theta} local defect probability={1-s:.9g}")
    theta=.2
    s=(1+2*((1+2*cos(theta))/3)**4)/3
    for L in (4,6,8,16,32):
        m=certificate(L)
        assert m==L**3//8
        print(f"L={L}, m={m}, log upper bound on all-flat = {m*log(s):.9f}")
    # Same tangential Singer strides and open normal direction as prior wall.
    # Color squares in each selected normal layer by a disjoint greedy pack.
    done=set()
    starts=[]
    for a in range(40):
        square={(a,0),((a+4)%40,0),(a,1),((a+1)%40,1)}
        if not done & square:
            done |= square
            starts.append(a)
    assert len(starts)>0
    for layers in (4,8,16,32):
        m=len(starts)*len(range(0,layers,2))
        print(f"Singer N=40, depth={layers}, m={m}, log upper bound={m*log(s):.9f}")
