"""Basic E8 characteristic-class transgression and global connected SM group.
Assumes free C3 quotient, standard unit heterotic B-field gerbe, specified VEVs."""
from pathlib import Path
from itertools import product,combinations
from math import gcd
from collections import Counter
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form,smith_normal_form
import numpy as np
import json,contextlib,io
from toe_20261212_vogel_ladder import root_system
from toe_20261212_e8_axion_global import run as old
def run(root):
 # Basic characteristic class of simply connected E8 restricts to q(x)=<x,x>/2.
 # Adj trace normalization follows from sum alpha tensor alpha =60 G.
 G,_,R=root_system(8,'E')
 assert np.array_equal(G@R.T@R@G,60*G)
 for i in range(8):
  for j in range(8):
   a,b=np.eye(8,dtype=int)[[i,j]]
   q=lambda v:int(v@G@v)//2
   assert q(a+b)-q(a)-q(b)==int(a@G@b)
 # Verify primitive integral invariant Picard basis actually used in all 45.
 f=root/'analysis/explore_pass12882a_balanced_tianyau_bundles.py'
 ns={'__file__':str(f),'__name__':'audit'}
 with contextlib.redirect_stdout(io.StringIO()):
  exec(f.read_text(encoding='utf-8-sig').split('# ampleness on a surface')[0],ns)
 surf=[]
 for k in ('X','Y'):
  S=ns[k];K=sp.Matrix(S['K']);M=sp.Matrix(S['M']);Q=sp.Matrix(ns['Q'])
  assert M**3==sp.eye(7) and M.T*Q*M==Q and M*K==K
  assert (M-sp.eye(7)).rank()==4 and K.rank()==3
  g=gcd(*(abs(int(K[list(c),:].det())) for c in combinations(range(7),3)))
  assert g==1
  D=smith_normal_form(M-sp.eye(7),domain=sp.ZZ)
  assert sorted(abs(int(D[i,i])) for i in range(7))==[0,0,0,1,1,1,1]
  surf.append(dict(surface=k,primitive_minor_gcd=g,coinvariant_smith=list(map(int,D.diagonal())),invariant_basis=K.tolist()))
 # Cartan-Leray cohomology H2: H^2(C3,Z)=Z3, H^3(C3,Z)=0,
 # H^1(cover,Z)=0, so H2(Y) free part identified with invariant Picard.
 # H^2(Y,Z) has Z3 torsion, not an index-three change to free axion lattice.
 out=old(root)
 assert all(x['combined']['1']==[1,1,1,1] for x in out['rows'])
 # Reconstruct global torus cocharacter lattice in simple-root coordinates.
 A=sp.diag(*([sp.Matrix([[2,-1],[-1,2]])]*4))
 E=sp.Matrix([[sp.Rational(t) for t in row] for row in out['E8_lattice_basis']])
 assert E.det() in (-sp.Rational(1,9),sp.Rational(1,9))
 EInv=E.inv();J=E.T*A*E;assert J.det()==1
 # cochars obey family zero, right=(2*y,y) and left=(x,y).
 C=sp.Matrix([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1],[0,0,0,2],[0,0,0,1],[0,0,0,0],[0,0,0,0]])
 g=sp.Matrix([2,1,2,1])/3
 for v in list(C.columnspace())+[C*g]:assert all(x.q==1 for x in EInv*v)
 # all cochars in K recovered from exact tetracode condition: family
 # coset zero => color,left,right have equal code symbol a.
 # cochar lattice in four coordinates = Z4 + Z*g.
 M=hermite_normal_form((3*sp.eye(4)).row_join((3*g).applyfunc(int)))/3
 assert M.det() in (-sp.Rational(1,3),sp.Rational(1,3))
 assert gcd(*(abs(int((EInv*C*M)[list(ix),:].det())) for ix in combinations(range(8),4)))==1
 # root coroots SU3C (first2), SU2L (third); primitive central Y=(0,0,1,2).
 y=sp.Matrix([0,0,1,2]);assert (C*y).T*A*C[:,:3]==sp.zeros(1,3)
 assert all((M.inv()*y)[i].q==1 for i in range(4))
 yy=M.inv()*y;assert gcd(*map(int,yy))==1
 cor=sp.eye(4);cor[:,3]=y
 S=smith_normal_form(M.inv()*cor,domain=sp.ZZ)
 assert sorted(abs(int(S[i,i])) for i in range(4))==[1,1,1,6]
 assert next(k for k in range(1,7) if all(v.q==1 for v in cor.inv()*g*k))==6
 # verify same kernel for all 45 in actual primitive lattice using charge pairing.
 mu=[sp.Matrix([2,1])/3,sp.Matrix([-1,1])/3,sp.Matrix([-1,-2])/3];z=sp.zeros(2,1)
 join=sp.Matrix.vstack
 dat=json.loads((root/'data/explore_pass12900b_vectorlike_singlet_lifting.json').read_text(encoding='utf-8-sig'))['rows']
 for r in dat:
  x=r['majorana_rescue_forced'][0]-1;c=r['third']-1;y0=next(i-1 for i in r['pair_families'] if i-1!=x)
  H=[join(z,mu[2],-mu[2],mu[x]),join(z,mu[2],-mu[2],mu[c]),join(z,mu[2],-mu[1],mu[y0]),join(z,z,z,mu[x]-mu[c])]
  F=[join(z,z,z,sum((r['L'][i][j]*mu[i] for i in range(3)),z)) for j in range(6)]
  Q=sp.Matrix.hstack(*(H+F)).T*A*E
  assert Q.rank()==4 and all(t.q==1 for t in Q)
  assert Q*(EInv*C*M)==sp.zeros(Q.rows,4)
  # Smith all ones means torus kernel connected; actual mixed-class transgression
  # normalizes model-dependent axion free charge at level one, not 1/30 trace alone.
  S0=smith_normal_form(Q,domain=sp.ZZ)
  assert sorted(abs(int(S0[i,i])) for i in range(8))==[0]*4+[1]*4
 return dict(primitive_surface_bases=surf,free_axion_rank=6,H2_cohomology_torsion='Z3',
  mixed_basic_class='q(x+y)-q(x)-q(y)=<x,y>',adjoint_trace_factor=60,
  checked_candidates=len(dat),global_cocharacter_basis=[[str(x) for x in row] for row in (C*M).tolist()],
  direct_product_index=6,central_glue_order=6,connected_group='(SU3 x SU2 x U1)/Z6',
  scope='conditional level-one heterotic B-field differential-character transgression on free lattice; connected gauge group assuming stated Wilson centralizer and VEV pattern; torsion gerbe, universal axion/hidden gauge sectors and full stability/Yukawas not evaluated')
if __name__=='__main__':
 import sys
 print(json.dumps(run(Path(sys.argv[1])),indent=2,default=int))
