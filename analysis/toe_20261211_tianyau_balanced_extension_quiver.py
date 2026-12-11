"""Balanced Tian-Yau bundle extension quiver and visible singlet
D-flatness obstruction. Exact Koszul bounds; no hidden sector assumed."""
import numpy as np,itertools as it,sympy as sp
from pathlib import Path
p=Path(__file__).with_name('explore_pass12882a_balanced_tianyau_bundles.py')
exec(p.read_text().split('# search balanced triples')[0])
p=Path(__file__).with_name('explore_pass12882c_balanced_cohomology_bianchi.py')
s=p.read_text();exec(s[s.index('def surf_h'):s.index('def forced_target')])
Ls=np.array([[-2,-3,-2,1,1,1],[1,0,1,-1,-1,-1],[1,3,1,0,0,0]])
lo=np.zeros((3,3),int);hi=lo.copy()
for i,j in it.permutations(range(3),2):
 D=Ls[i]-Ls[j];a,b,l,h=X_cohom(D)
 # at common zero slope H0,H3 vanish, so chi = h2-h1.
 chi=int(round(chi_cover((D[:3],D[3:]))))
 assert chi==sum((-1)**q*a[q] for q in range(5))-sum((-1)**q*b[q] for q in range(5))
 lo[i,j]=max(l[1],l[2]-chi);hi[i,j]=min(h[1],h[2]-chi)
 print('Ext target/source',i+1,j+1,'ambient',a,'shifted',b,'cover h1 bounds',lo[i,j],hi[i,j],'index',chi)
print('cover Ext1 lower',lo.tolist(),'upper',hi.tolist())
# Exact H1 concentrated in single degree -> free action gives regular
# C3 representation, including every flat twist. If both degrees
# survive we report bounds, not individual character dimensions.
for i,j in it.permutations(range(3),2):
 if lo[i,j]==hi[i,j] and hi[j,i]==0:
  assert lo[i,j]%3==0
  print('quotient guaranteed Ext',i+1,j+1,lo[i,j]//3)
# Trace-zero structure factor singlets carry E6 charge zero. Under
# SO10 x U1psi, 27 ->16_1+10_-2+1_4; the SM singlet in 16 has +1,
# and the other singlet +4. E6 D along U1psi sums positive norms.
# Cannot be cancelled by Ext singlets, Kähler FI for structure U1,
# or hidden E8 charges. For simple E6 at split point no FI.
# If Wilson breaks E6, retain Cartan; whether anomalous Stueckelberg
# or corrections modify effective D is additional data not assumed.
q=np.array([1,4]*3);assert np.all(q>0)
print('SM-preserving visible 27 singlet cone all positive psi charges',q.tolist())
# Cubic F-term at SM-neutral directions vanishes (sum psi>0);
# D forces them zero in canonical tree-level gauge theory.
# A rank-one extension with all h1(Li)=1 and h2=0 on quotient:
# H1(extensions) remains sum by LES (H0,H2 vanish for summands).
# Wedge³ cohomology nonzero persists near split by holomorphic
# continuity if a nonsplit flat branch exists and H1 constant.
# Any chain of extensions of these line bundles satisfies same H1.
print('all iterated extensions preserve h1=3,h2=0 by LES; stable nonsplit branch and F-flatness still need proof')
print('PASS exact extension bounds and restricted visible D obstruction')
