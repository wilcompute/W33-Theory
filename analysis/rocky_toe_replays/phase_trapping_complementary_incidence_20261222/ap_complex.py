import itertools
import sympy as s
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
E=list(itertools.combinations(range(7),2))
T=[tuple(sorted(((m-d)%7,m,(m+d)%7))) for m in range(7) for d in range(1,4)]
assert len(set(T))==21
B=s.zeros(21,21)
for j,(a,b,c) in enumerate(T):
 for e,w in [((a,b),1),((b,c),1),((a,c),-1)]: B[E.index(e),j]=w
A=B.applyfunc(abs)
print('unsigned det',A.det(),'snf',list(smith_normal_form(A,domain=ZZ).diagonal()),'gram charpoly',s.factor((A*A.T).charpoly().as_expr()))
C=B[[i for i,(a,b) in enumerate(E) if a!=0],:]
print('oriented cycle image',C.rank(),'snf',list(smith_normal_form(C,domain=ZZ).diagonal()))
print('oriented gram charpoly',s.factor((B*B.T).charpoly().as_expr()))
rels=[]
for t in T:
 a,b,c=t
 rels.append([((a,b),1),((b,c),1),((a,c),-1)])
rels=[[z for z in r if 0 not in z[0]] for r in rels]
killed=set()
while True:
 singles={r[0][0] for r in rels if len(r)==1}
 if not singles-killed: break
 killed|=singles
 rels=[[z for z in r if z[0] not in killed] for r in rels]
print('pi1 generators killed by singleton relations',len(killed),'residual',rels)
assert A.det() == 576
assert [abs(x) for x in smith_normal_form(A,domain=ZZ).diagonal()]==[1]*15+[2]*5+[18]
assert list(smith_normal_form(C,domain=ZZ).diagonal())==[1]*15
assert len(killed)==15 and all(not r for r in rels)
x=s.Symbol("lambda")
assert s.expand((A*A.T).charpoly(x).as_expr()-(x-9)*(x-3)**2*(x-2)**6*(x*x-6*x+2)**6)==0
assert s.expand((B*B.T).charpoly(x).as_expr()-x**6*(x-7)**2*(x-1)*(x*x-8*x+14)**6)==0
