"""Projective flex geometry of actual invariant plane cubics; distinguishes
elliptic isomorphism from equivalence of plane embeddings over Fp."""
import json,numpy as np,sympy as sp
from pathlib import Path
P=Path(__file__).parent;p=10009
def count_flex(terms):
 x,y,z=sp.symbols('x y z');F=sum(c*sp.prod(a**j for a,j in zip((x,y,z),e)) for e,c in terms.items());H=sp.Poly(sp.hessian(F,(x,y,z)).det(),x,y,z,modulus=p);ht={e:int(c)%p for e,c in H.terms()}
 q=np.arange(p,dtype=np.int64);qpow=[np.ones(p,dtype=np.int64),q,q*q%p,q*q%p*q%p]
 def val(ts,Y,X=1):
  return sum((c*pow(Y,e[1],p)*pow(X,e[0],p)*qpow[e[2]] for e,c in ts.items()),np.zeros(p,dtype=np.int64))%p
 pts=[]
 for Y in range(p):
  a=val(terms,Y);b=val(ht,Y);pts.extend([[1,Y,int(z)] for z in np.flatnonzero((a==0)&(b==0))])
 a=val(terms,1,0);b=val(ht,1,0);pts.extend([[0,1,int(z)] for z in np.flatnonzero((a==0)&(b==0))])
 if terms.get((0,0,3),0)==ht.get((0,0,3),0)==0:pts.append([0,0,1])
 return ht,pts
def main():
 a=json.loads((P/'toe_20261215_canonical_plane_cubic_results.json').read_text())['rows'];rows=[]
 for r in a:
  t={tuple(v['exponents']):v['value'] for v in r['cubic_coefficients']};h,pts=count_flex(t)
  rows.append({'char':r['char'],'rational_flex_count':len(pts),'rational_flex_points':pts,'Hessian_terms':[{'exponent':e,'coefficient':c} for e,c in h.items()]})
  print('char',r['char'],'flex',len(pts),flush=True)
 return {'prime':p,'rows':rows,'scope':'actual plane cubic Hessian flexes over finite field. Branches with same j and point count as Fermat plus rational flex are projectively equivalent after selecting flex origin; zero rational flex rules out projective equivalence over base field.'}
if __name__=='__main__':(P/'toe_20261215_family_flex_geometry_results.json').write_text(json.dumps(main(),indent=2)+'\n')
