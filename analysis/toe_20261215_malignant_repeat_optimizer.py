"""Minimal repeat checks to cover every actual mixed-fault malignant syndrome.
Weighted MILP plus exact branch-and-bound certificate on reduced supports."""
import json,numpy as np
from pathlib import Path
from scipy.optimize import milp,Bounds,LinearConstraint
from toe_20261215_mixed_encoded_faults import setup
from toe_20261215_concat_distance9_recovery import wt
P=Path(__file__).parent
def main():
 r=json.loads((P/'toe_20261215_mixed_encoded_faults_results.json').read_text());full,_,_=setup();weights=np.array([wt(a) for a in full])
 supports={frozenset(i for i,v in q['support']) for q in r['malignant_residual_supports']};assert all(supports)
 # inclusion minimal, forced singleton checks.
 minimal=[]
 for q in sorted(supports,key=len):
  if not any(s<=q for s in minimal):minimal.append(q)
 forced=set.union(set(),*(set(q) for q in minimal if len(q)==1));remain=[q for q in minimal if not q&forced]
 print('634 supports minimal',len(minimal),'forced',len(forced),'remaining',len(remain),flush=True)
 A=np.array([[int(i in q) for i in range(100)] for q in supports],dtype=float)
 rows=[]
 for name,cost in [('count',np.ones(100,int)),('weight',weights)]:
  sol=milp(cost.astype(float),integrality=np.ones(100),bounds=Bounds(np.zeros(100),np.ones(100)),constraints=LinearConstraint(A,np.ones(len(A)),np.full(len(A),np.inf)),options={'mip_rel_gap':0.0})
  assert sol.success and sol.mip_gap==0
  chosen=set(np.flatnonzero(sol.x>.5));val=int(cost[list(chosen)].sum());assert all(chosen&q for q in supports)
  # Exact complement search: any cheaper hitting set must contain forced and hit each remain.
  # lower bound greedily pack pairwise disjoint supports, each cost>=minimum allowed.
  forcedcost=int(cost[list(forced)].sum());nodes=0
  def search(left,budget):
   nonlocal nodes
   nodes+=1
   if not left:return True
   used=set();lb=0
   for q in sorted(left,key=len):
    if not q&used:used.update(q);lb+=min(cost[i] for i in q)
   if lb>budget:return False
   q=min(left,key=len)
   for i in sorted(q,key=lambda j:cost[j]):
    if cost[i]<=budget and search([s for s in left if i not in s],budget-cost[i]):return True
   return False
  assert not search(remain,val-1-forcedcost)
  eliminated=sum(q['multiplicity'] for q in r['malignant_residual_supports'] if any(i in chosen for i,v in q['support']));assert eliminated==r['mixed_counts']['accepted_logical_bad']+r['mixed_counts']['accepted_decoder_reject']
  rows.append({'objective':name,'checks':list(map(int,sorted(chosen))),'count':len(chosen),'weight':int(weights[list(chosen)].sum()),'objective_value':val,'proved_no_cheaper_hitting_set':True,'exact_search_nodes':nodes,'eliminated_malignant_pairs':eliminated,'total_verification_weight':602+int(weights[list(chosen)].sum())})
  print(name,rows[-1],flush=True)
 return {'malignant_distinct_syndromes':len(r['malignant_residual_supports']),'malignant_supports':len(supports),'minimal_supports':len(minimal),'forced_repeat_checks':sorted(forced),'remaining_constraints':len(remain),'solutions':rows,'proof':'For mixed prep+original-check fault, appended repeat subset ideal and hits every malignant residual. For mixed prep+appended-check fault first rank100 verification ideal; accepted prep stabilizer, single cat fault residual <=1. Two prep faults ideal first verification; two check faults accepted data residual <=2 including same circuit. Hence accepted output correctable for all <=2 modeled preparation+verification faults with ideal block decoder. No hardware threshold or recovery-noise proof.'}
if __name__=='__main__':(P/'toe_20261215_malignant_repeat_optimizer_results.json').write_text(json.dumps(main(),indent=2)+'\n')
