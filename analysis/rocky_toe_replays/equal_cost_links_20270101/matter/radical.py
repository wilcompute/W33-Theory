from flavorcheck import *
def v(t,u,k):
 return s.Matrix(dims[t],dims[u],lambda i,j:get((0,k),(t,i),(u,j)))
vs={}
for t in (3,4):
 u=(-t)%5
 B=s.Matrix.vstack(*(v(t,u,k).T for k in range(4)))
 null=B.nullspace();assert len(null)==1
 vs[t]=null[0]
 print("rad",t,list(map(str,null[0])))
r=sum(vs[3][i]*vs[3][j]*vs[4][k]*get((3,i),(3,j),(4,k))for i,j,k in it.product(range(4),repeat=3))
print("334",r)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(radicals={t:list(map(str,v))for t,v in vs.items()},product334=str(r)),indent=2)+'\n')
