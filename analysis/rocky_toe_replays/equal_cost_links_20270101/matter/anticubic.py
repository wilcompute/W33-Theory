"""Conjugate cubic via dual monad determinant resolution over Q."""
from exact import *
# Koszul wedge resolution of K'=ker(g^t), rank six. Multiply by wedge^3(F^t) then twist det C.
def basis(k):
 out=[]
 for J in it.combinations(range(7),6-k):
  d=-sum(BD[j]for j in J)+k+6; ch=-sum(BC[j]for j in J)+sum(CC)
  out.extend((J,m)for m in classify(0,ch,d))
 return out
B2=basis(2);B3=basis(3);B4=basis(4);i3={v:i for i,v in enumerate(B3)};i4={v:i for i,v in enumerate(B4)}
def diff(item,idx):
 J,m=item;out=collections.Counter()
 for ell,j in enumerate(J):
  for n,b in GP[j]:
   for r,a in reduce(add(m,n)).items():out[idx[J[:ell]+J[ell+1:],r]]+=int(b)*a*(-1)**ell
 return {i:a for i,a in out.items()if a}
cols=[diff(c,i3)for c in B2]
print("anti dims",len(B2),len(B3),len(B4),flush=True)
prods=[];triples=[]
for tri in it.combinations_with_replacement([0,3,4],3):
 if sum(tri)%5:continue
 triples.append(tri);m=(0,)*5
 for j in tri:m=add(m,unit(j,5))
 out=collections.Counter()
 for J in it.combinations(range(7),3):
  for n,b in s.Poly(F[:,J].det(),*Z).terms():
   if not b:continue
   for r,a in reduce(add(m,n)).items():out[i3[J,r]]+=int(b)*a
 prods.append(dict(out))
dc=[diff(c,i4)for c in B3]
for row in prods+cols:
 res=collections.Counter()
 for i,v in row.items():
  for j,b in dc[i].items():res[j]+=v*b
 assert not any(res.values())
rank,normal=rankmod_rows(cols,len(B3),0,prods)
base=next((i for i,r in enumerate(normal)if r),None)
if base is not None:
 key=next(iter(normal[base]));values=[r.get(key,0)/normal[base][key]for r in normal]
 assert all(all(r.get(i,0)==values[j]*v for i,v in normal[base].items())and all(i in normal[base]for i in r)for j,r in enumerate(normal))
else: values=[0]*len(normal)
print("anti result",rank,triples,values,flush=True)
Path(__file__).with_suffix(".json").write_text(json.dumps(dict(dims=[len(B2),len(B3),len(B4)],rank=rank,triples=triples,normalized_values=list(map(str,values))),indent=2)+"\n")
