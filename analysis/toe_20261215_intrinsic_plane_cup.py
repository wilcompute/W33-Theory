"""Actual E12 x E12 x V/E12 cup via symmetric spectral multiplication.
Use adjugate pairing M^2≅O(C+2R)|C then connecting map and base Serre duality.
Calibrate all mixed x*y*z entries against independent prior Cech calculation."""
from toe_20261215_actual_flag_cubic import *
from math import prod
def main():
 prior=read('actual_flag_cubic');rows=[]
 for r,m,c,f,a,pc in zip(RUR,MAP,SPL,FL,AA,prior):
  ap=[[None]*4 for j in range(4)];av=np.array(a['matrix_coefficients'],dtype=np.int64)%p
  for k,(i,j) in enumerate(g['pairs']):ap[i][j]=ap[j][i]=dic(sum(int(t)*x for t,x in zip(av[10*k:10*k+10],g['xx']))%p,6)
  # retain all three patch lifts, not just chart0
  lifts=[]
  for al in alphas:
   co=[[add(*(mul(ap[i][j],z[j]) for j in range(4))) for i in range(4)] for z in al]
   beta=[lift([co[k][i] for k in range(3)]) for i in range(4)]
   for i in range(4):
    cor=dic(g['rightinv'](ev(5,2))@jet(beta[i][0])%p,5)
    beta[i]=[add(z,scale(cor,-1)) for z in beta[i]]
    assert not np.any(jet(beta[i][0]))
   bprod=[add(*(mul(bd[i],beta[i][j]) for i in range(4))) for j in range(3)]
   assert bprod[0]==bprod[1]==bprod[2]
   cor=solve(B,vec(bprod[0],8)[:,None])[:,0]
   for i in range(4):
    d=dic(K@cor[3*i:3*i+3]%p,5);beta[i]=[add(z,scale(d,-1)) for z in beta[i]]
   assert all(not add(*(mul(bd[i],beta[i][j]) for i in range(4))) for j in range(3))
   lifts.append(beta)
  allsec=[[[d,d,d] for d in s] for s in secs]+lifts
  R=U(sum(q*u**j for j,q in enumerate(m['R36'])));H=U(sum(q*u**j for j,q in enumerate(m['v_as_polynomial_u'])))
  F=P2(r['curve']);up=[U(1)];vp=[U(1)]
  for j in range(45):up.append((up[-1]*U(u)).rem(R));vp.append((vp[-1]*H).rem(R))
  def ep(P):
   y=U(0)
   for (i,j),q in P.terms():y=(y+q*up[i]*vp[j]).rem(R)
   return y
  def affine(d):return sp.Poly.from_dict({e[1:]:z for e,z in d.items()},u,v,modulus=p)
  AP=[[affine(z) for z in q] for q in ap]
  # exact 3x3 adjugate in chart where b0 is nonzero
  A3=[[AP[i][j] for j in range(1,4)] for i in range(1,4)]
  adj=[[None]*3 for _ in range(3)]
  for i,j in it.product(range(3),repeat=2):
   a0,a1=[k for k in range(3) if k!=j];b0,b1=[k for k in range(3) if k!=i]
   adj[i][j]=((-1)**(i+j))*(A3[a0][b0]*A3[a1][b1]-A3[a0][b1]*A3[a1][b0])
  A0=affine(bd[0]);det=sum((A3[0][j]*adj[j][0] for j in range(3)),sp.Poly(0,u,v,modulus=p))
  # actual quartic may differ by scalar from normalized det.
  detF=det.exquo(A0*A0);dscale=detF.LC()*pow(int(F.LC()),-1,p)%p
  assert detF==F*int(dscale)
  AA2=[[ep(x) for x in row] for row in adj];den=(ep(A0)**2).rem(R).invert(R)
  coords=np.array(pc['x_y_coordinates'])
  s=[]
  for i in range(3):
   for j in range(2):
    s.append([ep(affine(add(*(scale(q[k][0],int(t)) for q,t in zip(allsec,coords[i,:,j]))))) for k in range(1,4)])
  z=[]
  for i in range(3):
   x=np.zeros(36,int);x[i::3]=np.array(f['blocks'][i]['filtered_family_basis_x_y_z'])[:,2];z.append(x)
  # actual section multiplication along spectral curve; connecting to H1(2R)
  # and Serre pairing with z equals evaluation functional, up to fixed overall scale.
  Pairs={}
  for i,j in it.combinations_with_replacement(range(6),2):
   y=U(0)
   for k,l in it.product(range(3),repeat=2):y=(y+s[i][k]*AA2[k][l]*s[j][l]).rem(R)
   y=(y*den).rem(R);v0=np.array([int(y.nth(k))%p for k in range(36)],int)
   Pairs[i,j]=Pairs[j,i]=[int(v0@q%p) for q in z]
  old={(t['x_weight'],t['y_weight'],t['z_weight']):t['value'] for t in pc['mixed_flag_tensor']}
  ratios=set()
  for i,j,k in it.product(range(3),repeat=3):
   a0=Pairs[2*i,2*j+1][k];b0=old[i,j,k]
   assert bool(a0)==bool(b0),(r['char'],i,j,k,a0,b0)
   if a0:ratios.add((b0*pow(a0,-1,p))%p)
  assert len(ratios)==1,(r['char'],ratios)
  mscale=ratios.pop()
  for i,j,k in it.product(range(3),repeat=3):assert Pairs[2*i,2*j][k]==0
  YY=[{'y_weights':[i,j],'z_weight':k,'value':Pairs[2*i+1,2*j+1][k]*mscale%p} for i,j,k in it.product(range(3),repeat=3)]
  rows.append({'char':r['char'],'determinant_curve_scalar':int(dscale),'Cech_calibration_scalar':mscale,'mixed_xy_z_all_27_agree':True,'xxz_all_zero':True,'yyz_tensor':YY,'same_weight_yyz':[v['value'] for v in YY if v['y_weights'][0]==v['y_weights'][1]==v['z_weight']],'nonzero_yyz_count':sum(v['value']!=0 for v in YY)})
  print('PASS',r['char'],'scale',mscale,'yyz',rows[-1]['same_weight_yyz'],'nonzero',rows[-1]['nonzero_yyz_count'],flush=True)
 return {'prime':p,'rows':rows,'scope':'actual E12 x E12 x V/E12 spectral multiplication with independent mixed-cup calibration; fixed residue basis; xzz,yzz,zzz still unresolved'}
if __name__=='__main__':(P/'toe_20261215_intrinsic_plane_cup_results.json').write_text(json.dumps(main(),indent=2)+'\n')
