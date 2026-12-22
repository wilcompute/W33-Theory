import numpy as np,itertools,json
def modrank_lie(p,omega,controls):
 q=3;inv2=2
 def W(v):
  a,b,c,d=v;M=np.zeros((9,9),dtype=np.int64)
  for x,y in itertools.product(range(q),repeat=2):
   M[((x+b)%q)*q+(y+d)%q,x*q+y]=pow(omega,(a*(x+inv2*b)+c*(y+inv2*d))%q,p)
  return M
 sets=[[(i,1,0,0) for i in range(3)],[(1,0,j,1) for j in range(3)],[(1,0,1,0)]]
 def op(L,sgn):return sum(W(v)+sgn*W(tuple((-x)%3 for x in v)) for v in L)%p
 if controls=='cos':G=[op(L,1) for L in sets]
 elif controls=='quadratures':G=[op(L,s) for L in sets for s in (1,-1)]
 elif controls=='individual_cos':G=[op([v],1) for L in sets for v in L]
 elif controls.startswith('one_sine'):
  L=[v for A in sets for v in A];G=[op([v],1) for v in L]+[op([L[int(controls[-1])]],-1)]
 else:raise ValueError()
 basis={};Q=[]
 def add(X):
  R=X.ravel().copy()%p
  for j,b in sorted(basis.items()):
   if R[j]:R=(R-R[j]*b)%p
  if not np.any(R):return False
  v=int(np.flatnonzero(R)[0]);R=R*pow(int(R[v]),-1,p)%p
  basis[v]=R;Q.append(R.reshape(9,9));return True
 for x in G:add(x)
 i=0
 while i<len(Q):
  x=Q[i];i+=1
  for y in G:add(x@y-y@x)
 return len(Q)
rows=[]
for p,w in [(7,2),(13,3),(19,7),(31,5),(37,10)]:
 assert pow(w,3,p)==1 and w!=1
 rows.append(dict(prime=p,cos=modrank_lie(p,w,'cos'),quadratures=modrank_lie(p,w,'quadratures'),individual_cos=modrank_lie(p,w,'individual_cos'),one_sine=[modrank_lie(p,w,'one_sine'+str(i)) for i in range(7)] ))
print(json.dumps(rows,indent=2))
