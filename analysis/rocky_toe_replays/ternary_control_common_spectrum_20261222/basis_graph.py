import numpy as np,itertools,json,sympy as sp
from collections import Counter
S=[set(I) for I in itertools.combinations(range(7),4) if not {0,1,2}<=set(I) and not {3,4,5}<=set(I)]
assert len(S)==27
T=[0 if 6 not in I else (1 if len(I&{0,1,2})==2 else 2) for I in S]
A=np.array([[int(len(a&b)==3) for b in S] for a in S],dtype=int)
B=A@A;summary={}
for i in range(27):
 for j in range(i+1,27):
  k=(int(A[i,j]),int(B[i,j]));summary[k]=summary.get(k,0)+1
ev=np.linalg.eigvalsh(A)
def census(ev):
 out=[]
 for x in ev:
  if out and abs(x-out[-1][0])<1e-8:out[-1][1]+=1
  else:out.append([float(x),1])
 return out
Q=[[int(A[next(i for i in range(27)if T[i]==a),np.array(T)==b].sum()) for b in range(3)] for a in range(3)]
assert all([int(A[i,np.array(T)==b].sum()) for b in range(3)]==Q[T[i]] for i in range(27))
x=sp.Symbol("lambda");poly=sp.factor(sp.Matrix(A.tolist()).charpoly(x).as_expr());assert sp.expand(poly-x**9*(x+3)**8*(x*x-3*x-6)**4*(x*x-12*x+24))==0
print(json.dumps(dict(characteristic_polynomial=str(poly),degrees=dict(Counter(map(int,A.sum(0)))),pair_census={str(k):v for k,v in summary.items()},spectrum=census(ev),equitable_type_quotient=Q),indent=2))
