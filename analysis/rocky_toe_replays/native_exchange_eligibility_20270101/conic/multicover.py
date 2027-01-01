"""Degree-d multiple-cover determinant factorization on the actual two rigid branches."""
from conic import *
P=Path(__file__).resolve().parent
data=json.loads((P/'conic_boundary.json').read_text(encoding='utf-8'))
U,V,W=[list(map(int,row))for row in s.Matrix(data['plane_frame']).T.tolist()[:3]]
def visible(d,U,V):
 sub=dict(zip(x,[a+b*z**d for a,b in zip(U,V)]))
 ff=[s.expand(a.subs(sub,simultaneous=True))for a in src]+[sub[x[0]]]
 gg=[sub[xx]for xx in x[1:]]+[sub[x[0]],-ff[4]]
 cols=[s.expand(sub[x[0]]*z**j)for j in range(2*d)]
 for h in range(1,d+1):
  c=s.expand(sum(fi*pos(gi,h)for fi,gi in zip(ff,gg)))
  assert s.Poly(c,z).degree()<=3*d-1
  cols.append(c)
 return s.Matrix(3*d,3*d,lambda i,j:s.Poly(cols[j],z).nth(i))
def hidden(d,U,V):
 sub=dict(zip(x,[a+b*z**d for a,b in zip(U,V)]))
 f=F.subs(sub,simultaneous=True);g=G.subs(sub,simultaneous=True)
 cols=[]
 for j in range(n):
  for h in range(1,d+1):
   vv=f*s.Matrix([pos(poly,h)for poly in g[:,j]])
   vv=list(map(s.expand,vv))
   assert all(s.Poly(q,z).degree()<=d-1 for q in vv)
   cols.append([s.Poly(q,z).nth(k)for q in vv for k in range(d)])
 return s.Matrix(n*d,n*d,lambda i,j:cols[j][i])
def perm_sign(a):return (-1)**sum(i>j for k,i in enumerate(a)for j in a[k+1:])
rows=[]
for a,b in [(U,V),(V,W)]:
 vdet,hdet,HH=line_dets(a,b);VV=visible(1,a,b)
 assert vdet==VV.det()!=0 and hdet==HH.det()!=0
 for d in range(1,9):
  vm=visible(d,a,b);hm=hidden(d,a,b)
  rv=[k+j*d for k in range(d)for j in range(3)]
  cv=[v for k in range(d)for v in (k,k+d,3*d-1-k)]
  rh=[j*d+k for k in range(d)for j in range(n)]
  ch=[j*d+d-1-k for k in range(d)for j in range(n)]
  assert vm.extract(rv,cv)==s.diag(*([VV]*d))
  assert hm.extract(rh,ch)==s.diag(*([HH]*d))
  # Verify full determinants independently for up to d=3 on each branch.
  sv=perm_sign(rv)*perm_sign(cv);sh=perm_sign(rh)*perm_sign(ch)
  if d<=3:
   assert vm.det(method='domain-ge')==sv*vdet**d
   assert hm.det(method='domain-ge')==sh*hdet**d
  rows.append({'line':[a,b],'degree':d,'visible_matrix':[3*d,3*d],'hidden_matrix':[n*d,n*d],
               'visible_sign':sv,'hidden_sign':sh,'visible_det':str(sv*vdet**d),'hidden_det':str(sh*hdet**d),
               'exact_block_factorization':True,'ordinary_normal_H1':2*(d-1),'tangent_spin_H0':2*d,'tangent_spin_H1':2*d})
  print('line',a[0],b[0],'degree',d,flush=True)
# Established local-CY *Gromov-Witten* comparator, not a heterotic amplitude.
# Equivariant weights set lambda=1; one edge degree d, balanced O(-1) lifts.
from fractions import Fraction
import math
loc=[]
for d in range(1,9):
 ob=math.prod(Fraction(k,d)*Fraction(k-d,d)for k in range(1,d))
 tv=math.prod(Fraction(d-k,d)for k in range(2*d+1)if k not in [d-1,d,d+1])
 ratio=ob/tv/Fraction(d)
 assert ratio==Fraction(1,d**3)
 loc.append({'degree':d,'obstruction_euler_weights_product':str(ob),'tangent_euler_weights_product':str(tv),'deck_automorphism_order':d,'one_edge_fixed_map_contribution':str(ratio)})
out={'cover_controls':rows,'local_CY_GW_comparator':loc,'degree_two_other_fixed_graphs_zero':'two degree-one components: H1 normal on the node equals fiber O(-1)^2, one balanced equivariant weight vanishes at either fixed point','all_degree_identity':'Each residue class mod d in binary monomial basis gives the degree-one block; source and target dimensions 3d and 7d. Native gauge determinants nonzero for every d on these actual rigid lines. Tangent spin cohomology has 2d persistent modes each degree; normal obstruction dimension 2(d-1).','physical_measure_unknown':True}
(P/'multicover.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
