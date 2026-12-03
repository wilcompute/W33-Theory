import wilson_wall_reference as w
import numpy as np
from scipy.linalg import svdvals
w.R=2.
w.MASS=1.5
w.AMP=0.
masks=w.masks_to_lifts(w.MASK)
for q in w.qs:
 d,p,b,cg,eta,xy,_=w.flatdata(q)
 L=np.array([svdvals(x+y)[0] for x,y in xy]+[svdvals(p+b)[0]])
 F=[np.zeros_like(d.real),np.zeros_like(d.real)]
 for mu in (0,1):
  e0,e1=w.ed[w.vol[mu]]
  for x,y in w.xy:
   xx,yy=((x+1)%w.N,y) if mu==0 else (x,(y+1)%w.N)
   i=2*(w.b_lut[x,y]*len(w.boundary)+w.bi[e0])
   j=2*(w.b_lut[xx,yy]*len(w.boundary)+w.bi[e1])
   F[mu][i:i+2,j:j+2]=q*masks[mu][x,y]/192
 M=np.array([np.max(abs(f)) for f in F])
 weights=np.r_[L[:2]/w.N,L[-1],max(L[:2]*M)]
 minlo=100.; calls=0
 stk=[(np.array([0.,0.,0.,.0175]),np.array([np.pi,np.pi,np.pi,.0175]))]
 while stk:
  c,h=stk.pop()
  z=np.exp(1j*c[2]); K=d+p*z+b*z.conjugate()
  for mu in (0,1):
   a0,a1=xy[mu]; E=np.expm1(1j*(c[mu]/w.N+c[3]*F[mu]))
   K=K+a0*E+a1*E.conjugate().T
  sig=svdvals(K)[-1];calls+=1
  lo=sig-max(*(L[:2]*(h[:2]/w.N+M*h[-1])),L[2]*h[2])
  if lo>.03: minlo=min(minlo,lo)
  else:
   j=np.argmax(weights*h); hh=h.copy();hh[j]*=.5
   assert hh[j]>1e-8
   dd=np.zeros(4);dd[j]=hh[j]
   stk.extend([(c+dd,hh),(c-dd,hh)])
 print('PATH_FULL',q,L,M,calls,minlo,1/(1/cg+(1+eta**2)/minlo),w.pq(q,0,0)[0],flush=True)
