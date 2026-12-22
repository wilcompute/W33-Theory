import itertools,numpy as np,json
rows=[]
for q in (3,5,7,11,13,17,19):
 E=np.eye(4,dtype=int);u,f,v,g=E;V=g+u
 def bracket(x,y):return int((x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2])%q)
 def canon(x):
  x=np.array(x)%q;a=int(next(y for y in x if y));return tuple(map(int,x*pow(a,-1,q)%q))
 pairs=0
 for r in range(1,q):
  S=[canon(f+i*u) for i in range(q)]+[canon(V+i*v) for i in range(q)]+[canon(u+r*v)]
  assert len(set(S))==2*q+1 and all(bracket(a,b) for a,b in itertools.combinations(S,2))
  for a in range(1,q):
   b=-pow(a,-1,q)%q
   # swap U and V with basis u,f,v,V; check symplectic all pairs.
   before=[u,f,v,V];after=[a*v,pow(a,-1,q)*V,b*u,pow(b,-1,q)*f]
   assert all(bracket(x,y)==bracket(xx,yy) for (x,xx),(y,yy) in itertools.product(zip(before,after),repeat=2))
   assert canon(after[0]+r*after[2])==canon(u+(-a*a*pow(r,-1,q)%q)*v)
   pairs+=1
 n=q*q*(q*q+1)*(q*q-1)**2//2;G=q**4*(q*q-1)**2*(q*q+1)//2
 orbits=1 if q%4==3 else 2
 assert G//(n//orbits)==q*q*orbits
 rows.append(dict(q=q,size=2*q+1,family_count=n,orbits=orbits,stabilizer_order=q*q*orbits,swap_checks=pairs))
print(json.dumps(rows,indent=2))
