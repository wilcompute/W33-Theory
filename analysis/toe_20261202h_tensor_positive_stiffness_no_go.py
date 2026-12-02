import itertools as it,sympy as s,json
q=s.symbols('q0:3');v=s.symbols('v0:3');pairs=list(it.combinations_with_replacement(range(3),2));mon=[q[i]*q[j] for i,j in pairs];ij=list(it.combinations_with_replacement(range(6),2))
G=s.Matrix([[q[i]*int(j==a)+q[j]*int(i==a) for a in range(3)] for i,j in pairs])
cols=[];Ks=[]
for i,j in ij:
 for m in mon:
  K=s.zeros(6);K[i,j]=K[j,i]=m;Ks.append(K);prod=K*G
  cols.append({(a,b,ex):c for a in range(6) for b in range(3) for ex,c in s.Poly(prod[a,b],*q).terms() if c})
keys=sorted(set().union(*(c.keys() for c in cols)));M=s.Matrix([[c.get(k,0) for c in cols] for k in keys]);ker=M.nullspace();assert len(ker)==1
h=s.Matrix([v[i]*v[j] for i,j in pairs]);bases=[]
for x in ker:
 K=s.zeros(6)
 for c,B in zip(x,Ks):
  if c:K+=c*B
 assert s.expand((h.T*K*h)[0])==0
 assert K.subs(dict(zip(q,[1,0,0]))).eigenvals()=={0:3,-s.Rational(1,2):1,s.Rational(1,2):1,1:1}
 bases.append([[str(a) for a in K.row(i)] for i in range(6)])
print('RESULT '+json.dumps({'shape':list(M.shape),'rank':M.cols-len(ker),'kernel_dimension':len(ker),'rank_one_contractions':['0'],'bases':bases,'scope':'Exact homogeneous real symmetric quadratic stiffness satisfying displacement Ward identity; no rotational invariance assumed. Unique nonzero solution is indefinite.'}),flush=True)
