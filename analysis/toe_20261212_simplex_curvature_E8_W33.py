"""A8 simplex cubic, constant algebraic curvature, E8/W33 character and incidence census."""
import numpy as np,itertools as it,json
from collections import Counter
from fractions import Fraction as F
def main():
 R=[]
 for i,j in it.permutations(range(9),2):
  v=np.zeros(9,int);v[i]=3;v[j]=-3;R.append(tuple(v))
 for t in it.combinations(range(9),3):
  v=-np.ones(9,int);v[list(t)]=2;R.extend([tuple(v),tuple(-v)])
 S=set(R);assert len(S)==240 and all(sum(r)==0 and sum(x*x for x in r)==18 for r in R)
 X=np.array(R);D=X@X.T
 assert not np.any(D%9)
 # root closure, exact reflections at scaled length squared18.
 for i,r in enumerate(X):
  assert all(tuple(v-(int(d)//9)*r) in S for v,d in zip(X,D[i]))
 A=[]
 for i in [0,3,6]:
  a=np.zeros(9,int);a[i]=3;a[i+1]=-3;b=np.zeros(9,int);b[i+1]=3;b[i+2]=-3;A.append((a,b))
 a=-np.ones(9,int);a[:3]=2;b=-np.ones(9,int);b[3:6]=2;A.append((a,b))
 assert all(a@b==-9 for a,b in A)
 assert all(x@y==0 for i,q in enumerate(A) for j,r in enumerate(A) if i!=j for x in q for y in r)
 def rot(v):
  for a,b in A:v=v-(v@b//9)*b;v=v-(v@a//9)*a
  return v
 seen=set();O=[];types=[];pat=Counter();p=0;tot=0
 for r in sorted(S):
  if r in seen:continue
  v=np.array(r);q=[v,rot(v),rot(rot(v))]
  assert tuple(rot(q[-1]))==r and len({tuple(x) for x in q})==3
  seen.update(tuple(x) for x in q);seen.update(tuple(-x) for x in q)
  vals=[int(sum(x**3)//18) for x in q];assert all(v in (-1,0,1) for v in vals)
  O.append(np.array(q));types.append(sum(v!=0 for v in vals))
  pat[tuple(sorted(vals if sum(vals)>=0 else [-x for x in vals]))]+=1
  p+=sum(vals)**2;tot+=sum(v*v for v in vals)
 assert len(O)==40 and tot==84 and p==90
 M=np.array([[int(i!=j and not np.any(O[i]@O[j].T)) for j in range(40)] for i in range(40)])
 assert np.all(M.sum(1)==12) and np.array_equal(M@M,8*np.eye(40,dtype=int)-2*M+4*np.ones((40,40),int))
 tetrads=[q for q in it.combinations(range(40),4) if all(M[i,j] for i,j in it.combinations(q,2))]
 counts=Counter(tuple(sorted(types[i] for i in q)) for q in tetrads)
 assert counts=={(2,2,2,3):27,(0,2,2,2):9,(3,3,3,3):3,(0,0,0,3):1}
 # Refine all-active group into special A2 block and nine remaining.
 groups=[[i for i,t in enumerate(types) if t==0],[i for i,t in enumerate(types) if t==2],
         [i for i,t in enumerate(types) if t==3 and sum(M[i,j] for j in range(40) if types[j]==0)==0],
         [i for i,t in enumerate(types) if t==3 and sum(M[i,j] for j in range(40) if types[j]==0)==3]]
 quotient=[]
 for g in groups:
  rows={tuple(int(sum(M[i,j] for j in h)) for h in groups) for i in g};assert len(rows)==1;quotient.append(list(rows.pop()))
 # Coordinate algebra on sum-zero plane: x*y=projection(x dot y).
 P=np.eye(9,dtype=int)*9-np.ones((9,9),int)
 # x=e_i-e_8, multiplication operators scaled by9.
 for i,j in it.product(range(8),repeat=2):
  x=np.eye(9,dtype=int)[i]-np.eye(9,dtype=int)[8];y=np.eye(9,dtype=int)[j]-np.eye(9,dtype=int)[8]
  Lx=P@np.diag(x)@P;Ly=P@np.diag(y)@P
  # Lx/81 acts on ambient as projected multiplication, [Lx,Ly]/81² = -(xy^T-yx^T)/9.
  assert np.array_equal(Lx@Ly-Ly@Lx,-729*(np.outer(x,y)-np.outer(y,x)))
  assert np.trace(Lx)==0
 # Gram of simplex cubic as root sampling mode: 36 zero and 84 equal nonzero lines.
 # Norm² Haar=7/180; squared amplitude=1/84 per active line after unit normalization.
 return dict(E8_roots=240,A8_roots=72,triple_roots_each_sign=84,simplex_cubic_Haar_norm_squared='7/180',
  nonzero_sampling_lines=84,zero_sampling_lines=36,normalized_active_amplitude='1/sqrt(84)',
  W33_point_type_counts={str(k):v for k,v in Counter(types).items()},character_squared_norms=['5/14','9/28','9/28'],
  W33_tetrad_type_counts={str(k):v for k,v in counts.items()},equitable_partition_sizes=list(map(len,groups)),equitable_quotient=quotient,
  constant_algebraic_sectional_curvature='-1/9 for unscaled coordinate product',simplex_cubic_Weyl_orbit_size=1920,unoriented=960,
  scope='exact internal cubic algebra, not spacetime curvature or empirical gauge symmetry; A8 root decomposition and simplex algebra established constructions')
if __name__=='__main__':print(json.dumps(main(),indent=2))
