"""Construct actual second-arrow spectral sections using original blowdown jet
representatives and polynomial lifting, over a good finite prime. The section
is represented by a polynomial vector p away from exceptional curves.
"""
import runpy,sys,json,numpy as np,sympy as sp
from pathlib import Path
P=Path(__file__).parent
p=int(sys.argv[1]) if len(sys.argv)>1 else 10009
sys.argv=[sys.argv[0],str(p)]
g=runpy.run_path(str(P/'toe_20261211_tianyau_yoneda_blowdown_jet_pencils.py'))
# Use exact a's (in x-coordinate quadratic basis) from spectral curve cert.
data=json.loads((P/'toe_20261215_tianyau_spectral_curve_results.json').read_text())['rows']
A=g['A'];afree=g['afree'];AS=g['AS'];BS=g['BS'];T=g['T'];VB=g['VB'];J=g['J'];R12=g['R12'];PB=g['PB'];B15=g['B15'];K12=g['K12'];pairs=g['pairs'];rr=g['rr'];null=g['null'];inv=g['inv']
xpol=g['xpol'];mons=g['mons'];poly_mul=g['poly_mul'];E15=g['E15'];xx=g['xx']
x=sp.symbols('x0:4');u=sp.symbols('u0:3')
def pol(v,d):
 return sp.Poly.from_dict({e:int(c)%p for e,c in zip(mons(d),v) if c},u,modulus=p)
def main():
 out=[]
 for r in data:
  i=r['char'];a=np.array(r['matrix_coefficients'],dtype=np.int64)%p
  ac=a[afree];assert np.array_equal(A@ac%p,a)
  assert not any(ac[j] for j in range(24) if j not in AS[i])
  tensor=np.einsum('a,atb->tb',ac,T)%p
  # All 3 characters in b; choose compatible equal-character branch.
  V=tensor@BS[i]%p;K,_=null(V);assert K.shape[1]>=6
  br=K@np.arange(1,K.shape[1]+1)%p
  bc=BS[i]@br%p;assert np.any(bc) and not np.any(tensor@bc%p)
  jet=(VB@bc%p).reshape(4,36)
  U=np.zeros((4,90),dtype=np.int64)
  for q,(j,k) in enumerate(pairs):
   Z=sum(int(c)*v for c,v in zip(a[q*10:q*10+10],J))%p
   U[j]=(U[j]+Z@jet[k])%p
   if j!=k:U[k]=(U[k]+Z@jet[j])%p
  v=np.array([R12@q%p for q in U]);h=sum(Q@z for Q,z in zip(PB,v))%p
  assert not np.any(E15@h%p)
  piv=rr(B15.T)[1];assert len(piv)==4
  c=inv(B15[piv])@h[piv]%p;assert np.array_equal(B15@c%p,h)
  v=(v-c[:,None]*K12[:,0])%p
  assert not np.any(sum(Q@z for Q,z in zip(PB,v))%p)
  # Actual polynomial vector in ker b; its image modulo A along smooth
  # spectral curve is a nonzero section (zero iff lifted vector belongs
  # to image a generically). Check via 3x3 minors in patch x0!=0.
  aP=[[None]*4 for j in range(4)]
  for q,(j,k) in enumerate(pairs):
   aP[j][k]=aP[k][j]=pol(sum(int(c)*w for c,w in zip(a[q*10:q*10+10],xx))%p,6)
  Q=sp.Poly(sp.sympify(r['quartic']),*x,modulus=p)
  xP=[pol(w,3) for w in xpol];curve=sp.Poly(0,*u,modulus=p)
  for e,c in Q.terms():
   z=sp.Poly(int(c),*u,modulus=p)
   for j,n in enumerate(e):z*=xP[j]**n
   curve+=z
  qv=[pol(z,12) for z in v];minor=[]
  for j in range(1,4):
   # replace column j in 3x3 submatrix by vector. Cramer's adjugate numerator.
   H=[[qv[a] if b==j else aP[a][b] for b in range(1,4)] for a in range(1,4)]
   a0,a1,a2=H[0];b0,b1,b2=H[1];c0,c1,c2=H[2]
   minor.append(a0*(b1*c2-b2*c1)-a1*(b0*c2-b2*c0)+a2*(b0*c1-b1*c0))
  assert any(not z.rem(curve).is_zero for z in minor)
  # Evaluate on actual curve's rational points in affine chart u0=1;
  # scan modest prime only. Rational zero points are NOT full divisor.
  pts=[];zero=[]
  if p<=101:
   for a0,a1 in __import__('itertools').product(range(p),repeat=2):
    Pnt={u[0]:1,u[1]:a0,u[2]:a1}
    def ev(f):return int(f.eval(Pnt).as_expr() if hasattr(f.eval(Pnt),'as_expr') else f.eval(Pnt))%p
    if ev(curve)==0 and ev(xP[0])!=0:
     pts.append([a0,a1])
     if all(ev(z)==0 for z in minor):zero.append([a0,a1])
  out.append({'char':i,'b_kernel_dim':K.shape[1],'b_coordinates':bc.tolist(),'b_jet_representative':jet.tolist(),'section_polynomial_coefficients_degree12':v.tolist(),'nonzero_minor_mod_curve':True,'rational_chart_points_sampled':len(pts),'rational_chart_section_zeros':zero})
 return {'prime':p,'rows':out,'scope':'actual compatible second-arrow sections over finite field; reps ordered by prior monomial basis; no full divisor ideal or actual higher cubic'}
if __name__=='__main__':
 ans=main();(P/f'toe_20261215_tianyau_second_arrow_sections_p{p}_results.json').write_text(json.dumps(ans,indent=2)+'\n');print('PASS actual second arrow spectral sections',flush=True)
