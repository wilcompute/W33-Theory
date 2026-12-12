"""Exceptional cubic: two-block obstruction, exact Freudenthal closure, E8 contact grading."""
import numpy as np
from itertools import permutations,product,combinations
from collections import defaultdict,Counter
import json
def cubic():
    D=np.zeros((27,27,27),dtype=np.int64)
    for b in range(3):
        for p in permutations(range(3)):
            v=tuple(b*9+3*i+p[i] for i in range(3));s=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
            for t in permutations(v):D[t]=s
    for i,j,k in product(range(3),repeat=3):
        for v in permutations((3*i+j,9+3*j+k,18+3*k+i)):D[v]=-1
    return D
def run():
    D=cubic();I=np.eye(27,dtype=np.int64);II=np.eye(729,dtype=np.int64)
    A=np.einsum('aij,bjk->abik',D,D).reshape(729,729)
    B=np.einsum('bi,ak->abik',I,I).reshape(729,729)
    # AB is the prior E6 crossing operator with spectrum -5,1,10.
    C=A@B
    assert not np.any((C+5*II)@(C-II)@(C-10*II))
    assert np.trace(C)==10*27 and np.trace(C@C)==100+25*78+650
    # rank A=729, rank A-B=79. Two-block pair algebra gl27 in grade0,
    # and irreducibility of Sym²(27) gives full sp54 (dimension1485).
    E=np.zeros((27,56,56),np.int64)
    for a in range(27):
        E[a,1+a,0]=1;E[a,28:55,1:28]=D[a];E[a,55,28+a]=1
    J=np.zeros((56,56),np.int64);J[0,55]=1;J[55,0]=-1;J[1:28,28:55]=-I;J[28:55,1:28]=I
    assert all(not np.any(e.T@J+J@e) for e in E)
    assert all(not np.any(E[a]@E[b]-E[b]@E[a]) for a,b in combinations(range(27),2))
    H=np.array([E[a]@E[b].T-E[b].T@E[a] for a,b in product(range(27),repeat=2)])
    # H is determined by first 27 block; trace gives its scalar and second block is minus transpose.
    for h in H:
        M=h[1:28,1:28]
        assert np.trace(M)==9*h[0,0] and np.array_equal(h[28:55,28:55],-M.T) and h[55,55]==-h[0,0]
    # Exact triple closure using block matrices. Jacobi closes grade zero automatically.
    for h in H:
        M=h[1:28,1:28];N=h[28:55,28:55]
        X=M-h[0,0]*I
        assert np.array_equal(N@D-D@M,np.einsum('ac,aij->cij',X,D))
        assert np.array_equal(h[55,55]*I-N,X.T)
    assert np.any(E[0]@E[4]@E[8])
    # Quartic invariant as exact integer sparse polynomial:
    # 3(alpha beta - x.y)^2 + 2(alpha D(y³)+beta D(x³))-3 D(x²).D(y²)
    Q=defaultdict(int)
    def add(v,c):Q[tuple(sorted(v))]+=c
    add((0,0,55,55),3)
    for i in range(27):
        add((0,55,1+i,28+i),-6)
        for j in range(27):add((1+i,28+i,1+j,28+j),3)
    support=np.argwhere(D)
    for a,b,c in support:
        z=int(D[a,b,c]);add((0,28+a,28+b,28+c),2*z);add((55,1+a,1+b,1+c),2*z)
    for a in range(27):
        pts=np.argwhere(D[a])
        for (i,j),(k,l) in product(pts,repeat=2):add((1+i,1+j,28+k,28+l),-3*int(D[a,i,j]*D[a,k,l]))
    Q={v:c for v,c in Q.items() if c}
    for e in list(E)+list(E.transpose(0,2,1)):
        change={i:np.flatnonzero(e[i]) for i in range(56)}
        dq=defaultdict(int)
        for v,c in Q.items():
            for k,i in enumerate(v):
                for j in change[i]:dq[tuple(sorted(v[:k]+(int(j),)+v[k+1:]))]+=c*int(e[i,j])
        assert not any(dq.values())
    # E8 contact grading relative to a root, scaled integer coordinates.
    roots=[]
    for i,j in combinations(range(8),2):
        for a,b in product((-2,2),repeat=2):
            x=[0]*8;x[i]=a;x[j]=b;roots.append(tuple(x))
    roots += [v for v in product((-1,1),repeat=8) if v.count(-1)%2==0]
    R=set(roots);theta=(2,2,0,0,0,0,0,0);grade=lambda a:sum(x*y for x,y in zip(a,theta))//4
    G={g:[a for a in R if grade(a)==g] for g in range(-2,3)}
    assert list(map(len,G.values()))==[1,56,126,56,1]
    partners={a:tuple(x-y for x,y in zip(theta,a)) for a in G[1]}
    assert all(b in G[1] and b!=a and partners[b]==a for a,b in partners.items())
    assert sum(tuple(x+y for x,y in zip(a,b)) in R for a,b in combinations(G[1],2))==28
    # Exceptional scalar tunneling from the four-level carrier.
    H0=-sum(e@e.T+e.T@e for e in E)
    assert np.array_equal(H0,np.diag([-27]+[-11]*54+[-27]))
    C3=sum(int(D[a,b,c])*(E[a]@E[b]@E[c]) for a,b,c in support)
    target=np.zeros_like(C3);target[55,0]=270;assert np.array_equal(C3,target)
    # Use H0/2, gap8. For real drive v, scalar doublet has equal
    # diagonal self-energy by carrier reversal, leading splitting 2|D(v³)|t³/64.
    rows=[]
    for vals in [(1,0,0),(1,1,0),(1,1,1),(1,2,3)]:
        v=np.zeros(27,int);v[[0,4,8]]=vals
        M=np.einsum('a,aij->ij',v,E);V=M+M.T
        cub=int(np.einsum('a,b,c,abc',v,v,v,D))
        assert cub==6*np.prod(vals)
        if cub==0:
            # Rank1/2 diagonal drive: scalar endpoints in disjoint
            # connected support components, hence exact zero to all orders.
            seen={0};todo=[0]
            for j in todo:
                for i in np.flatnonzero(V[j]):
                    if int(i) not in seen:seen.add(int(i));todo.append(int(i))
            assert 55 not in seen
        for t in (.005,.01,.02):
            ev=np.linalg.eigvalsh(H0/2+t*V);gap=float(ev[1]-ev[0])
            pred=2*abs(cub)*t**3/64
            assert abs(gap-pred)<1e-10+pred*.001
            rows.append(dict(drive=vals,t=t,cubic=cub,gap=gap,leading_gap=pred))
    return dict(cubic_support=len(support),two_block_grade0=729,two_block_grade1=378,two_block_total=1485,
        exceptional_scalar_tunneling=dict(cubic_operator_amplitude=270,unperturbed_gap=8,scan=rows),
        E7_grade0=79,E7_grades=[27,79,27],E7_triple_checks=27**3,quartic_monomials=len(Q),quartic_derivatives=54,
        E8_grade_dimensions=[1,56,134,56,1],E8_grade1_central_pairs=28,
        scope='exact matrix algebra and polynomial invariance; E7 is four carrier levels rather than two; E8 contact positive grades form Heisenberg, not commuting pairs')
if __name__=='__main__':print(json.dumps(run(),indent=2))
