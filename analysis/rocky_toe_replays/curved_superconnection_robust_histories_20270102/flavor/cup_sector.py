"""Complete local Koszul obstruction map for the ambient matter sectors."""
from tear_reference import *
from tear_structure import qb,coords,matrix_rows

def bar_basis(f,g,c):
 shift=[-w for w in W]+[-1];db=[0]*6+[1]
 ix=[(i,m)for i,(b,t)in enumerate(zip(db,shift))for m in mc(2+b,c-t+1)]
 tgt=mc(4,c+2);tid={m:i for i,m in enumerate(tgt)};idx={x:i for i,x in enumerate(ix)}
 A=s.zeros(len(tgt),len(ix))
 for j,(i,m)in enumerate(ix):
  for n,u in f[i].items():A[tid[add(m,n)],j]+=u
 N=A.nullspace(); B=[]
 for i,j in it.combinations(range(7),2):
  for m in mc(db[i]+db[j],c-shift[i]-shift[j]):
   v=s.zeros(len(ix),1)
   for n,a in f[i].items():v[idx[j,add(m,n)]]+=a
   for n,a in f[j].items():v[idx[i,add(m,n)]]-=a
   B.append(v)
 for m in mc(1,c+1):
  v=s.zeros(len(ix),1)
  for i,gi in enumerate(g):
   for n,a in gi.items():v[idx[i,add(m,n)]]+=a
  B.append(v)
 B=s.Matrix.hstack(*B);assert A*B==s.zeros(A.rows,B.cols)
 b=B.rank();C=s.Matrix.hstack(B,*N);inds=C.rref()[1]
 out=[N[i-B.cols]for i in inds if i>=B.cols];assert len(out)==len(N)-b==3
 return ix,out,B

def run():
 F,f,g,p=fixture(1);z=s.symbols('z0:6');var=z[2:];subs={z[0]:0,z[1]:1-sum(z[2:])}
 ls=[expr(fi,z).subs(subs).expand()for fi in f];fs=[ls[0]]+[ls[i]-ls[1] for i in (2,3,4,5)]
 # Cancel g by ℓ=1, use u1=−sum u2..u5. Then eliminate the regular variable z0=f6.
 # On the four-variable affine base, fs are the remaining five equations; fs[1:] regular sequence.
 G=s.groebner(fs[1:],*var,order='grevlex');M=qb(G,var);mb=[s.prod(x**a for x,a in zip(var,m))for m in M];assert len(M)==11
 def vec(x):return coords(G,var,M,x)
 def polyv(v):return s.expand(sum(a*b for a,b in zip(v,mb)))
 hil=hilbert(f,p,1);assert hil['tear_projective_dimension']==0 and hil['intersection_cone_dimension']==0
 T=s.Matrix.hstack(*[vec(fs[0]*b)for b in mb]);Ann=s.Matrix.hstack(*T.nullspace());assert T.rank()==2 and Ann.cols==9
 G2=s.groebner(fs,*var,order='grevlex');M2=qb(G2,var);assert len(M2)==9
 # Note g0=z0, so gauge removal does not affect the first coordinate after z0=0.
 bars_out=[];Bmat=[];branks=[]
 for c in range(3):
  ix,N,Bound=bar_basis(f,g,c)
  def project(u):
   return vec(expr({m:vv for(k,m),vv in zip(ix,u)if k==0 and vv},z).subs(subs))
  V=s.Matrix.hstack(*[project(u)for u in N]);assert T*V==s.zeros(T.rows,V.cols)
  assert s.Matrix.hstack(*[project(u)for u in Bound.columnspace()])==s.zeros(11,Bound.rank())
  Bmat.append(V);branks.append(V.rank())
  ker=V.nullspace();bars_out.append(dict(sector=c,local_projection_rank=V.rank(),local_kernel_coefficients=[list(map(str,k))for k in ker],representative_monomial_index=[(i,list(m))for i,m in ix],representatives=matrix_rows(s.Matrix.hstack(*N)),local_projection=matrix_rows(V)))
 assert branks==[3,2,3] and s.Matrix.hstack(*Bmat).rank()==8
 ten=[];Tpoly=[];
 for c in range(3):
  mons=mc(2,c+1,True);tv=[expr({m:1},z).subs(subs)for m in mons]
  C=s.Matrix.hstack(*[coords(G2,var,M2,x)for x in tv]);inds=C.rref()[1];assert len(inds)==3
  ten.append([mons[i]for i in inds]);Tpoly.append([tv[i]for i in inds])
 # exact bilinear tensor at all three sectors; ranks and simultaneous left/right radicals.
 rows=[];allcols=[];all_left=[];all_right=[]
 for a,tv in enumerate(Tpoly):
  out=[]
  for b,V in enumerate(Bmat):
   P=[[vec(x*polyv(y))for y in V.columnspace()]for x in tv] # actual full basis below (retain zero local directions)
   P=[[vec(x*polyv(V[:,j]))for j in range(3)]for x in tv]
   Q=s.Matrix.hstack(*(v for l in P for v in l));assert T*Q==s.zeros(11,9)
   L=s.Matrix.hstack(*[s.Matrix.vstack(*p0)for p0 in P]);R=s.Matrix.hstack(*[s.Matrix.vstack(*[P[i][j]for i in range(3)])for j in range(3)])
   out.append(dict(ten=a,bar=b,rank=Q.rank(),left_radical_dimension=3-L.rank(),right_radical_dimension=3-R.rank(),left_radical=[list(map(str,k))for k in L.nullspace()],right_radical=[list(map(str,k))for k in R.nullspace()]))
   allcols.append(Q)
  rows.append(out)
 # All ten × all bar. Left and right annihilators.
 TL=sum(Tpoly,[]);BM=s.Matrix.hstack(*Bmat)
 total=[[vec(x*polyv(BM[:,j]))for j in range(9)]for x in TL]
 L=s.Matrix.hstack(*[s.Matrix.vstack(*x)for x in total]);R=s.Matrix.hstack(*[s.Matrix.vstack(*[total[i][j]for i in range(9)])for j in range(9)])
 # The actual rank-two up null directions; measure their cup interaction with each bar sector.
 Up=s.Matrix(3,3,lambda i,j:F.get(add(ten[2][i],ten[1][j]),0))
 light=[]
 for a,nul in ((1,Up.nullspace()[0]),(2,Up.T.nullspace()[0])):
  t=sum(x*y for x,y in zip(nul,Tpoly[a]))
  vr=[s.Matrix.hstack(*[vec(t*polyv(B[:,j]))for j in range(3)]).rank()for B in Bmat]
  light.append(dict(ten_sector=a,bar_sector_product_ranks=vr))
 return dict(scope='necessary-and-sufficient affine local cup obstruction in the rational fixture; absence is not sufficient for global integrable E8 deformation or physical instanton cancellation',complete_intersection_length=len(M),tear_length=len(M2),multiplication_f0_rank=T.rank(),canonical_module_dimension=Ann.cols,independent_annihilator_basis=matrix_rows(Ann),complete_intersection_basis=M,bar_sectors=bars_out,sector_pairings=rows,global_local_bilinear_product_rank=s.Matrix.hstack(*allcols).rank(),all_lifts_local_left_radical_dimension=9-L.rank(),all_lifts_local_right_radical_dimension=9-R.rank(),light_null_local_product=light,ten_basis=ten)

if __name__=='__main__':
 r=run();print('canonical module dimension',r['canonical_module_dimension'],'bar ranks',[a['local_projection_rank']for a in r['bar_sectors']],'pairs',[[b['rank']for b in a]for a in r['sector_pairings']],'rad',r['all_lifts_local_left_radical_dimension'],r['all_lifts_local_right_radical_dimension'],'light',r['light_null_local_product'])
 Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
