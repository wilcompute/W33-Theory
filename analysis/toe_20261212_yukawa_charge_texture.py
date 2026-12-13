"""Bundle-charge selection rule for cubic Yukawa order on the mixed four-line quiver."""
import itertools as it,json
from collections import Counter
arrows=[(0,1),(0,2),(1,3),(2,3),(3,0),(1,2),(2,1)]
def w(i,j):return tuple(int(k==j)-int(k==i) for k in range(4))
targets={(i,j):tuple(int(k==i)+int(k==j)-int(k==1)-int(k==2) for k in range(4)) for i,j in it.combinations_with_replacement((1,2,3),2)}
minima={};hist={}
# DP over arbitrary directed insertion words; actual cup products are a subset.
D=Counter({((0,0,0,0),0):1})
for n in range(9):
 for ij,t in targets.items():
  count=sum(v for (net,a),v in D.items() if net==t and a>0)
  if count:
   minima.setdefault(ij,n);hist[str(ij),n]=count
 E=Counter()
 for (net,a),v in D.items():
  for i,j in arrows:
   E[tuple(x+y for x,y in zip(net,w(i,j))),a+int(i==0)]+=v
 D=E
for (i,j),n in minima.items():assert n==3+int(i==3)+int(j==3)
assert len(minima)==6
out=dict(arrows=arrows,minimum_insertion_orders={str(k):v for k,v in minima.items()},
 ordered_charge_compatible_words={str(k):v for k,v in hist.items()},matrix_order=[[3,3,4],[3,3,4],[4,4,5]],
 theorem='For any word contributing to the shifted Koszul component, a>=1 nonambient arrows 0->1,2. Vertex0 balance gives reverse count r=a; vertex3 balance gives lower count f=a+d, d=#matter3 insertions. Therefore length >=3a+d>=3+d. Pure ambient words have no theta and H3(A,O)=0. Applies to path-homogeneous homotopy and closed corrections in the seven Ext1 arrow spaces; basis changes may mix texture entries. No guarantee that allowed coefficients are nonzero.')
print(json.dumps(out,indent=2))
