from scipy.sparse.csgraph import shortest_path
import numpy as np
import wilson_wall_reference as w
A=np.zeros((80,80))
for i,(a,b) in enumerate(w.ed):
 if i not in w.vol: A[a,b]=A[b,a]=1
D=shortest_path(A,directed=False,unweighted=True)
assert np.all(np.isfinite(D))
print('inner diameter',np.max(D))
M=24+1.5+1+max(sum(6+np.linalg.norm(w.J[e])/2 for e,(a,b) in enumerate(w.ed) if i in (a,b)) for i in range(80))
print('native max row upper bound',M)
for n in [16,24]:
 U,V,a,_=w.refined_links(L=n)
 ep=2*abs(np.sin(6*a/2));g=np.sqrt(1-5*ep)
 print('L',n,'max angle',a,'epsilon',ep,'gap',g,'mixed gap',g-.002*M)
 for q in w.qs:
  x,ex,_=w.inertia(w.Krefined(U,V,q,1.))
  y,ey,_=w.inertia(w.Krefined(U,V,q,-1.))
  print('sector',q,x,y,y-x,max(ex,ey))
