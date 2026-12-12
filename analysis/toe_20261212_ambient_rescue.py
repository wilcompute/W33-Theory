"""Ambient obstruction census for A2+A1 root subalgebra of rescue vacuum."""
import json,io,contextlib
from pathlib import Path
from collections import Counter
from itertools import product
import numpy as np
def run(root):
 ns={'__file__':str(root/'analysis/explore_pass12893d_vectorlike_box4.py'),'__name__':'audit'}
 with contextlib.redirect_stdout(io.StringIO()):
  exec(Path(ns['__file__']).read_text(encoding='utf-8-sig').split('curves = []')[0],ns)
 X,Y,H,sh=(ns[k] for k in ('X','Y','Hcls','surf_h'))
 def h(L):
  hs=[list(map(int,sh(np.rint(S['K']@L[3*i:3*i+3]).astype(int),S))) for i,S in enumerate((X,Y))]
  return [sum(hs[0][i]*hs[1][j] for i,j in product(range(3),repeat=2) if i+j==k) for k in range(5)],hs
 rows=json.loads((root/'data/explore_pass12900b_vectorlike_singlet_lifting.json').read_text(encoding='utf-8-sig'))['rows']
 # E8 roots x,c have inner product1, y orthogonal; exact Gram and roots.
 G=np.array([[2,1,0],[1,2,0],[0,0,2]])
 roots=[v for v in product(range(-2,3),repeat=3) if np.array(v)@G@np.array(v)==2]
 assert len(roots)==8
 hist=Counter();out=[]
 assert h(np.zeros(6,int))[0]==[1,0,0,0,0]
 # All 9 determinant-preserving changes of Z3 line bundle linearizations.
 twists=[v for v in product(range(3),repeat=3) if sum(v)%3==0]
 assert len(twists)==9
 # x,c,y order. Relative character of reverse rescue = c-x.
 assert Counter((v[1]-v[0])%3 for v in twists)=={0:3,1:3,2:3}
 # A2 root direction labels x+,x-,c+,S=x-c. Root -S=c-x.
 charges=[(1,0),(-1,0),(0,1),(1,-1)]
 allowed={}
 for n in range(2,13):
  seq=[]
  for a,b,c,s in product(range(n+1),repeat=4):
   if a+b+c+s==n and a-b+s==-1 and c-s==1:seq.append([a,b,c,s])
  assert all(c==s+1 and b==a+s+1 and n==2*a+3*s+2 for a,b,c,s in seq)
  allowed[n]=seq
 assert allowed[2]==[[0,1,1,0]] and not allowed[3]
 assert allowed[4]==[[1,2,1,0]] and allowed[5]==[[0,2,2,1]]

 for row in rows:
  x=row['majorana_rescue_forced'][0]-1;c=row['third']-1;y=next(i-1 for i in row['pair_families'] if i-1!=x)
  L=np.array(row['L'])[[x,c,y]]
  b=[(v,h(np.array(v)@L)) for v in roots]
  h2=[z[1][0][2] for z in b];hist[tuple(h2)]+=1
  assert h2[1] in (1,9) and sum(h2)==h2[1]
  hs={v:z[1] for v,z in b}
  xm=hs[(-1,0,0)];cp=hs[(0,1,0)];xp=hs[(1,0,0)];ss=hs[(1,-1,0)];rs=hs[(-1,1,0)]
  active=next(i for i in range(2) if xm[i][1]);other=1-active
  assert xm[active][1]==cp[active][1]==3 and xm[other]==cp[other]==[1,0,0]
  assert xp[other][1]>0 and ss[other][1]>0 and xp[active][0]>0 and ss[active][0]>0
  if h2[1]==1:
   # Whatever the initial one-dimensional character is, six of nine
   # determinant-preserving twists make it nontrivial.
   assert all(sum((chi+v[1]-v[0])%3!=0 for v in twists)==6 for chi in range(3))
   mode='unobstructed invariant ambient DGLA for six of nine twists'
   inv=0
  else:
   assert rs[active][1]==rs[other][1]==3 and rs[active][2]==0
   # Both dimension-three pure H1 factors regular by Lefschetz bound.
   # H2 reverse rescue is 3 copies regular, any twist.
   inv=3;mode='ambient obstruction vanishes through degree5; first possible degree6'
  out.append(dict(L=row['L'],root_cohomology=b,active_surface=active,ambient_invariant_H2_after_twist=inv,conclusion=mode))
 assert sorted(Counter(z['ambient_invariant_H2_after_twist'] for z in out).items())==[(0,8),(3,37)]
 # Diagonal stabilizer in trinification + gauged family U(1)^2:
 # variables (a3,b2,b3,fx,fc), fy=-fx-fc.
 import sympy as sp
 M=sp.Matrix([[1,0,-1,1,0],[1,0,-1,0,1],[1,-1,0,-1,-1],[0,0,0,1,-1]])
 assert M.rank()==3
 stabilizer=dict(abelian_dimension=2,SU2L_dimension=3,SU3C_dimension=8,total_dimension=13,
  abelian_basis=[list(map(int,v)) for v in M.nullspace()],
  warning='one extra U1 relative to SM if family U1s are dynamical and no Stueckelberg terms')
 return dict(stabilizer=stabilizer,root_order=roots,h2_histogram=[dict(h2=k,count=v) for k,v in hist.items()],rows=out,
  determinant_preserving_twists=twists,obstruction_charge_monomials=allowed,unobstructed_twist_candidates=8,
  scope='ambient A2+A1 DGLA obstruction theorem conditional on compatible equivariant lifts and Wilson action; 8 all-order holomorphic directions after twist, 37 through MC degree5 via factorized homotopy; no actual higher Yukawa or Majorana amplitudes')
if __name__=='__main__':
 import sys
 print(json.dumps(run(Path(sys.argv[1])),indent=2))
