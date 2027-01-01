from pathlib import Path
import json,itertools as it
import sympy as s
p=Path(__file__).resolve().parent
J=[s.Matrix(y)/2 for y in json.loads((p.parent/'clock_alternatives_20270101/exact.json').read_text())[0]['twice_lorentz']]
I=s.eye(6)
def link(i,j):
    B=(I-J[j]*J[i])/2
    A=B.T*B
    assert A.eigenvals()=={s.S.One:2,s.Rational(1,16):4}
    U=B*(4*I-3*(16*A-I)/15)
    assert U.T*U==I and U*J[i]==J[j]*U
    return U
T={(i,j):link(i,j) for i,j in it.permutations(range(5),2)}
def loop(seq):
    L=I
    for i,j in zip(seq,seq[1:]):L=T[i,j]*L
    return L
cycles=[]
for n in (3,4,5):
    for seq in it.permutations(range(1,5),n-1):
        a=loop([0,*seq,0])
        assert a.trace()=={3:-2,4:0,5:2}[n] and a**(n-1)==I
    cycles.append(str(a.charpoly().as_expr().factor()))
H=s.Matrix.vstack(*[s.Matrix.hstack(*[T.get((i,j),s.zeros(6)) for i in range(5)])for j in range(5)])
print(H.charpoly().as_expr().factor())

G=[loop([0,i,j,0]) for i,j in it.combinations(range(1,5),2)]
def size(G):
    seen={tuple(I)}
    todo=[I]
    while todo and len(seen)<500:
        a=todo.pop()
        for b in G:
            v=b*a
            if tuple(v) not in seen:todo.append(v);seen.add(tuple(v))
    return len(seen)

assert size(G)==24
assert H.rank()==20 and H*(H-2*s.eye(30))*(H+3*s.eye(30))==s.zeros(30)
# Alternative: insist on a directed normal and shortest arc on the unit sphere.
W=s.eye(5)-s.ones(5)/5
N=[W[:,i] for i in range(5)]
def shortest(i,j):
    a,b=N[i],N[j]
    A=(b*a.T-a*b.T)*s.Rational(5,4)
    return s.eye(5)+A+s.Rational(4,3)*A*A
def tri(j,k):return shortest(k,0)*shortest(j,k)*shortest(0,j)
a,b=tri(1,2),tri(1,3)
co=(a.trace()-3)/2
assert co not in [0,1,-1,s.Rational(1,2),-s.Rational(1,2)] and a*b!=b*a
# Lift of the polar rule
for i,j in it.permutations(range(5),2):
    R=s.eye(5)-s.Rational(5,2)*N[i]*N[i].T
    P=s.eye(5);P.row_swap(i,j)
    L=P*R
    assert L*N[i]==-N[j] and s.trace(L)==s.Rational(7,2)
print(cycles,co,size(G))
(p/'loop.json').write_text(json.dumps(dict(cycles=cycles,group=size(G),directed_cos=str(co)),indent=1)+'\n')
