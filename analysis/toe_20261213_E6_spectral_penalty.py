"""Effective invariant spectral penalty at exact E6 vacuum: lift adjoint tangents."""
from pathlib import Path
src=Path(__file__).with_name('toe_20261213_E6_exact_doublet_triplet_split.py').read_text()
exec(src[:src.index('fd,z=minorpoly')])
# Invariant X Y transforms by conjugation. P annihilates X Y at VEV.
# W_extra = kappa/2 Tr(P(XY)^2) has zero first derivatives there.
XX=xx*xx;assert XX.is_diagonal()
evs=sorted(set(XX.diagonal()));z0=sp.Symbol('x');pol=sp.prod(z0-e for e in evs)
dp=[sp.diff(pol,z0).subs(z0,XX[i,i]) for i in range(27)]
assert all(pol.subs(z0,e)==0 for e in evs)
E=sp.MutableSparseMatrix(729,756,{})
for j in range(351):
 S=sp.zeros(27)
 for i,k in enumerate(pairs):
  if Z[i,j]:S[k[0],k[1]]=S[k[1],k[0]]=Z[i,j]
 for col,V in [(27+j,S*xx),(378+27+j,xx*S)]:
  for (i,k),a0 in V.todok().items():
   if XX[i,i]==XX[k,k]:E[27*i+k,col]=dp[i]*a0
ET=E.extract([27*j+i for i,j in it.product(range(27),repeat=2)],range(756))
extra=E.T*ET;assert extra==extra.T
# Check any first-order gauge direction annihilated: P transforms by conjugation,
# derivative zero at P=0. Check support weights exactly.
for i,j in extra.todok():assert all(a+b==0 for a,b in zip(weights[i],weights[j]))
oldpencil=pencil
def pencil(w):
 A,C=oldpencil(w);i,j=blocks[w][:2];return A+extra.extract(i,j),C
# Exact rank on octet and triplet roots before tuning.
ad=[]
for w in [(2,-1,0,0),(0,0,2,0)]:
 A,C=pencil(w);ad.append(A.rows-exactrank(A+C)-br[w])
print('spectral penalty residual adjoints',ad,'P',pol,flush=True)
fd,z=minorpoly(double);ft,_=minorpoly(trip)
print('new normalized minors',fd,ft,flush=True)
roots0=[v for v in sp.solve(fd,z) if v.is_real and v.is_positive]
rows=[]
for lam in roots0[:1]+[sp.Integer(1)]:
 field=sp.QQ.algebraic_field(sp.sqrt(a2),sp.sqrt(b2),lam)
 phys={};rank0=0
 for w in groups:
  A,C=pencil(w);rr=exactrank(A+lam*C,field);rank0+=rr
  n=A.rows-rr-br[w];assert n>=0
  if n:phys[str(w)]=n
 row0=dict(lambda27=str(lam),full_Hessian_rank=rank0+78,physical_massless_dimension=sum(phys.values()),physical_weights=phys)
 rows.append(row0);print(row0,flush=True)
out=dict(polynomial=str(pol),adjoint_nullities=ad,doublet_minor=str(fd),triplet_minor=str(ft),rows=rows,scope='Supplied high-degree E6 invariant Tr[P(XY)^2]/2 with P chosen to annihilate vacuum; exact zero gradient, exact Hessian rank. Nonrenormalizable effective deformation, not a native prediction or dynamical explanation of tuning.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_spectral_penalty.json').write_text(json.dumps(out,indent=2))
