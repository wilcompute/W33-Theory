import json
from lower_checks import Code,E,tri,edges,ek
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
q=Code()
def v(i,j):
 t=(j-i)%15
 if t>7:return -v(j,i)
 return (i+t)//15
best=None
for shift in range(15):
 def cyc(i,j):return v((i+shift)%15,(j+shift)%15)
 X=sorted(e for e in E if cyc(*e));ei={e:i for i,e in enumerate(X)}
 m=len(X);A=[]
 for T in tri:
  F=[ek(a,b) for a,b in edges(list(T)) if ek(a,b) in ei]
  if not F:continue
  assert len(F)==2
  vs=list(set(F[0])&set(F[1]));assert len(vs)==1; center=vs[0]
  row=np.zeros(m+1);k0=0
  for e in F:
   if e[0]==center:row[ei[e]]=1;k0+=1
   else:row[ei[e]]=-1;k0+=len(q.path0[e])-1
  row[-1]=-1
  A.append((row,-k0))
 r=milp(np.r_[np.zeros(m),1],integrality=np.ones(m+1),bounds=Bounds(np.r_[np.ones(m),0],np.r_[[len(q.path0[e])-3 for e in X],30]),
       constraints=LinearConstraint(np.array([a for a,b in A]),-np.inf,np.array([b for a,b in A])))
 P=np.rint(r.x).astype(int).tolist();u=P.pop()
 p=(u,shift,P)
 if best is None or p<best:best=p
 print('shift',shift,'max arc',u)
print('best',best)
