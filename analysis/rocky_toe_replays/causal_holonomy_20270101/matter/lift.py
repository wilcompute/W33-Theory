"""Characteristic zero lift of Pass13196 S monad, fixed rational maps."""
import itertools as it, sympy as s, numpy as np, json, math
from pathlib import Path
import toe_pass13194_four as P
import toe_pass13195_five as G
P.P=101
b=G.W((0,0,0,1,3),(4,3,2,1),(0,2,4),np.random.default_rng(4))
Z=s.symbols("z0:5");mon=lambda m:math.prod(z**i for z,i in zip(Z,m))
# reproduce the same finite-field chart with rational syzygies. Since the modular
# reduction of the rational nullspace basis is full, find a lift of the supplied seed.
F=s.Matrix([[sum(int(v)*mon(m)for m,v in Pp.items())for Pp in row]for row in b.lin])
L=s.Matrix([sum(mon(m)for m in pp)for pp in b.l]);un=b.un
out=[]
for t,j,m in un:
 V=s.zeros(3,1)
 if t=="q":V=F[:,j]*mon(m)
 else:V[j[0]]=L[j[1]]*mon(m)
 out.append(V)
target=[(i,m)for i in range(3)for m in P.MO[3]if P.w(m)==(-b.ga[i])%5]
idx={v:i for i,v in enumerate(target)}
A=s.zeros(len(target),len(un))
for j,V in enumerate(out):
 for i,x in enumerate(V):
  for m,v in s.Poly(x,*Z).terms():
   if v:A[idx[i,m],j]=v
K=A.nullspace();NR=[]
for v in K:
 NR.append([int(x.p)%101*pow(int(x.q),-1,101)%101 for x in v])
assert len(K)==len(b.K)==P.rank(NR)
orig=b.x @ b.K%101
# solve N^T x = orig, via modular rref
C=np.column_stack((np.array(NR).T,orig));R,piv=P.rref(C);v=np.zeros(len(K),np.int64)
assert len(piv)==len(K)
for r,j in enumerate(piv):v[j]=R[r,-1]
x=sum((int(vv)*kk for vv,kk in zip(v,K)),s.zeros(len(un),1))
q=s.zeros(5,1);Q=s.zeros(3,4)
for (t,j,m),a in zip(un,x):
 if t=="q":q[j]+=a*mon(m)
 else:Q[j[0],j[1]]+=a*mon(m)
g=q.col_join(L);F=F.row_join(Q)
assert all(s.expand(v)==0 for v in F*g)
def imod(x):return int(x.p)%101*pow(int(x.q),-1,101)%101
assert all({m:imod(s.Rational(x))for m,x in s.Poly(F[i,j],*Z).terms()if imod(s.Rational(x))}==b.f[i][j]for i,j in it.product(range(3),range(9)))
assert all({m:imod(s.Rational(x))for m,x in s.Poly(g[j],*Z).terms()if imod(s.Rational(x))}==b.g[j]for j in range(9))
res=dict(BD=b.db,BC=[(-t)%5 for t in b.sb],CC=[(-t)%5 for t in b.ga],f=[[str(s.expand(v))for v in row]for row in F.tolist()],g=list(map(str,g)),modular_seed=4,prime=101,composition_rank=A.rank(),nullspace_dim=len(K),lift=True)
Path(__file__).with_suffix('.json').write_text(json.dumps(res,indent=2)+'\n');print("lift exact",A.rank(),len(K),flush=True)
