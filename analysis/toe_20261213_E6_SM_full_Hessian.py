"""Full Higgs Hessian and moduli at analytic E6 SM F/D-flat vacuum."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_E6_coupled_FD_SM.py').read_text().split('# Exact invariance and D-flat')[0])
# Construct rational basis for kernel of cubic contraction Sym²27.
pairs=list(it.combinations_with_replacement(range(27),2));idx={p:i for i,p in enumerate(pairs)}
D3=sp.MutableSparseMatrix(27,378,{})
for (a,b,c),w0 in d.items():
 if b<=c:D3[a,idx[(b,c)]]=w0*(1+(b!=c))
Z=sp.Matrix.hstack(*D3.nullspace());assert Z.cols==351 and D3*Z==sp.zeros(27,351)
G0=sp.diag(*[1+(i!=j) for i,j in pairs]);GG=Z.T*G0*Z
# Full 351 cubic Hessian in symmetric-matrix coordinates.
bylast=defaultdict(list)
for (i,j,k),w0 in d.items():bylast[k].append((i,j,w0))
HD=sp.MutableSparseMatrix(378,378,{})
for (c,f),z0 in xx.todok().items():
 for a0,b0,sg in bylast[c]:
  for d0,e0,tg in bylast[f]:
   i=idx[tuple(sorted((a0,d0)))];j=idx[tuple(sorted((b0,e0)))]
   HD[i,j]+=sg*tg*z0
assert HD==HD.T
HJ=Z.T*HD*Z
# mixed cross invariant Hessian on v and dual X.
C=sp.MutableSparseMatrix(27,378,{})
for j,(a0,b0) in enumerate(pairs):
 C[a0,j]+=2*vv[b0]
 if a0!=b0:C[b0,j]+=2*vv[a0]
C=C*Z
Hmix=sp.BlockMatrix([[sp.eye(27),C],[C.T,GG]]).as_explicit()
# Full weights of 27 and Sym²27 for four Cartan generators.
cart=[sm[6],sm[7],sm[10],sm[11]]
wt=[tuple(int(M[i,i]) for M in cart) for i in range(27)]
wp=[tuple(a+b for a,b in zip(wt[i],wt[j])) for i,j in pairs]
wz=[]
for j in range(Z.cols):
 inds=[i for i in range(Z.rows) if Z[i,j]]
 assert len(set(wp[i] for i in inds))==1
 wz.append(wp[inds[0]])
weights=wt+wz
# Equal-real plus/minus Hessian matrices are not SM weight-block invariant
# separately because dual basis transforms oppositely. Full matrix couples
# only opposite weights for (v,X) and (-v,-X) sectors.
weights=weights+[tuple(-x for x in w) for w in weights]
groups=defaultdict(list)
for i,w in enumerate(weights):groups[w].append(i)
# Field basis for all gauge tangent components, exact membership of 351.
# Sparse numeric eigenvalues + exact block rank over algebraic field.
# W cubic N optional, at singlet VEV its gradient vanishes.
HN=sp.zeros(27)
for j,w0 in enumerate(vv):
 if w0:HN+=w0*C3[j]
rows=[]
for lam in [0,1,2]:
 selfH=sp.diag(2*xx+lam*HN,HJ)
 Hfull=sp.BlockMatrix([[selfH,Hmix],[Hmix,selfH]]).as_explicit()
 # Check weight conservation before exact rank.
 for i,j in Hfull.todok():assert all(a+b==0 for a,b in zip(weights[i],weights[j]))
 ranks=[]
 for w,inds in groups.items():
  js=groups[tuple(-a for a in w)]
  block=Hfull.extract(inds,js)
  ranks.append(DomainMatrix.from_Matrix(block).convert_to(K).rank())
 rank=sum(ranks)
 assert rank<=690 # at least 66 gauge null directions
 row=dict(lambda27=lam,full_Hessian_rank=rank,nullity=756-rank,physical_Fflat_tangent_dimension=756-rank-66,weight_blocks=len(groups),largest_weight_block=max(map(len,groups.values())))
 rows.append(row);print(row,flush=True)
out=dict(rows=rows,full_complex_field_dimension=756,gauge_orbit_dimension=66,scope='Exact algebraic-field block ranks of full holomorphic Hessian at supplied F/D-flat SM representative, optional equal 27 cubic coupling lambda27. Local physical F-flat tangent mod complex gauge only, not physical soft masses, electroweak breaking, radiative stability or global vacuum uniqueness.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_SM_full_Hessian.json').write_text(json.dumps(out,indent=2))
