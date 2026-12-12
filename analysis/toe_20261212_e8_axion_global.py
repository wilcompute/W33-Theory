"""Global E8 torus character lattice for the trinification/family rescue.
Tetracode glue and minimal axion-charge normalization, compare scaled cases."""
from pathlib import Path
import json
from itertools import product
from collections import Counter
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form,smith_normal_form
def run(root):
 G=sp.diag(*([sp.Matrix([[2,-1],[-1,2]])]*4))
 # Scaled by 3. Trinification Q,L,R with family fundamental:
 # (1,-1,0,1), (0,1,-1,1), (-1,0,1,1).
 q=(1,-1,0,1);l=(0,1,-1,1)
 code={tuple((a*x+b*y)%3 for x,y in zip(q,l)) for a,b in product(range(3),repeat=2)}
 assert len(code)==9 and all(sum(x*y for x,y in zip(a,b))%3==0 for a,b in product(code,repeat=2))
 v=sp.Matrix([2,1]);glue=lambda c:sp.Matrix([c[i]*v[j] for i in range(4) for j in range(2)])
 M=hermite_normal_form((3*sp.eye(8)).row_join(sp.Matrix.hstack(*(glue(c) for c in code))))
 L=M/3;assert (L.T*G*L).det()==1 and all(x.q==1 for x in L.T*G*L)
 assert all((L.T*G*L)[i,i]%2==0 for i in range(8))
 inv=M.inv();mu=[sp.Matrix([2,1]),sp.Matrix([-1,1]),sp.Matrix([-1,-2])]
 zero=sp.zeros(2,1)
 def join(*v):return sp.Matrix.vstack(*v)
 def lw(a,b,f):return join(zero,mu[a],-mu[b],mu[f])
 def coor(v):
  z=inv*v;assert all(x.q==1 for x in z);return z
 def snf(rows):
  A=sp.Matrix.hstack(*rows).T;D=smith_normal_form(A,domain=sp.ZZ)
  return [abs(int(D[i,i])) for i in range(min(D.shape)) if D[i,i]]
 # H hypercharge vector in A2 simple root coords chosen by weight
 # contractions L3=R2=R3 and SU2L invariant. Solve exact.
 Y=join(zero,sp.Matrix([1,2]),sp.Matrix([4,2]),zero)
 # Check mu weights: L=[0,0,-3] for [1,2]? compute explicitly below
 Y=join(zero,sp.Matrix([1,2]),sp.Matrix([4,2]),zero)
 assert (mu[2].T*G[:2,:2]*sp.Matrix([1,2]))[0]==(mu[1].T*G[:2,:2]*sp.Matrix([4,2]))[0]==(mu[2].T*G[:2,:2]*sp.Matrix([4,2]))[0]
 data=json.loads((root/'data/explore_pass12900b_vectorlike_singlet_lifting.json').read_text(encoding='utf-8-sig'))['rows']
 out=[]
 for row in data:
  x=row['majorana_rescue_forced'][0]-1;c=row['third']-1;y=next(i-1 for i in row['pair_families'] if i-1!=x)
  H=[lw(2,2,x),lw(2,2,c),lw(2,1,y),join(zero,zero,zero,mu[x]-mu[c])]
  assert all((w.T*G*Y)[0]==0 for w in H)
  # minimal axion character = sum L_f mu_f, no arbitrary basis truncation.
  A=[join(zero,zero,zero,sum((row['L'][i][j]*mu[i] for i in range(3)),sp.zeros(2,1))) for j in range(6)]
  assert all((w.T*G*Y)[0]==0 for w in A)
  hs=list(map(coor,H));qs=list(map(coor,A))
  out.append(dict(L=row['L'],Higgs=snf(hs),flux=snf(qs),combined={str(k):snf(hs+[k*a for a in qs]) for k in (1,2,3,6)}))
 hist={str(k):[dict(smith=s,count=n) for s,n in Counter(tuple(r['combined'][str(k)]) for r in out).items()] for k in (1,2,3,6)}
 return dict(E8_lattice_basis=[[str(z) for z in L.row(i)] for i in range(8)],rows=out,combined_histograms=hist,
  scope='torus character lattice of simply connected E8, tetracode glue, specified Higgs weights and minimal flux-induced axion characters; actual string axion periods/normalization and disconnected nonabelian stabilizer still need derivation')
if __name__=='__main__':
 import sys
 print(json.dumps(run(Path(sys.argv[1])),indent=2))
