"""Full matrix completion of a one-coordinate spatial diffeomorphism test."""
from pathlib import Path
import numpy as np,json
def run(N):
    k=np.arange(-(N//2),N//2+1)
    a=2*np.pi/N
    def L(m):
        return np.roll(np.diag(np.sin(a*(k+m/2))/a),m,axis=0)
    def comm(A,B):return A@B-B@A
    def defect(m,n):
        return comm(L(m),L(n))-(n-m)*L(m+n)
    core=abs(k)<=2
    for m in range(-3,4):
        assert np.allclose(L(m).T,L(-m))
    D=defect(1,-1)
    # L_1 raises H on interior, fails on wrapping link.
    E=defect(0,1)
    H=L(0)
    A=L(1)
    def ip(U,V):return np.sum(U*V)
    assert np.isclose(ip(H,D)-ip(E,A),ip(A,A)+2*ip(H,H))
    assert np.linalg.norm(D)+np.linalg.norm(E)>0
    F=defect(2,-1)
    triple=comm(L(1),comm(L(2),L(-1)))+comm(L(2),comm(L(-1),L(1)))+comm(L(-1),comm(L(1),L(2)))
    assert abs(triple).max()<1e-8
    # No zero-extension boundary. There is a second low scale around pi.
    return dict(N=N,core=float(abs(F[:,core]).max()),full=float(abs(F).max()),
        threshold_count=int(sum(abs(H.diagonal())<.75)),relative=float(np.linalg.norm(D)/np.linalg.norm(H)))
rows=[run(n) for n in [17,33,65,129,257]]
print(rows)
Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
