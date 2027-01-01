"""Robust causal-cut dimension witness, physical stabilizer-test operators."""
from pathlib import Path
import json,itertools as it
from fractions import Fraction as F
from math import ceil,log
import numpy as np
from causal_pascal import weyl,points,partial,symp

def main():
    q=3;n=4;E=np.eye(8,dtype=int)
    # Cross-only stabilizer states; each represents the required memory normal form
    # under a local Clifford change on each Choi-time block.
    forms={
      (0,1):np.array([E[1]+E[7]]),
      (0,2):np.array([E[1]+E[4]+E[6],E[3]+E[5]-E[7]]),
      (1,0):np.array([E[0]+E[6],E[1]-E[7]])
    }
    out=[]
    for (e,c),G in forms.items():
        G%=q;k=2*e+c;assert len(G)==k
        W=sum(weyl(v,q) for v in points(k,q)@G%q)/q**k
        assert np.max(abs(W@W-W))<1e-12
        rank=int(round(np.trace(W).real));assert rank==q**(4-k)
        rho=W/rank
        Rwhite=np.eye(q**4)/(q**4)
        ideal=float(np.trace(W@rho).real);assert abs(ideal-1)<1e-12
        white=float(np.trace(W@Rwhite).real);assert abs(white-q**(-k))<1e-12
        D=q**(e+c)-1
        limit=F(D,q**(e+c))
        critical=(1-limit)/(1-F(1,q**k))
        eta=critical/2
        # Evaluate exact witness with controlled white noise; show general bound
        # if calibrated label probabilities uniform; for nonuniform p_max use
        # measured upper bound D*p_max/q^e instead.
        scores=[]
        for f in (F(0),critical/2,critical,3*critical/2):
            state=float(1-f)*rho+float(f)*Rwhite
            score=float(np.trace(W@state).real)
            exact=1-f*(1-F(1,q**k))
            assert abs(score-float(exact))<1e-12
            pmax=F(1,q**c)
            scores.append(dict(noise=str(f),witness=str(exact),excludes_dimension_D=exact>limit))
        # Toroidal-style product-measurement estimate: draw each stabilizer
        # term uniformly and evaluate real eigenvalue product in [-1,1].
        margin=float((1-eta*(1-F(1,q**k)))-limit)
        shots=ceil(2*log(40)/margin**2)
        out.append(dict(e=e,c=c,excluded_dimension=D,bound=str(limit),white_noise_score=str(F(1,q**k)),
                  max_noise_for_exclusion=str(critical),half_threshold_noise=str(eta),
                  trials_two_sided_95pct_Hoeffding=shots,controls=scores))
    # Explicit saturating generic tests for the *relaxed* bound: uniform C
    # classical labels, prior quantum reference may be supported on a proper
    # subspace. These are dimension witnesses not a claim that every process
    # is simulated by a smaller memory at the threshold.
    relax=[]
    for d,C,D in [(3,1,2),(1,9,8),(3,3,8),(3,3,5)]:
        allocation=[min(d,max(0,D-i*d)) for i in range(C)]
        score=sum(F(a,d) for a in allocation)/C
        assert score==F(D,d*C)
        relax.append(dict(quantum_reference_dim=d,uniform_labels=C,retained_dim=D,allocated_support=allocation,relaxed_saturating_score=str(score)))
    result={'test_operators':out,'relaxed_saturators':relax,
        'note':'No external process-side record bypasses memory cut. A tester may save earlier readout for joint statistics but not feed it into process. Dimension bound pmax*D/d, with uniform label pmax=1/C; noisy label calibration must use upper pmax.'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(result)
if __name__=='__main__':main()
