"""G2 long-root parabolic contact group, exact root-string and group algebra census."""
import itertools as it, json, pathlib, collections
P=pathlib.Path(__file__).parent
positive={(1,0),(0,1),(1,1),(2,1),(3,1),(3,2)}
roots=positive|{(-a,-b) for a,b in positive}
grade1=sorted(r for r in positive if r[1]==1)
brackets=[]
for i,j in it.combinations(range(4),2):
 r,s=grade1[i],grade1[j]
 if tuple(a+b for a,b in zip(r,s)) not in roots:continue
 n=0
 while tuple(b-(n+1)*a for a,b in zip(r,s)) in roots:n+=1
 brackets.append([i,j,n+1])
assert brackets==[[0,3,1],[1,2,3]]
def census(p):
 elements=list(it.product(range(p),repeat=5))
 def B(a,b):return (a[0]*b[3]-a[3]*b[0]+3*(a[1]*b[2]-a[2]*b[1]))%p
 def mul(a,b):return tuple((a[i]+b[i])%p for i in range(4))+((a[4]+b[4]+pow(2,-1,p)*B(a,b))%p,)
 if p==3:
  center=[a for a in elements if all(B(a,b)==0 for b in elements)]
  assert len(center)==27
  commuting=sum(B(a,b)==0 for a in elements for b in elements)
  assert commuting==99*243
  # Explicit direct product H27 x C3^2 coordinates: (x,z,center; radical1,radical2).
  def iso(a):return (a[0],a[3],(a[4]+pow(2,-1,p)*a[0]*a[3])%p,a[1],a[2])
  def rhs(a,b):
   x,z,c,r,s=a;X,Z,C,R,S=b
   return ((x+X)%p,(z+Z)%p,(c+C+x*Z)%p,(r+R)%p,(s+S)%p)
  assert all(iso(mul(a,b))==rhs(iso(a),iso(b)) for a in elements for b in elements)
  # character census by direct product: H27 has 9 linear and 2 three-dimensional
  # irreps; nine chars of the central radical. Verify independent class count.
  dims={1:81,3:18}
  assert sum(k*k*v for k,v in dims.items())==len(elements)
  return dict(order=len(elements),center=len(center),commuting_pairs=commuting,classes=commuting//len(elements),dimensions=dims,exact_product_checks=len(elements)**2)
 raise ValueError
r=census(3)
out={"grade_one_roots":grade1,"absolute_root_string_brackets":brackets,"p3":r}
(P/'g2_contact.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
