"""Higgs/Stueckelberg rank and integral charge lattices for all rescue candidates."""
from pathlib import Path
import json
from collections import Counter
from functools import reduce
from math import gcd
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
def run(root):
 rows=json.loads((root/'data/explore_pass12900b_vectorlike_singlet_lifting.json').read_text(encoding='utf-8-sig'))['rows']
 out=[]
 # Higgs constraints from prior rescue; a3,b2,b3,fx,fc
 H=sp.Matrix([[1,0,-1,1,0],[1,0,-1,0,1],[1,-1,0,-1,-1],[0,0,0,1,-1]])
 Y=sp.Matrix([1,1,1,0,0]);F=sp.Matrix([-1,-3,0,1,1])
 assert H*Y==H*F==sp.zeros(4,1)
 for row in rows:
  x=row['majorana_rescue_forced'][0]-1;c=row['third']-1;y=next(i-1 for i in row['pair_families'] if i-1!=x)
  X,C,L=map(sp.Matrix,[row['L'][x],row['L'][c],row['L'][y]])
  assert X+C+L==sp.zeros(6,1)
  K=sp.Matrix.hstack(X-L,C-L)
  # common Cartan trace/normalization factor not included
  assert K.rank()==2
  A=sp.zeros(6,3).row_join(K)
  assert A*Y==sp.zeros(6,1) and A*F==-3*L
  assert H.col_join(A).rank()==4 and H.col_join(A).nullspace()==[Y]
  sn=smith_normal_form(K,domain=sp.ZZ);ds=[abs(int(sn[i,i])) for i in range(2)]
  g=reduce(gcd,map(int,L));assert g>0
  out.append(dict(families=[x+1,c+1,y+1],L=row['L'],flux_rank=2,combined_rank=4,smith=ds,
   extra_U1_axion_charge=list(map(int,A*F)),primitive_coordinate_gcd=3*g,
   charge_norm_squared=int((A*F).dot(A*F))))
 return dict(rows=out,smith_histogram=[dict(diagonal=k,count=v) for k,v in Counter(tuple(x['smith']) for x in out).items()],
  charge_gcd_histogram=dict(Counter(x['primitive_coordinate_gcd'] for x in out)),
  scope='tree-level model-dependent axion charge rank in given six divisor coordinates; metric positive; no numerical physical mass, discrete remnant or universal axion normalization asserted')
if __name__=='__main__':
 import sys
 print(json.dumps(run(Path(sys.argv[1])),indent=2))
