import numpy as np
from scipy.linalg import svdvals
import wilson_wall_reference as w
w.R=2.
assert len(set(sum((list(w.ed[e]) for e in w.vol),[])))==6
w.MASS=1.5
w.AMP=0.
for q in (6,):
 d,p,b,cg,eta,xy,_=w.flatdata(q)
 L=np.array([svdvals(x+y)[0]/w.N for x,y in xy]+[svdvals(p+b)[0]])
 minlo=100.; calls=0
 stk=[(np.zeros(3),np.full(3,np.pi))]
 while stk:
  c,h=stk.pop()
  z=np.exp(1j*c[-1]); K=w.Dxy(q,c[0]/q,c[1]/q)+p*z+b*z.conjugate()
  sig=svdvals(K)[-1];calls+=1
  lo=sig-np.max(L*h)
  if lo>3.: minlo=min(minlo,lo)
  else:
   j=np.argmax(L*h); hh=h.copy();hh[j]*=.5
   assert hh[j]>1e-7
   dd=np.zeros(3);dd[j]=hh[j]
   stk.extend([(c+dd,hh),(c-dd,hh)])
  if calls%5000==0: print('progress',q,calls,len(stk),minlo,flush=True)
 print('FULL',q,L,calls,minlo,1/(1/cg+(1+eta**2)/minlo),w.pq(q,0,0)[0],flush=True)
