"""Identify physical massless Higgs multiplets of exact E6 SM vacuum."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_E6_SM_full_Hessian.py').read_text().split('\nrows=[]')[0])
# Decompose full E6 Lie algebra under the four SM Cartan generators.
Wlie=defaultdict(list)
for A in lie:
 dd=defaultdict(dict)
 for (i,j),t in A.todok().items():
  w=tuple(x-y for x,y in zip(wt[i],wt[j]));dd[w][27*i+j]=t
 for w,entries in dd.items():Wlie[w].append(sp.SparseMatrix(729,1,{(i,0):v for i,v in entries.items()}))
lr={w:DomainMatrix.from_Matrix(sp.Matrix.hstack(*vs)).convert_to(sp.QQ).rank() for w,vs in Wlie.items()}
assert sum(lr.values())==78
# Unbroken SM Cartan4 and roots8. Broken orbit weights are Lie minus SM.
ur=Counter({(0,0,0,0):4})
for A in sm:
 if A.is_diagonal():continue
 ww={tuple(x-y for x,y in zip(wt[i],wt[j])) for i,j in A.todok()}
 assert len(ww)==1;ur[next(iter(ww))]+=1
assert sum(ur.values())==12
br={w:lr[w]-ur[w] for w in lr};assert sum(br.values())==66
selfH=sp.diag(2*xx+HN,HJ);Hfull=sp.BlockMatrix([[selfH,Hmix],[Hmix,selfH]]).as_explicit()
phys={}
for w,inds in groups.items():
 js=groups[tuple(-a for a in w)]
 block=Hfull.extract(js,inds)
 rank=DomainMatrix.from_Matrix(block).convert_to(K).rank()
 r=len(inds)-rank-br.get(w,0)
 assert r>=0
 if r:phys[w]=r
assert sum(phys.values())==11
# identify multiplets by comparing weight distributions, using known 27
# weights and conjugates for singlet, color triplet, weak doublet.
# Report exact weights and group by hypercharge for interpretation.
charges=Counter()
for w,n in phys.items():charges[w[3]]+=n
out=dict(physical_weight_multiplicities=[dict(color_Dynkin_Cartan=list(w[:2]),weak_Cartan=w[2],sixY=w[3],multiplicity=n) for w,n in sorted(phys.items())],physical_hypercharge_multiplicities=dict(charges),physical_dimension=sum(phys.values()),scope='Exact weight-block Hessian kernel minus broken gauge orbit at lambda27=1. Full SM weight distribution, not a physical mass after soft breaking, no global vacuum classification.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_SM_massless_Higgs_weights.json').write_text(json.dumps(out,indent=2))
