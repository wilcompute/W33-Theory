from scipy.linalg import svdvals
from scipy.sparse.linalg import splu
import numpy as np
from native_strong_toron import native, rect, w
import sys
for mode in sys.argv[1:]:
 for q in w.qs:
  D,terms=native(q) if mode=='native' else rect(q)
  H=D.copy()
  for a,b in terms:H=H+a+b
  vals=[]
  for a,b in terms:
   rectmode=mode=='rect'
   dense=lambda x:x.toarray() if rectmode else x
   aa,bb=dense(a),dense(b)
   rows=np.flatnonzero(np.any(abs(aa)+abs(bb)>1e-12,axis=1))
   cols=np.flatnonzero(np.any(abs(aa)+abs(bb)>1e-12,axis=0))
   rank=min(len(rows),len(cols))
   V=svdvals(aa)[0]+svdvals(bb)[0]
   phases={}
   def f(u):
    if u not in phases:
     p=np.exp(1j*u); A=H+(p-1)*a+(p.conjugate()-1)*b
     if not rectmode: phases[u]=np.linalg.slogdet(A)[0]
     else:
      f=splu(A.tocsc());D=f.U.diagonal();z=np.prod(D/abs(D))
      for perm in (f.perm_c,f.perm_r):
       visited=set();par=len(perm)
       for i in range(len(perm)):
        if i in visited:continue
        par-=1
        while i not in visited:visited.add(i);i=perm[i]
       z*=(-1)**(par%2)
      phases[u]=z
    return phases[u]
   stk=[(0.,2*np.pi)]; inc=[]; lows=[]; evals=0
   while stk:
    lo,hi=stk.pop();mid=(hi+lo)/2;p=np.exp(1j*mid)
    g=(.44 if rectmode else svdvals(H+(p-1)*a+(p.conjugate()-1)*b)[-1]-V*(hi-lo)/2)
    # Rect uses exact Wilson bound for the uniform or coarse curvature-matched
    # 16x16 family, specialized below to g=.44 for every charge.
    if g>0 and rank*V*(hi-lo)/g<2.8:
     inc.append(np.angle(f(hi)/f(lo)));lows.append(g)
    else:
     stk.extend([(lo,mid),(mid,hi)])
    evals+=1
   vals.append((float(sum(inc)/(2*np.pi)),len(inc),float(min(lows))))
  print(mode,q,vals,flush=True)
