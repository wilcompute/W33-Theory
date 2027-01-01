from radical import *
h=s.Matrix([s.Rational(x)for x in json.load(open(Path(__file__).with_name('split.json')))[0]['h']])
vs[0]=h
def Y3(t,u,v,a,b,c):
 return sum(a[i]*b[j]*c[k]*get((t,i),(u,j),(v,k))for i,j,k in it.product(range(dims[t]),range(dims[u]),range(dims[v]))if a[i] and b[j] and c[k])
def unit(t,i):return s.eye(dims[t])[:,i]
# complements canonical wrt extra self-cubic.
B={}
for t in range(5):
 if t==3:
  a,b=3,4
 elif t==4:a,b=3,3
 elif t==0:a,b=0,0
 else:
  B[t]=[(0,unit(t,i))for i in range(dims[t])];continue
 cov=s.Matrix([[Y3(t,a,b,unit(t,i),vs[a],vs[b])for i in range(dims[t])]])
 assert (cov*vs[t])[0]!=0
 B[t]=[(0,v)for v in cov.nullspace()]+[(1,vs[t])]
mixed=0;bad=[];extra=[]
for a,b,c in it.combinations_with_replacement(range(5),3):
 if (a+b+c)%5:continue
 for i,(u,v,w)in enumerate(it.product(B[a],B[b],B[c])):
  typ=u[0]+v[0]+w[0]
  if typ==0:continue
  r=Y3(a,b,c,u[1],v[1],w[1])
  if typ==3:extra.append([a,b,c,str(r)])
  else:
   mixed+=1
   if r:bad.append([a,b,c,i,str(r)])
print("mixed",mixed,"nonzero",len(bad),"extra",extra)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(mixed=mixed,nonzero_mixed=bad,extra=extra),indent=2)+"\n")
