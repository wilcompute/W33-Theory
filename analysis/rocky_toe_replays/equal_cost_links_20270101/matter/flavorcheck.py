import json,itertools as it,sympy as s,numpy as np
from pathlib import Path
d=json.load(open(Path(__file__).with_name('exact.json')))
rows={tuple(tuple(x)for x in t):s.Rational(v)for t,v in zip(d['triples'],d['modular'][0]['values'])}
get=lambda *x: rows.get(tuple(sorted(x)),s.S(0))
dims=[4,3,3,4,4]
Y=[s.Matrix(4,4,lambda i,j:get((0,k),(0,i),(0,j)))for k in range(4)]
M=[Y[0].inv()*x for x in Y]
assert all(a*b==b*a for a in M for b in M)
char=M[1].charpoly().as_expr();assert s.discriminant(char)!=0
print("simple spectrum",s.factor(char),flush=True)
# Invariant field decomposition: 0 eigenvalue and cubic factorization.
# For phase-neutral Higgs, other char-pair family matrices intertwine this rank-four algebra?
A=[]
for t in range(5):
 u=(-t)%5
 mat=[s.Matrix(dims[t],dims[u],lambda i,j:get((0,k),(t,i),(u,j)))for k in range(4)]
 ranks=[x.rank()for x in mat]
 A.append(dict(t=t,u=u,ranks=ranks))
 print(A[-1],flush=True)
# Find exact rank-one directions of Y0 via primitive idempotents. char factors 1+1+2?
eigs=np.linalg.eigvals(np.array(M[1],dtype=float))
data=dict(charpoly=str(s.factor(char)),eigenvalues=[[float(x.real),float(x.imag)]for x in eigs],distinct=True,commute=True,neutral_slice_ranks=A)
Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
