"""Distinguish tick direction, energy filling and gauge handedness."""
import numpy as np
from matter import X,Y,Z

def hand(v):
    return int(round(np.trace(v[0]@v[1]@v[2]).imag/2))

def test():
    # q is the R clock sign. F matters with -q on the first face.
    rows = []
    for q in (1,-1):
        lab = [-q*g for g in (X,Y,Z)]
        tick = [q*g for g in lab]
        # Hole convention uses -h(-k)^T and opposite charge.
        canonical = lab if q==1 else [g.T for g in lab]
        charge = q
        assert hand(tick)==hand(canonical)==-1
        rows.append([q,hand(lab),hand(tick),hand(canonical),charge])
    for power in (1,3):
        assert sum(r[3]*r[4]**power for r in rows)==0
    # In common tick basis h, lab generators are q h, fixed beta>0, mu=0.
    E = np.array([-1.,1.])
    fills = []
    for beta in (1.,4.,12.):
        a = 1/(1+np.exp(beta*E))
        b = 1/(1+np.exp(-beta*E))
        assert np.allclose(a+b,1)
        fills.append([beta,float(E@a),float(E@b)])
    return dict(chiralities=rows,energies=fills)

if __name__=='__main__':
    print(test())
