"""Hoppe test on the covering quintic. Exact syzygies on the hyperplane."""
from rational import run,M,coeff,x,s,it,json,Path
data,f,Q,B,ch=run(2)
def allm(d):return sum([M(d,c) for c in range(5)],[])
T=allm(3)
assert s.Matrix([coeff(v,T) for v in f]).rank()==5
# A constant skew block K, plus the restricted quadratic r.
cols=[]
for i,j in it.combinations(range(5),2):
    col=[0]*5
    col[i]=f[j];col[j]=-f[i]
    cols.append(col)
for m in allm(2):cols.append([a*m for a in x]+[0])
S=s.Matrix([sum([coeff(v,T) for v in col],[]) for col in cols])
print(S.shape,S.rank())
assert S.rank()==len(cols)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(cubic_rank=5,syzygy_shape=S.shape,syzygy_rank=S.rank()))+'\n')
