"""Action of the signed stabilizer on both projective ruling coordinates."""
from ruling_orbits import schreier
from segre_curve import frame
import itertools,numpy as np,json
def run():
    T,H,key=schreier(True)
    p=np.array(json.load(open('ruling_orbits.json'))['smooth'][1]['rep'])
    P=np.eye(8,dtype=int)[abs(p)-1]*np.sign(p)[:,None]
    V=frame()
    def action(h):
        b=(V.conj().T@h@V/2).reshape(2,4,2,4).transpose(0,2,1,3).reshape(4,16)
        assert np.linalg.matrix_rank(b)==1
        m=b[:,np.argmax(np.linalg.norm(b,axis=0))]
        return tuple(m/m[np.flatnonzero(m)[0]])
    stab=[h for h in H if key(h@P)==key(P)]
    group={(action(h),action(P.T@h@P)) for h in stab}
    def mat(v):return np.array(v).reshape(2,2)
    def square(m):return np.allclose(m@m,np.eye(2)*(m@m)[0,0])
    def fixed(a,b):
        # fixed eigenlines [s:t] with x=t/s
        def lines(m):
            if np.allclose(m,m[0,0]*np.eye(2)):return None
            return np.linalg.eig(m)[1].T
        c,d=map(lines,[a,b])
        if c is None or d is None:return True
        return any(abs(t*t*v*u-t*t*u*u+s*s*v*v+s*s*v*u)<1.e-8 for (s,t),(u,v) in itertools.product(c,d))
    def mark(a,b):return abs(a[1,0])+abs(b[1,0])<1e-8
    free=[];marked=0
    for a,b in sorted(group,key=str):
        A,B=mat(a),mat(b)
        marked+=int(mark(A,B))
        if square(A) and square(B) and not fixed(A,B):
            free.append([str(A.tolist()),str(B.tolist())])
    return dict(stabilizer=len(stab),effective=len(group),mark_stabilizer=marked,free_involutions=free)
if __name__=='__main__':print(json.dumps(run(),indent=2))