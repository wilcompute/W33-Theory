"""Spin compactification and tangent-spin sheaf test on the certified native conic path."""
from conic import *
from pathlib import Path
P=Path(__file__).resolve().parent
t=s.Symbol('t')
data=json.loads((P/'conic_boundary.json').read_text(encoding='utf-8'))
# B_k sends regular spinor H0 basis to ordinary binary coefficient basis.
def bk(k):return s.diag(*([1]*k+[t**(2*j+1)for j in range(k)]))
def spin_controls(U,V,W):
 sub=conv(U,V,W,'rank2')
 M=visible_mat(sub);N=hidden_mat(sub)
 rawM=s.Poly(M.det(method='domain-ge'),e)
 rawN=s.Poly(N.det(method='domain-ge'),e)
 # Change source connecting lift by a regular middle coboundary in the generic frame.
 f5=s.Poly(src[4].subs(sub,simultaneous=True),z)
 M[:,5]+=sum((f5.nth(k+2)*M[:,k]for k in range(4)),s.zeros(6,1))
 norms=(bk(3).inv()*M.subs(e,t*t)*s.diag(1,1,t,t**3,1,1/t)).applyfunc(s.cancel)
 order=[2*i for i in range(n)]+[2*i+1 for i in range(n)]
 ranks=N.extract(order,order)
 norms2=(s.diag(*([1]*n+[1/t]*n))*ranks.subs(e,t*t)*s.diag(*([1]*n+[1/t]*n))).applyfunc(s.cancel)
 assert all(s.denom(c)==1 for c in norms) and all(s.denom(c)==1 for c in norms2)
 for old,new,k in [(rawM,norms,3),(rawN,norms2,7)]:
  a=s.Poly(new.det(method='domain-ge'),t)
  assert old.as_expr().subs(e,t*t)==s.expand(t**(2*k)*a.as_expr())
 d1,h1,_=line_dets(U,V);d2,h2,_=line_dets(V,W)
 assert norms.subs(t,0).det()==d1*d2!=0
 assert norms2.subs(t,0).det()==h1*h2!=0
 # Adjugate pairing is exact for q=AC−t²B², and descends across q.
 A,B,C=s.symbols('A B C')
 MM=s.Matrix([[A,t*B],[t*B,C]])
 MMadj=MM.adjugate()
 param={A:1,B:z,C:t*t*z*z}
 vv=s.Matrix([-t*z,1]);assert MMadj.subs(param)==vv*vv.T
 return {'frame':[U,V,W],'raw_orders_e':[3,7],'regular_orders_t':[0,0],
         'spin_basis_powers':{'H0_S1':[0,1],'H0_S2':[0,0,1,3],'H0_S3':[0,0,0,1,3,5]},
         'visible_central_determinant':str(d1*d2),'hidden_central_determinant':str(h1*h2),'factor_equals_branch':True,
         'visible_regular_matrix_at_node':[[str(v)for v in r]for r in norms.subs(t,0).tolist()],
         'hidden_regular_block_ranks':[norms2.subs(t,0)[:7,:7].rank(),norms2.subs(t,0)[7:,7:].rank()]}
def rank_mod(M,p):
 arr=[list(map(lambda x:int(s.numer(x)) * pow(int(s.denom(x)),-1,p)%p,row))for row in M.tolist()]
 rank=0;piv=[]
 for j in range(M.cols):
  k=next((i for i in range(rank,len(arr))if arr[i][j]),None)
  if k is None:continue
  arr[rank],arr[k]=arr[k],arr[rank];v=pow(arr[rank][j],-1,p)
  arr[rank]=[(a*v)%p for a in arr[rank]]
  for i in range(rank+1,len(arr)):
   v=arr[i][j]
   if v:arr[i]=[(a-v*b)%p for a,b in zip(arr[i],arr[rank])]
  piv.append(j);rank+=1
  if rank==len(arr):break
 return rank,piv
def tangent_control():
 U,V,W=[[int(v)for v in a]for a in s.Matrix(data['plane_frame']).T.tolist()[:3]]
 f=s.sympify(data['source_quintic']);g=s.sympify(data['deformation_quintic'])
 F=f+t*t*g
 sub=conv(U,V,W,'rank2');sub={a:b.subs(e,t*t)for a,b in sub.items()}
 # Euler term O is spin-acyclic; tangent spin hypercohomology from dF : S(1)^5 -> S(5).
 cols=[]
 for xx in x:
  d=s.expand(s.diff(F,xx).subs(sub,simultaneous=True))
  cols.extend([d,t*z*d])
 R=s.Matrix(10,10,lambda i,j:s.Poly(cols[j],z).nth(i))
 R=(bk(5).inv()*R).applyfunc(s.cancel)
 assert all(s.denom(c).free_symbols==set() for c in R) # coefficients rational, no parameter pole
 p=13
 coeff=[R.applyfunc(lambda c:s.Poly(c,t).nth(i))for i in range(5)]
 ranks=[];nulls=[]
 # truncated t-adic multiplication, rank increments count elementary divisor exponents
 for order in range(1,6):
  block=s.BlockMatrix([[coeff[i-j]if i>=j else s.zeros(10)for j in range(order)]for i in range(order)]).as_explicit()
  ra=rank_mod(block,p)[0];ranks.append(ra);nulls.append(10*order-ra)
 print('tangent spin t-adic ranks',ranks,'nullities',nulls,flush=True)
 # rank <=8 generically because tangent O(2) gives two universal H0.
 assert ranks[0]==6
 assert rank_mod(R.subs(t,1),p)[0]==8
 # For exact exponents, exact rational rank of R0 and 1st truncated matrix
 rat0=coeff[0].rank();rat1=s.BlockMatrix([[coeff[0],s.zeros(10)],[coeff[1],coeff[0]]]).as_explicit().rank()
 print('exact ranks',rat0,rat1,flush=True)
 assert rat0==6 and rat1==14
 # rank increment reaches 8 with both lifted modes linear in t. Need check rank at t=1 characteristic zero via 8 minor and universal upper.
 assert ranks==[6,14,22,30,38]
 # Two persistent supersymmetry/tangent kernel vectors are primitive.
 k1=s.Matrix([a for i in range(5)for a in (2*t*U[i],V[i])])
 k2=s.Matrix([a for i in range(5)for a in (V[i],2*t*W[i])])
 assert (R*k1).applyfunc(s.simplify)==s.zeros(10,1)
 assert (R*k2).applyfunc(s.simplify)==s.zeros(10,1)
 assert s.Matrix.hstack(k1,k2).subs(t,0).rank()==2
 # Exhibit a *specific* 8x8 minor of valuation two. Unit pivot block
 # plus first derivative of Schur complement on node kernel/cokernel.
 r0,cc=rank_mod(coeff[0],p);assert r0==6
 _,rr=rank_mod(coeff[0][:,cc].T,p)
 A0=coeff[0].extract(rr,cc);assert A0.det()!=0
 sr=[i for i in range(10)if i not in rr];sc=[i for i in range(10)if i not in cc]
 def block(M):return M.extract(rr,cc),M.extract(rr,sc),M.extract(sr,cc),M.extract(sr,sc)
 a0,b0,c0,d0=block(coeff[0]);a1,b1,c1,d1=block(coeff[1]);ia=a0.inv()
 assert d0==c0*ia*b0
 S1=d1-c1*ia*b0-c0*ia*b1+c0*ia*a1*ia*b0
 assert S1.rank()==2
 for rj,cj in it.product(it.combinations(range(4),2),repeat=2):
  vminor=S1.extract(rj,cj).det()
  if vminor:break
 assert vminor!=0
 lead=a0.det()*vminor
 assert lead!=0
 witness={'rows':rr+[sr[i]for i in rj],'columns':cc+[sc[j]for j in cj],'exact_leading_minor_coefficient':str(lead),'valuation':2,'persistent_kernel_rank_at_node':2}

 # Separate ordinary normal-deformation maps: 6 columns in 6-dim binary quintic.
 line_data=[]
 for a,b in [(U,V),(V,W)]:
  plane=s.Matrix.hstack(s.Matrix(a),s.Matrix(b));comp=[]
  for u in s.eye(5).columnspace():
   if s.Matrix.hstack(plane,*comp,u).rank()==3+len(comp):comp.append(u)
   if len(comp)==3:break
  sb=dict(zip(x,[u+z*v for u,v in zip(a,b)]))
  assert s.expand(f.subs(sb,simultaneous=True))==0
  cc=[]
  for u in comp:
   grad=s.expand(sum(j*s.diff(f,xx)for j,xx in zip(u,x)).subs(sb,simultaneous=True))
   cc.extend([grad,grad*z])
  J=s.Matrix(6,6,lambda i,j:s.Poly(cc[j],z).nth(i))
  det=J.det();print('line normal det nonzero',bool(det),flush=True)
  # Expected two lines need not both be normal-rigid: record exact result.
  line_data.append({'line':[a,b],'ordinary_normal_rank':J.rank(),'normal_jacobian':str(det)})
 return {'matrix_shape':[10,10],'mod_prime':p,'truncated_ranks':ranks,'nullities':nulls,
         'exact_rational_rank_at_node':rat0,'exact_rational_truncated_rank_order2':rat1,
         'generic_rank':8,'elementary_divisor_valuations':[0]*6+[1]*2,'persistent_zero_modes':2,
         'new_node_modes':2,'tangent_minor_witness':witness,'ordinary_component_normal_jacobians':line_data,
         'normalized_spin_Pfaffian_factor_regular':True,'physical_superpotential_claim':False}
if __name__=='__main__':
 controls=[]
 for U,V,W in [([1,2,1,-1,0],[0,1,2,1,-1],[2,0,1,2,1]),([1,1,-1,2,1],[-1,0,1,-2,2],[2,-1,1,0,2]),([1,0,1,2,3],[1,1,2,3,4],[2,3,1,1,1])]:
  controls.append(spin_controls(U,V,W));print('spin controls',len(controls),flush=True)
 out={'spin_controls':controls,'tangent_spin':tangent_control()}
 (P/'spin_boundary.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
