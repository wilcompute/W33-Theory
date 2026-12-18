"""Grover walk at a simplex, physical clock interval 1/5."""
import numpy as np,json
from pathlib import Path
data=json.loads(Path(__file__).with_name('toe_20261218_causal.json').read_text())
assert len(data['edges'])==216
# Orthogonal realization of the universal Gram matrix in the time-orthogonal plane.
S=np.sqrt(6/5)*(np.eye(5)-np.ones((5,5))/5)
assert np.allclose(S@S.T,6/5*np.eye(5)-6/25)
C=2*np.ones((5,5))/5-np.eye(5)
out=[]
for v in [S[0],S[0]-S[1],S[0]+S[1]]:
    v=v/np.linalg.norm(v)
    m2=np.mean((S@v)**2)
    m4=np.mean((S@v)**4)
    assert np.isclose(m2,6/25)
    for r in [.2,.05,.01]:
        z=np.exp(1j*r*S@v)
        D=np.diag(z)
        U=np.block([[np.zeros_like(C),D@C],[D.conj()@C,np.zeros_like(C)]])
        assert np.allclose(U.conj().T@U,np.eye(10))
        theta=np.arccos(abs(z.mean()))
        for h in (1,-1):
            for a in (1,-1):
                assert np.min(abs(np.linalg.eigvals(U)-h*np.exp(1j*a*theta)))<1e-9
        assert abs((theta**2-m2*r*r)/r**4-(m2*m2-m4)/12)<.0001
    out.append(dict(speed_squared=float((5*theta/r)**2),quartic=float(25*(m2*m2-m4)/12)))
print(out)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(axes=out,limit=6,step_speed_squared=24),indent=2)+'\n')
