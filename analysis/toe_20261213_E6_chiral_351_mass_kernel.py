"""Exact chiral kernel of SM-preserving 351-prime matter mass matrix."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261213_E6_351_SM_stabilizer.py').read_text().split('\nrows=[]')[0])
# Real dual 351 tensor X contracts matter 27 x 27; same VEV coefficients
# as exact SM stabilizer pair, verified invariant also for dual action.
X=sum(((i+1)*A for i,A in enumerate(sing351)),sp.zeros(27))
assert all(M.T*X+X*M==sp.zeros(27) for M in sm)
ker=sp.Matrix.hstack(*X.nullspace());r=ker.cols
# Exact kernel representation and its Cartan weights.
gens=[ker.gauss_jordan_solve(M*ker)[0] for M in sm]
assert all(ker*G==M*ker for M,G in zip(sm,gens))
# Hypercharge distribution in chiral kernel, normalized 6Y.
Yk=gens[-1];weights={str(k):int(v) for k,v in Yk.eigenvals().items()}
# Highest weight representation labels using raising generators (color E01,E12; weak E01).
# indices from permutations in sm: (0,1),(0,2),(1,0),(1,2),(2,0),(2,1)
high=sp.Matrix.vstack(gens[0],gens[3],gens[8]).nullspace()
U=sp.Matrix.hstack(*high);cart=[gens[6],gens[7],gens[10],gens[11]]
A=[U.gauss_jordan_solve(G*U)[0] for G in cart]
# Resolve joint weights through common eigenspaces.
sectors=[((),sp.eye(U.cols))]
for G in A:
 new=[]
 for labels,V in sectors:
  Q=V.gauss_jordan_solve(G*V)[0]
  for e,_,vs in Q.eigenvects():new.append((labels+(int(e),),V*sp.Matrix.hstack(*vs)))
 sectors=new
labels=[dict(SU3_Dynkin=list(a[:2]),SU2_Dynkin=a[2],sixY=a[3],multiplicity=V.cols) for a,V in sectors]
# Expected single SM family, no neutral singlet: Q,u^c,d^c,L,e^c.
exp={(1,0,1,1),(0,1,0,-4),(0,1,0,2),(0,0,1,-3),(0,0,0,6)}
actual={tuple([*a['SU3_Dynkin'],a['SU2_Dynkin'],a['sixY']]) for a in labels}
# Check anomaly coefficients from actual representation and charges.
def dim(a,b):return (a+1)*(b+1)*(a+b+2)//2
grav=sum(dim(*q['SU3_Dynkin'])*(q['SU2_Dynkin']+1)*q['sixY']*q['multiplicity'] for q in labels)
cube=sum(dim(*q['SU3_Dynkin'])*(q['SU2_Dynkin']+1)*q['sixY']**3*q['multiplicity'] for q in labels)
out=dict(matter_mass_rank=X.rank(),massless_dimension=r,hypercharge_weights=weights,highest_weight_irreps=labels,exact_one_chiral_SM_family=actual==exp and r==15,gravitational_hypercharge_anomaly=grav,cubic_hypercharge_anomaly=cube,
 nonzero_mass_singular_values=np.linalg.svd(np.array(X,float),compute_uv=False)[:X.rank()].tolist(),
 scope='Supplied dual 351-prime SM-preserving VEV and invariant matter bilinear; exact kernel branching and rank, no F-flat VEV selection, no electroweak breaking or flavor Yukawa derivation. Gauge-invariant masses in units of supplied coupling; chiral matter kernel only.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_chiral_351_mass_kernel.json').write_text(json.dumps(out,indent=2))
