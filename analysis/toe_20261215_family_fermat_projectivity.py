"""Explicit projective transformations from Fermat cubic to actual family
plane curves with nine rational flexes, over F10009."""
import itertools as it,json,numpy as np,sympy as sp
from pathlib import Path
from toe_20261215_spectral_operator_completion import inv
from toe_20261215_spectral_channel_bridge import rr,p
P=Path(__file__).parent
def norm(v):
 a=next(int(x)%p for x in v if x%p);return tuple(map(int,np.array(v,dtype=np.int64)*pow(a,-1,p)%p))
def frame(pts):
 A=np.array(pts[:3],dtype=int).T
 if len(rr(A)[1])!=3:return None
 q=inv(A)@np.array(pts[3])%p
 if not np.all(q):return None
 return A*q[None,:]%p
def main():
 F=json.loads((P/'toe_20261215_family_flex_geometry_results.json').read_text())['rows'];C=json.loads((P/'toe_20261215_canonical_plane_cubic_results.json').read_text())['rows']
 # Fermat flexes = one zero, other coordinates have cube ratio -1.
 roots=[i for i in range(p) if pow(i,3,p)==p-1];pts=[]
 for i in range(3):
  j,k=[a for a in range(3) if a!=i]
  for a in roots:
   t=[0]*3;t[j]=1;t[k]=a;pts.append(norm(t))
 src=next((q for q in it.permutations(pts,4) if frame(q) is not None));S=inv(frame(src));x,y,z=sp.symbols('x y z');X=[x,y,z];Fermat=sp.Poly(x**3+y**3+z**3,x,y,z,modulus=p);out=[]
 for r,c in zip(F,C):
  if len(r['rational_flex_points'])!=9:
   out.append({'char':r['char'],'projective_equivalence':False,'reason':'nonmatching rational flex point count'});continue
  t=list(map(tuple,r['rational_flex_points']));Tset=set(t);tested=0
  for q in it.permutations(t,4):
   B=frame(q)
   if B is None:continue
   M=B@S%p;tested+=1
   if {norm(M@np.array(v)%p) for v in pts}!=Tset:continue
   forms=[sum(int(a)*b for a,b in zip(row,X)) for row in M]
   curve=sp.Poly(sum(q['value']*sp.prod(a**j for a,j in zip(forms,q['exponents'])) for q in c['cubic_coefficients']),x,y,z,modulus=p)
   k=int(curve.coeff_monomial(x**3))%p
   if k and curve==Fermat*k:break
  else:raise AssertionError('no projective map')
  out.append({'char':r['char'],'projective_equivalence':True,'matrix_from_Fermat_to_family':M.tolist(),'scalar':k,'frames_tested':tested})
  print('char',r['char'],'matrix',M.tolist(),'scalar',k,flush=True)
 return {'prime':p,'Fermat_rational_flex_points':pts,'rows':out,'scope':'direct polynomial substitution proves exact Fp-projective equivalence of genuine intrinsic invariant plane cubics for branches1/2 to Fermat; branch0 not equivalent over Fp. No characteristic-zero lift certified.'}
if __name__=='__main__':(P/'toe_20261215_family_fermat_projectivity_results.json').write_text(json.dumps(main(),indent=2)+'\n')
