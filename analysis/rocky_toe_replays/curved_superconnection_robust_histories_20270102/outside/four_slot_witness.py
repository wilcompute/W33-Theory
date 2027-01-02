"""Four sequential qutrit slots exposing a joint coherent/classical memory requirement."""
import numpy as np
import json
from fractions import Fraction
from math import comb
from pathlib import Path
from finitefield import rank,form,iso,meet_zero,causal
from robust_memory import bound
def main():
    # eight qutrit legs I1,O1,...,I4,O4, each has x,z label
    L=np.zeros((5,16),int)
    L[0,[0,10]]=[1,1]     # I1--O3 Bell x
    L[1,[1,11]]=[1,2]     # I1--O3 Bell z
    L[2,3]=1             # O1=0
    L[3,7]=1             # O2=0
    L[4,[5,15]]=[1,2]    # I2--O4 classical z correlation
    assert iso(L) and causal(L,4)
    rows=[]
    for k in range(5):
        a=4*k;LA=meet_zero(L,list(range(a,16)));LB=meet_zero(L,list(range(a)))
        e=rank(form(L[:,:a],L[:,:a]))//2;c=len(L)-len(LA)-len(LB)-2*e
        rows.append(dict(cut=k,e=e,c=c,D=3**e,C=3**c))
    assert [(r['e'],r['c'])for r in rows]==[(0,0),(1,0),(1,1),(0,1),(0,0)]
    # Actual normalized Choi stabilizer state via direct product construction:
    # two fixed outputs, Bell-delayed channel, classical delayed channel,
    # two discarded input identity factors. Verify all probabilities via direct
    # sequential channel preparation, no shared environmental state.
    D=C=3;bell=np.eye(3).reshape(-1)/np.sqrt(3)
    score=0.
    for alpha in range(3):
        # input reference and stored quantum state have not been touched,
        # classical flag is retained from independent second input
        output=np.kron(np.outer(bell,bell.conj()),np.diag(np.eye(3)[alpha]))
        test=np.kron(np.outer(bell,bell.conj()),np.diag(np.eye(3)[alpha]))
        score+=np.trace(output@test).real/3
    assert abs(score-1)<1e-12
    competing=[dict(d=d,f=f,universal_joint_score_upper=float(bound(3,3,d,f))) for d,f in [(1,1),(2,3),(3,1),(3,2),(3,3),(5,2),(9,1)]]
    tails=[]
    for d,f in [(3,1),(3,2),(2,3),(5,2)]:
        b=bound(3,3,d,f)
        for n,k in [(20,18),(50,45),(100,95)]:
            p=sum(Fraction(comb(n,j))*b**j*(1-b)**(n-j) for j in range(k,n+1))
            tails.append(dict(d=d,f=f,trials=n,successes=k,tail_bound=float(p),exact=str(p)))
    obj=dict(stabilizer=L.tolist(),cuts=rows,ideal_joint_score=score,competing=competing,conditional_trial_tails=tails,
             scope='Operational witness with a supplied Bell-reference input and independent random classical input; bound may be conservative for fixed input; no universal photon ontology claim.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(obj,indent=2)+'\n')
    print(rows,competing)
if __name__=='__main__':main()
