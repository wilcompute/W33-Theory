"""Rational leading-order checks for a massive spin-2 matching comparator."""
from fractions import Fraction as F

def inner(x,y):
    return -x[0]*y[0]+sum(a*b for a,b in zip(x[1:],y[1:]))
def stress(p,q):
    metric=[-1,1,1,1]
    return [[p[i]*q[j]+q[i]*p[j]-(i==j)*metric[i]*inner(p,q)
             for j in range(4)] for i in range(4)]
def exchange(m1,m2):
    s=[-1,1,1,1]
    tr=lambda m:sum(s[i]*m[i][i] for i in range(4))
    return sum(s[i]*s[j]*m1[i][j]*m2[i][j] for i in range(4) for j in range(4))-F(1,3)*tr(m1)*tr(m2)
def neg(p):return tuple(-x for x in p)
def verify(mom, row):
    assert all(inner(p,p)==0 for p in mom)
    assert all(sum(v)==0 for v in zip(*mom))
    L,R=stress(mom[0],mom[2]),stress(mom[1],mom[3])
    assert 2*exchange(L,R)==row[1]-F(1,3)*row[0]
    # Insertion differentiates the Fierz-Pauli mass matrix: I - trace projector (unnormalized).
    inv=lambda a:[[a[i][j]-F(1,3)*(i==j)*(-1 if i==0 else 1)*
                   sum((-1 if k==0 else 1)*a[k][k] for k in range(4)) for j in range(4)] for i in range(4)]
    il,ir=inv(L),inv(R)
    sg=[-1,1,1,1]
    insert=sum(sg[i]*sg[j]*il[i][j]*ir[i][j] for i in range(4) for j in range(4))
    insert-=sum(sg[i]*il[i][i] for i in range(4))*sum(sg[i]*ir[i][i] for i in range(4))
    assert insert==exchange(L,R)
    return 2*insert

elastic=[]
for c,d,row in [(F(3,5),F(4,5),(F(32,25),F(656,25))),(0,1,(8,20))]:
    elastic.append(verify([(1,0,0,1),(1,0,0,-1),(-1,-d,0,-c),(-1,d,0,c)],row))
inelastic=[]
for p,q,row in [((4,0,4,0),(5,-3,-4,0),(3456,5184)),((5,-3,-4,0),(4,0,4,0),(4320,9072))]:
    inelastic.append(verify([(6,0,0,6),(6,0,0,-6),(-3,-3,0,0),neg(p),neg(q)],row))
assert elastic[0]/elastic[1]==F(484,325)
assert inelastic[0]/inelastic[1]==F(28,53)
print('Elastic / κ^4 b:',*elastic,'ratio:',elastic[0]/elastic[1])
print('Inelastic / κ^4 b1:',*inelastic,'ratio:',inelastic[0]/inelastic[1])
