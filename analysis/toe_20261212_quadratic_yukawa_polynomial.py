"""Exact polynomial second-order Yukawa vanishing on all 23 tangent coordinates."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_full_yukawa_tangent.py').read_text(encoding='utf-8').split('\ndirections=[]')[0])
from itertools import combinations_with_replacement
dirs=[]
for i,j in it.permutations(range(4),2):
 for k,v in enumerate(basisK(line(i,j))):dirs.append((i,j,k,{(i,j):v}))
assert len(dirs)==23
# Off the Maurer-Cartan locus the canonical primitive need not solve the
# equation. Its projected product nevertheless defines a homogeneous
# quadratic polynomial, whose restriction to the integrable locus is Y2.
def rawprim(o,K):return {q:plus((-1,H(v,K(q)))) for q,v in o.items() if not zero(v)}
def second(A):
 A2=rawprim(productmat(A,A),lambda q:line(*q));mods=[(dual(A),dual(A2),s,dK) for s in starts]+[(liftw(A),liftw(A2),h0,deg2)]
 jets=[]
 for W,W2,s,K in mods:
  a=primmod(ob(W,s,K),K)
  o2=addmat((1,ob(W,a,K)),(1,ob(W2,s,K)))
  jets.append([s,a,rawprim(o2,K)])
 ans=[]
 for i,j in combinations_with_replacement(range(3),2):
  o=({}, {})
  for a in range(3):
   for b in range(3-a):
    o=plus((1,o),(1,cup(jets[i][a],jets[j][b],jets[3][2-a-b])))
  pp=P(o,(0,0,0,0));ans.append(sum(x for c in pp for x in c.values()))
 return ans
diag=[second(a) for _,_,_,a in dirs];nz=[]
for i,j in it.combinations(range(len(dirs)),2):
 v=second(addmat((1,dirs[i][3]),(1,dirs[j][3])))
 c=[a-b-d for a,b,d in zip(v,diag[i],diag[j])]
 if any(c):nz.append(dict(pair=[i,j],coefficients=list(map(str,c))))
print('diagonal nonzero',sum(any(x) for x in diag),'off-diagonal nonzero',len(nz),flush=True)
out=dict(tangent_dimension=len(dirs),diagonal_nonzero=sum(any(x) for x in diag),off_diagonal_nonzero=len(nz),
 coefficients_tested=6*len(dirs)*(len(dirs)+1)//2,nonzero_pairs=nz,
 theorem='If polynomial identically zero, every integrable second-order jet in this tangent space has vanishing canonical Y2; closed A2 corrections have zero first derivative, and changes of continued matter basis multiply lower vanishing coefficients. No third-order/all-order claim.')
data=Path(__file__).resolve().parents[1]/'data'
(data/'toe_20261212_quadratic_yukawa_polynomial.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
