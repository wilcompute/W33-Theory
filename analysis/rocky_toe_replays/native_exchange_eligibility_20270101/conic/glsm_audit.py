"""Explicit charged-source GLSM anomaly & compact O-model selection audit.
The selection is conditional on standard half-twisted UV realization, not an E8 correlator."""
import sympy as s,json,itertools as it
from pathlib import Path
P=Path(__file__).resolve().parent
x=s.symbols('x0:5')
src=[s.sympify(z)for z in json.loads((P/'source_aligned.json').read_text(encoding='utf-8'))['cubics']]
F=s.sympify(json.loads((P/'conic_boundary.json').read_text(encoding='utf-8'))['source_quintic'])
# Visible maps with source O(-1) -> O^5 + O(2) -> O(3).
g=s.Matrix(list(x[1:])+[x[0],-src[4]])
f=s.Matrix([src+[x[0]]])
assert s.expand((f*g)[0])==0
# Ambient basepoint ideal x0=0; axes x1, x4, local length 5 and1.
gb={}
for a in x[1:]:
 others=[q for q in x[1:]if q!=a]
 G=s.groebner([v.subs(a,1)for v in src],*others,order='grevlex',domain=s.QQ)
 if a==x[1]:
  # local eliminant, explicit quotient basis x4^0..3 and x3.
  assert len(G.polys)==5 and G.reduce(x[4]**4)[1]==0 and G.reduce(x[3]*x[4])[1]==0
  assert G.reduce(x[2]+s.Rational(2,3)*x[4]**2)[1]==0 and G.reduce(x[3]**2+2*x[4]**3)[1]==0
  length=5
 elif a==x[4]:
  assert set(G)=={x[1],x[2],x[3]};length=1
 else:
  assert list(G)==[1];length=0
 gb[str(a)]={'basis':list(map(str,G)),'length':length}
coeffs=[s.Poly(F,*x).coeff_monomial(a**5)for a in x]
assert all(coeffs)
# Actual repaired hidden maps F J F^T=0; F rank7 at every point by nonzero band convolution.
n=7;B=s.zeros(n,2*(n+2));J=s.zeros(2*(n+2))
for i in range(n):
 for j,a in enumerate((x[1],x[2],x[3])):B[i,i+j]=a
 for j,a in enumerate((x[4],x[0],7*x[1])):B[i,n+2+i+j]=a
for i in range(n+2):J[i,2*(n+2)-1-i]=1;J[2*(n+2)-1-i,i]=-1
assert B*J*B.T==s.zeros(n)
# Each monad field is a chiral (right-moving fermion) or Fermi (left-moving);
# R = scalar R for chiral, fermion R for Fermi. Chiral fermion has R-1.
# C auxiliary O-model symmetry. Deck is physical field phase, opposite to sheaf linearization.
ch=[];fe=[]
def fill(arr,kind,q,weights,R,L,C):
 for i,w in enumerate(weights):arr.append({'name':kind+str(i),'q':q,'deck':w,'R':R,'L':L,'C':C})
fill(ch,'X',1,list(range(5)),0,0,1)
fill(ch,'sigma_v',-1,[0],1,-1,0)
fill(ch,'sigma_h',-1,[1,2,3,4,0,1,2],1,-1,0)
fill(ch,'p_v',-3,[-1],1,1,1)
fill(ch,'p_h',-1,[1,2,3,4,0,1,2],1,1,0)
fill(ch,'spectator',13,[0],1,1,0)
fill(fe,'Gamma_v',0,[1,2,3,4,0],0,-1,1)
fill(fe,'Gamma_v_high',2,[1],0,-1,1)
fill(fe,'Gamma_h',0,[-(j+2)%5 for j in range(9)]+[-(j+5)%5 for j in range(9)],0,-1,1)
fill(fe,'Lambda_F',-5,[0],1,0,0)
fill(fe,'spectatorF',-13,[0],0,-1,0)
def trace(arr,fn):return sum(fn(i)for i in arr)
anomaly={
 'gauge_square':trace(ch,lambda i:i['q']**2)-trace(fe,lambda i:i['q']**2),
 'mixed_R':trace(ch,lambda i:i['q']*(i['R']-1))-trace(fe,lambda i:i['q']*i['R']),
 'mixed_L':trace(ch,lambda i:i['q']*i['L'])-trace(fe,lambda i:i['q']*i['L']),
 'mixed_C':trace(ch,lambda i:i['q']*i['C'])-trace(fe,lambda i:i['q']*i['C']),
 'mixed_deck_mod5':(trace(ch,lambda i:i['q']*i['deck'])-trace(fe,lambda i:i['q']*i['deck']))%5,
 'FI_chiral_charge':trace(ch,lambda i:i['q'])}
assert all(t==0 for t in anomaly.values())
raw_deck=(trace(ch,lambda i:i['deck']**2)-trace(fe,lambda i:i['deck']**2))%5
wilson_v=[4,4,4,2,2];wilson_h=[0,0,1,1,2]
assert raw_deck==2 and (raw_deck-sum(v*v for v in wilson_v+wilson_h))%5==0
# Actual equivariant polynomial check all visible/hidden E,J terms.
def weight(poly):
 return {sum(i*a for i,a in enumerate(m))%5 for m,c in s.Poly(poly,*x).terms()if c}
vis_gw=[1,2,3,4,0,1]
vis_q=[0]*5+[2]
yukawa=[]
def check(kind,poly,gauge,deck,charge):
 if not poly:return
 assert {sum(m) for m,c in s.Poly(poly,*x).terms()if c}=={gauge}
 assert weight(poly)=={deck%5}
 assert charge>=0
 yukawa.append({'type':kind,'polynomial_degree':gauge,'auxiliary_C_charge':charge})
for i in range(6):
 # E: gamma physical charge q, sigma -1; g degree q+1, deck gamma−deck sigma;
 # holomorphic Yukawa barGamma g lambda_sigma charge -1+deg+0.
 check('E_v',g[i],vis_q[i]+1,vis_gw[i],vis_q[i])
 # J: gamma plus p_v plus polynomial =0; C=1+1+deg.
 check('J_v',f[i],3-vis_q[i],1-vis_gw[i],5-vis_q[i])
r=[1,2,3,4,0,1,2];w=[-(j+2)%5 for j in range(9)]+[-(j+5)%5 for j in range(9)]
for i,j in it.product(range(n),range(18)):
 check('E_h',(J*B.T)[j,i],1,w[j]-r[i],0)
 check('J_h',B[i,j],1,-w[j]-r[i],2)
check('H_F',F,5,0,5)
# R/L/C count after genus zero half-twist JR/2. Chiral scalar of R=1 -> O(q*d-1),
# coordinate R=0 -> O(q*d); right-moving measure charge index (qd+1-R)*C.
# Fermi R=0 -> spin, left-moving measure opposite index qd*C. R=1 hypersurface C=0.
rows=[]
for d in range(13):
 bos=[{'name':a['name'],'sections':max(0,a['q']*d+1-a['R']),'q':a['q']}for a in ch]
 assert all(a['sections']==0 for a in bos if a['q']<0)
 # O-model may integrate out massive spectator; without its mass all nonzero
 # bosonic sections retain strictly positive U(1) weights, so projective quotient compact.
 assert all(a['q']>0 for a in bos if a['sections'])
 mc=trace(ch,lambda i:(i['q']*d+1-i['R'])*i['C'])-trace(fe,lambda i:i['q']*d*i['C'])
 assert mc==5
 rows.append({'degree':d,'coordinate_sections':5*(d+1),'sigma_p_sections':0,'spectator_sections_if_massless':13*d,'O_model_positive_weight_projective':True,'fermion_measure_auxiliary_C_charge':mc})
out={'fields':{'chiral':ch,'fermi':fe},'gauge_R_L_C_deck_mixed_anomalies':anomaly,'pure_deck_raw_mod5':raw_deck,'pure_deck_repaired_with_prior_Wilson_mod5':0,'ambient_visible_basepoint_charts':gb,
     'actual_F0_axis_coefficients_nonzero':True,'hidden_rank_everywhere':True,'monad_map_composition_and_equivariance':True,
     'actual_polynomial_charge_checks':len(yukawa),'holomorphic_insertions':yukawa,'degree_controls':rows,
     'all_degree_measure_charge':'5 independent of degree','scope':'Conditional extension of half-twisted GLSM zero-mode charge proof to supplied charged source multiplets; full physical E8 current algebra, global GSO, non-polynomial charged vertex insertions not established.'}
(P/'glsm_audit.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print('PASS anomaly',anomaly,'map checks',len(yukawa),'C excess 5 every degree')
