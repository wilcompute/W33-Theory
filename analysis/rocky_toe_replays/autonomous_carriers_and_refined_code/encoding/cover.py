from itertools import combinations
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import csr_matrix
E=list(combinations(range(15),2)); ei={e:i for i,e in enumerate(E)}
def v(i,j):
 k=(j-i)%15
 if k>7:return tuple(-a for a in v(j,i))
 return ((k>>1)&1,(k>>2)&1,(i+k)//15)
T=[ijk for ijk in combinations(range(15),3) if
any(sum(z)%3 for z in zip(v(ijk[0],ijk[1]),v(ijk[1],ijk[2]),v(ijk[2],ijk[0])))]
B=[tuple(ei[e] for e in combinations(t,2)) for t in T]
M=csr_matrix((np.ones(len(T)*3),(np.array(B).ravel(),np.repeat(np.arange(len(T)),3))),shape=(105,len(T)))
r=milp(np.zeros(len(T)),integrality=np.ones(len(T)),bounds=Bounds(np.zeros(len(T)),np.ones(len(T))),constraints=LinearConstraint(M,1,1),options={'time_limit':20})
print(r.status)
if r.x is not None:
 z=np.rint(r.x).astype(int);assert (M@z==1).all()
 print([t for i,t in enumerate(T) if z[i]])
