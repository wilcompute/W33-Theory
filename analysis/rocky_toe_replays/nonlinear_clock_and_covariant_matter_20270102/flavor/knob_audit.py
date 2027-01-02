"""Exact coefficient-torus quotient, same-seed joint sample audit.
Replays frozen parallel sample input; no fitting of new parameters."""
from pathlib import Path
from collections import defaultdict,Counter
from itertools import product
import numpy as np
import sympy as s
import json
M=s.Matrix([[0,1,0,3,0],[0,2,0,0,2],[1,0,1,0,2],[0,0,0,0,4],[0,0,0,3,1],[0,0,1,1,2],[0,1,0,0,3]])
# Saturated integer relation lattice: general relation = a*r1+b*r2,
# where a=x_4, b=(x_7-x_4)/2 given our vectors (indices zero-based).
r1=s.Matrix([-1,0,0,-1,1,0,1]);r2=s.Matrix([0,-1,0,-1,0,0,2])
R=s.Matrix.hstack(r1,r2).T
assert M.rank()==5 and R*M==s.zeros(2,5)
# gcd of maximal minors 1 certifies saturation.
from math import gcd
from functools import reduce
from itertools import combinations
assert reduce(gcd,(abs(int(R[:,ix].det()))for ix in combinations(range(7),2)))==1
K={'A':(0,0,0,1,1,1,1),'B':(0,0,1,0,0,1,0),'C':(1,0,0,0,1,0,0)}
inv={a:list(map(int,R*s.Matrix(w)))for a,w in K.items()}
assert inv=={'A':[1,1],'B':[0,0],'C':[0,0]}
assert M*s.Matrix([0,0,1,0,0])==s.Matrix(K['B'])
assert M*s.Matrix([s.Rational(1,3),0,-s.Rational(1,3),s.Rational(1,3),0])==s.Matrix(K['C'])
P=Path(__file__).with_name('fit_input.json');F=json.loads(P.read_text())
targets=F['measured'];fields=list(targets);T=np.array(list(targets.values()))
groups=defaultdict(dict);duplicate=Counter();conflicts=0
for x in F['samples']:
 key=(x['flat'],x['knob'],x['k']);sd=x['seed']
 if sd in groups[key]:
  duplicate[key]+=1
  if any(abs(x[f]-groups[key][sd][f])>1e-7*max(abs(x[f]),1e-9)for f in fields+['btau','Vtb','Vud']):conflicts+=1
 else:groups[key][sd]=x
summary=[]
for key,H in sorted(groups.items()):
 X=np.array([[x[f]for f in fields]for x in H.values()]);d=np.log10(X/T);worst=abs(d).max(1)
 near=np.argmin(worst);Y=list(H.values())
 row={'key':key,'n_unique':len(H),'n_duplicates':duplicate[key],'median_worst_factor':float(10**np.median(worst)),'best_worst_factor':float(10**worst[near]),'best_seed':Y[near]['seed'],'joint_counts':{str(k):int(sum(worst<=np.log10(k)))for k in (2,3,5,10)},'best_ratios':dict(zip(fields,(X[near]/T).tolist())),'best_unfitted':{f:Y[near][f]for f in ('btau','Vtb','Vud')},'unfitted_medians':{f:float(np.median([x[f]for x in H.values()]))for f in ('btau','Vtb','Vud')}}
 # independent normal vs multivariate Gaussian, on de-duplicated samples, not p-values.
 if len(H)>len(fields):
  C=np.cov(d.T);A=C/np.sqrt(np.outer(C.diagonal(),C.diagonal()));mu=d.mean(0)
  lam=np.linalg.eigvalsh(A);row.update(correlation_max_offdiag=float(np.max(np.abs(A-np.eye(len(fields))))),correlation_min_eigen=float(min(lam)),independent_mahalanobis2=float(sum(mu*mu/C.diagonal())),joint_mahalanobis2=float(mu@np.linalg.solve(C,mu)))
 summary.append(row)
best=min(summary,key=lambda x:x['best_worst_factor'])
print(json.dumps(dict(source=F['source'],exponent_rank=M.rank(),saturated_relations=[list(map(int,row))for row in R.tolist()],invariant_names=['c5*c7/(c1*c4)','c7^2/(c2*c4)'],knob_invariant_powers=inv,coordinate_rescalings={'B':'z3->k*z3','C':'z1,z4->k^(1/3) times themselves; z3->k^(-1/3)*z3'},sample_count=len(F['samples']),unique_count=sum(len(x)for x in groups.values()),duplicates=sum(duplicate.values()),duplicate_conflicts=conflicts,best=best,groups=summary),indent=2))
