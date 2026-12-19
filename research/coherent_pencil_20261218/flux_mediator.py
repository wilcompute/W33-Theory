"""Conditional flux selection for the Pass 13000 shapes, without fitting angles."""
import numpy as np,json
from pathlib import Path
from scipy.optimize import minimize_scalar
from tangent import columns
def test(x):
    a,b,f=x[:3]
    r=f*np.tan(a)*np.tan(b)
    assert 0<r<1
    def energy(phi,offset=0,pair=0):
        W=columns(x[:3],phi)
        u,v,w=W.T
        state=np.kron(np.kron(u,v),w).reshape(3,3,3)
        T=np.vdot(state,state.transpose(2,0,1))
        D=abs(u.conj()@w)**2
        # Cyclic permutation and pair swap measured on the ray product.
        assert np.allclose(D,np.vdot(state,state.transpose(2,1,0)))
        return -T.imag**2/(D+offset)+pair*D
    def angle(o,p):
        z=minimize_scalar(lambda h:energy(h,o,p),bounds=(0,np.pi),method='bounded',options={'xatol':1e-12})
        return np.degrees(z.x)
    predicted=angle(0,0)
    assert abs(predicted-np.degrees(np.arccos(-r)))<1e-5
    return dict(predicted=predicted,bare_gap_point_one=angle(.1,0),pair_plus_001=angle(0,.01),
        pair_minus_001=angle(0,-.01))
if __name__=='__main__':
    rows=json.load(open(Path(__file__).resolve().parents[2]/'data/toe_pass13000_flux.json'))
    out={k:test(rows[k]['x']) for k in ('12','3')}
    assert all(abs(out[k]['predicted']-rows[k]['rule_angle'])<1e-5 for k in out)
    print(json.dumps(out,indent=2))
