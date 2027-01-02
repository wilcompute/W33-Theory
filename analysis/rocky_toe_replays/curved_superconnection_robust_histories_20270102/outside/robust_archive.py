"""Rank fidelity bounds for a pure closed, no-discard history."""
from pathlib import Path
from fractions import Fraction
import numpy as np, json
def main():
    rows=[]
    for R in (1,3,4,9,27,64):
      for k in sorted({1,max(1,R//2),R,2*R}):
        # Target is maximally mixed on R-dimensional support. Optimal rank k
        # comparator is uniform on min(k,R) target directions.
        rank=min(k,R);target=np.eye(R)/R;rho=np.zeros((R,R));rho[:rank,:rank]=np.eye(rank)/rank
        Factual=float(np.sum(np.sqrt(np.maximum(0,np.linalg.eigvalsh(rho/R))))**2)
        expected=Fraction(rank,R);assert abs(Factual-float(expected))<1e-12
        rows.append(dict(target_rank=R,archive_rank_cap=k,fidelity=Factual,exact_fraction=str(expected)))
    large=[]
    for q in (2,3,5):
      for k in (1,2,4,8,16,32,64):
        R=q**(2*k)
        K=(99*R+99)//100
        assert Fraction(K,R)>=Fraction(99,100) and (K==1 or Fraction(K-1,R)<Fraction(99,100))
        large.append(dict(q=q,ticks=k,exact_required_archive=str(R),minimum_archive_at_fidelity_99_percent=str(K)))
    out=dict(matrix_controls=rows,memoryless_depolarizing=large,scope='Pure global process with all persistent degrees counted. Rank lower bound, not thermal heat or entropy-production law.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(len(rows),len(large))
if __name__=='__main__':main()
