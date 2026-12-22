"""Exact symmetry reduction on two conflicting D4 tetrads and nonperturbative gap controls."""
import mpmath as mp,json
mp.mp.dps=55
out=[]
for J in [mp.mpf(2),mp.mpf(8)]:
 mu=mp.mpf(1)
 from fractions import Fraction as F
 # local dependency no imports that rerun full root census
 tab={(0,0):F(1)}
 for depth in range(1,8):
  for r in range(5):
   s=depth-r
   if 0<=s<=4:tab[r,s]=(r*tab.get((r-1,s),0)+s*tab.get((r,s-1),0))/(F(r-s)+F(int(J))*(4-r)*s)
 c=4*(tab[3,4]+tab[4,3]);cf=mp.mpf(c.numerator)/c.denominator
 for h in map(mp.mpf,['.01','.025','.05','.1','.2']):
    H=mp.matrix(25)
    for r in range(5):
      for s in range(5):
       i=5*r+s;H[i,i]=mu*(r-s)+J*(4-r)*s
       if r<4:H[i,i+5]=H[i+5,i]=-h*mp.sqrt((r+1)*(4-r))
       if s<4:H[i,i+1]=H[i+1,i]=-h*mp.sqrt((s+1)*(4-s))
    e=mp.eigsy(H,eigvals_only=True);gap=e[1]-e[0];pred=2*cf*h**8
    out.append({'J':float(J),'h':float(h),'low_gap':float(gap),'prediction':float(pred),'ratio':float(gap/pred),'third_level_gap':float(e[2]-e[1])})
print(json.dumps(out,indent=2))
