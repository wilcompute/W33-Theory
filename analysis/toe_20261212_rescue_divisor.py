"""Inactive-surface fixed divisor geometry for rescue Massey products."""
from pathlib import Path
import json,io,contextlib
from collections import Counter
import numpy as np
def run(root):
 ns={'__file__':str(root/'analysis/explore_pass12893d_vectorlike_box4.py'),'__name__':'audit'}
 with contextlib.redirect_stdout(io.StringIO()):
  exec(Path(ns['__file__']).read_text(encoding='utf-8-sig').split('curves = []')[0],ns)
 X,Y,Q,sh=[ns[k] for k in ('X','Y','Q','surf_h')]
 data=json.loads((root/'data/explore_pass12900b_vectorlike_singlet_lifting.json').read_text(encoding='utf-8-sig'))['rows']
 cert=json.loads((root/'data/toe_20261212_ambient_rescue_results.json').read_text(encoding='utf-8-sig'))['rows']
 out=[]
 for row,z in zip(data,cert):
  x=row['majorana_rescue_forced'][0]-1
  k=1-z['active_surface'];S=(X,Y)[k];D=-np.rint(S['K']@np.array(row['L'][x][3*k:3*k+3])).astype(int)
  lines=S['line_cls'];Z=D.copy();counts=Counter()
  for _ in range(100):
   if not Z.any():break
   a=next(i for i,l in enumerate(lines) if Z@Q@l<0)
   Z-=lines[a];counts[a]+=1
  assert not Z.any()
  ix=sorted(counts);G=np.array([lines[i] for i in ix])@Q@np.array([lines[i] for i in ix]).T
  assert len(ix)==3 and list(counts.values())==[1,1,1] and np.array_equal(G,-np.eye(3))
  # Local functions at blowdown points lift all jets on mE, m=1,2.
  # h0(O_mD)=3*m*(m+1)/2; negative-divisor H1 = jets mod constants.
  for m in (1,2):
   h=sh(-m*D,S);assert h.tolist()==[0,3*m*(m+1)//2-1,0]
   assert sh(m*D,S)[0]==1
  exponents=[];obstructions=[];tangent=[]
  c=row['third']-1;y=next(i-1 for i in row['pair_families'] if i-1!=x)
  L=np.array(row['L'])[[x,c,y]]
  for v,(_,hs) in z['root_cohomology']:
   dv=np.array(v)@L
   inactive=np.rint(S['K']@dv[3*k:3*k+3]).astype(int)
   m=next(m for m in range(-2,3) if np.array_equal(inactive,m*D))
   exponents.append(m)
   a,b=hs[1-k],hs[k]
   # restricted inactive DGA: H0 unchanged, H1 of positive D removed,
   # H1 of nonpositive D unchanged, no H2. Kunneth over C.
   h0=int(m>=0);h1=3*(-m)*(-m+1)//2-1 if m<0 else 0
   assert h0==b[0] and (m>0 or h1==b[1]) and b[2]==0
   obstructions.append(a[2]*h0+a[1]*h1)
   tangent.append(a[1]*h0+a[0]*h1)
   # desired directions x+, x-, c+, S, y+, y-
   if tuple(v) in [(1,0,0),(-1,0,0),(0,1,0),(1,-1,0),(0,0,1),(0,0,-1)]:
    assert tangent[-1]==a[1]*b[0]+a[0]*b[1]
  assert sum(obstructions) in (0,1) and sum(obstructions)==(1 if z['ambient_invariant_H2_after_twist']==0 else 0)
  out.append(dict(L=row['L'],inactive_surface=k,components=ix,multiplicities=[counts[i] for i in ix],
    intersection=G.astype(int).tolist(),D_square=int(D@Q@D),cohom_2D=list(map(int,sh(2*D,S))),cohom_minus2D=list(map(int,sh(-2*D,S))),
    root_exponents=exponents,restricted_H2_dimensions=obstructions,restricted_H1_dimensions=tangent,
    formal_unobstructed_after_compatible_twist=True))
 return dict(rows=out,component_types=[dict(type=k,count=v) for k,v in Counter(tuple(z['multiplicities']) for z in out).items()],
  all_disjoint=all(np.array_equal(np.array(z['intersection']),-np.eye(len(z['components']))) for z in out),
  restricted_obstruction_histogram=dict(Counter(sum(z['restricted_H2_dimensions']) for z in out)),
  scope='fixed divisor and restricted Dolbeault cohomology census. Formal all-order MC construction uses cutoff sub-DGA proof in report; analytic arcs via Artin approximation conditional on compatible equivariance and analytic Kuranishi germ; no fixed-coordinate higher coefficients')
if __name__=='__main__':
 import sys
 print(json.dumps(run(Path(sys.argv[1])),indent=2))
