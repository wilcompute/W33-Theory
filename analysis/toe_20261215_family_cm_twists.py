"""Arithmetic of actual invariant family cubic curves over F10009.
Compare six j=0 twist classes and determinant spectral branches."""
import json,numpy as np,sympy as sp
from pathlib import Path
P=Path(__file__).parent;p=10009
def main():
 a=json.loads((P/'toe_20261215_canonical_plane_cubic_results.json').read_text())['rows']
 g=int(sp.primitive_root(p));q=np.arange(p,dtype=np.int64);q3=q*q%p*q%p
 chi=np.full(p,-1,dtype=int);chi[q*q%p]=1;chi[0]=0
 twists=[]
 for j in range(6):
  b=pow(g,j,p);n=p+1+int(chi[(q3+b)%p].sum());twists.append({'twist_class':j,'B':b,'point_count':n,'trace':p+1-n})
 assert len({r['trace'] for r in twists})==6
 F=0
 for y in range(p):F+=int(np.count_nonzero((1+int(q3[y])+q3)%p==0))
 F+=int(np.count_nonzero((1+q3)%p==0))
 rows=[]
 for r in a:
  match=[t for t in twists if t['point_count']==r['rational_points']];assert len(match)==1 and r['j_invariant']==0
  t=match[0];trace=t['trace']; # CM trace satisfies 4p=t²+3v²
  v=int(round(((4*p-trace**2)/3)**.5));assert trace**2+3*v*v==4*p
  rows.append({'char':r['char'],'point_count':r['rational_points'],'trace':trace,'sextic_twist_class':t['twist_class'],'B':t['B'],'CM_trace_integer_v':v})
 return {'prime':p,'primitive_root':g,'j0_twist_classes':twists,'Fermat_plane_cubic_point_count':F,'Fermat_twist':[t for t in twists if t['point_count']==F],'family_curves':rows,'scope':'arithmetic of finite-field intrinsic cubic invariants; genus-one curve over finite field has rational point, j=0 curves fall into six classes, matched by distinct traces. Not characteristic-zero modulus or observed physics'}
if __name__=='__main__':print(json.dumps(main(),indent=2))
