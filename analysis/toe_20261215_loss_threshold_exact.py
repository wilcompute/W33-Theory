"""Actual concatenated qutrit code: exact erasure sets and block recursion.
No threshold claims for noisy hardware. Post-verification flagged erasures,
plus a conservative no-contact ancilla restart / post-contact abort policy."""
import itertools as it,json,math,numpy as np,sympy as s
from pathlib import Path
from toe_20261215_concat_distance9_recovery import code,rank3,sym,wt
from toe_20261215_mixed_encoded_faults import setup
P=Path(__file__).parent
def logical_rank(S,L,ids):
 n=S.shape[1]//2;cols=list(ids)+[n+i for i in ids]
 # Local normalizer dimension minus local stabilizer dimension.
 comp=[i for i in range(2*n) if i not in cols]
 local_normal=2*len(ids)-rank3(np.c_[-S[:,n:],S[:,:n]][:,cols])
 local_stab=len(S)-rank3(S[:,comp])
 return local_normal-local_stab
def main():
 S,reps,Q,L,_=code()
 # reps logical X,Z, exact checks. All inner sets in 2^5.
 L0=np.array([reps[1,0],reps[0,1]])
 hist={}
 for k in range(6):
  rr=[logical_rank(S,L0,ids) for ids in it.combinations(range(5),k)]
  assert set(rr)=={0 if k<=2 else 2};hist[k]={'patterns':len(rr),'erased_logical_rank':rr[0]}
 # All 2^25 erasure sets via five inner-block masks: loss of a block
 # gives both logical dimensions, <=2 erased inner carriers gives none.
 # The quotient of normalizer constraints then is the outer normalizer
 # supported on those failed blocks. Validate this on representatives
 # of all 6^5 block count patterns using exact symplectic ranks.
 census=[0]*26;good=[0]*26;test=0
 for counts in it.product(range(6),repeat=5):
  ids=[5*b+i for b,k in enumerate(counts) for i in range(k)]
  g=sum(k>=3 for k in counts)<=2
  assert logical_rank(Q,L,ids)==(0 if g else 2)
  mul=math.prod(math.comb(5,k) for k in counts);census[sum(counts)]+=mul
  if g:good[sum(counts)]+=mul
  test+=1
 assert census==[math.comb(25,j) for j in range(26)] and all(good[j]==census[j] for j in range(9))
 p=s.symbols('p');f=s.expand(sum(math.comb(5,k)*p**k*(1-p)**(5-k) for k in range(3,6)))
 F=s.expand(f.subs(p,f));assert s.expand(F-sum((c-g)*p**j*(1-p)**(25-j) for j,(c,g) in enumerate(zip(census,good))))==0
 assert s.factor(f-p)==p*(p-1)*(2*p-1)*(3*p*p-3*p-1)
 # Actual verification circuit ancilla overhead. Precontact loss may be
 # retried only if detected without touching data; postcontact abort safe.
 full,_,_=setup();rep=json.loads((P/'toe_20261215_malignant_repeat_optimizer_results.json').read_text())['solutions'][1]['checks']
 weights=[wt(v) for v in full];check_weights=weights+[weights[i] for i in rep];assert len(check_weights)==118 and sum(check_weights)==798
 anc=[2*w-1 for w in check_weights];assert sum(anc)==1478
 scenarios=[]
 for loss in [.001,.005,.01,.02,.05,.1,.2,.3,.4,.49,.5]:
  q=float(f.subs(p,loss));q2=float(f.subs(p,q));# direct composition avoids cancellation
  scenarios.append({'per_carrier_erasure':loss,'inner_fail':q,'concatenated_fail':q2,'four_logical_resource_success':(1-q2)**4,'all_ancilla_survive_no_restart':(1-loss)**sum(anc),'ideal_precontact_restart_expected_ancillas':sum(n/(1-loss)**n for n in anc)})
 # Safe mixed error+erasure decoder condition. Enumerate guaranteed
 # per-inner patterns, flag >=3 erasures as known block erasure, count
 # other failures adversarially as unflagged block errors; outer rule.
 def mixed(e,u):
  pc=pu=pe=0.
  for a,b in it.product(range(6),repeat=2):
   if a+b>5:continue
   mass=math.comb(5,a)*math.comb(5-a,b)*e**a*u**b*(1-e-u)**(5-a-b)
   if a>=3:pe+=mass
   elif 2*b+a<=2:pc+=mass
   else:pu+=mass
  success=0.
  for a,b in it.product(range(6),repeat=2):
   if a+b<=5 and 2*b+a<=2:success+=math.comb(5,a)*math.comb(5-a,b)*pe**a*pu**b*pc**(5-a-b)
  return {'erasure':e,'unflagged_pauli':u,'inner_correct_certified':pc,'inner_unflagged_worstcase':pu,'inner_flagged_erased':pe,'outer_guaranteed_success_lower_bound':success}
 return {'inner_erasure_rank':hist,'rank_test_patterns':test,'total_erasure_patterns':2**25,'correctable_counts':good,'all_counts':census,'correctable_total':sum(good),'single_level_failure':str(f),'concatenated_failure':str(F),'iid_erasure_recursion_threshold':0.5,'modeled_verification_weights':check_weights,'ancilla_count':sum(anc),'scenarios':scenarios,'mixed_iid_guaranteed_bounds':[mixed(e,u) for e,u in [(0.01,0.001),(0.05,.001),(.1,.001),(.1,.01),(.2,.01),(.3,.01)]],'scope':'ideal flagged erasure on already verified encoded resource, iid loss and optional iid Pauli at output; exact erasure set census. Restart only heralded losses before data contact and abort any lost measurement after contact; no claim of tolerance to circuit loss/correlated or noisy decoding.'}
if __name__=='__main__':
 r=main();(P/'toe_20261215_loss_threshold_exact_results.json').write_text(json.dumps(r,indent=2)+'\n');print('PASS',r['rank_test_patterns'],r['correctable_total'],r['scenarios'][5],flush=True)
