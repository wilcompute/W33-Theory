"""Confront the Pass 13014 matrix targets with one and two steps on the smooth orbit."""
import numpy as np,itertools,json
from pathlib import Path
def run():
    B=np.array([z['block'] for z in json.load(open('shell_selector.json'))['shells']])
    D=np.array([[-10,-1,6],[-1,4,3],[6,3,6]])
    assert not (B*D).sum((1,2)).any()
    def rank(A):return int(np.linalg.matrix_rank(np.reshape(A,(-1,9))))
    sym=[(b@c+c@b) for b,c in itertools.combinations_with_replacement(B,2)]
    skew=[b@c-c@b for b,c in itertools.combinations(B,2)]
    assert (rank(B),rank(sym),rank(skew))==(5,6,3)
    # Exact obstruction on the diagonal in the marked contrast basis.
    base=Path('../../data/toe_pass13014_joint_fit.json')
    if not base.exists():base=Path('data')/base.name
    rows=[]
    V=np.array([[a[1,2],a[2,0],a[0,1]] for a in skew if np.any(a)])
    V=V/np.linalg.norm(V,axis=1)[:,None]
    for f in json.loads(base.read_text()):
        if 'y' not in f:continue
        y=np.array(f['y'])
        S=np.exp(y[:3]-y[0])*np.r_[1,f['q'][2]]
        a=y[4:7]**3;a/=np.linalg.norm(a)
        residual=min(abs(np.dot(D.diagonal(),p)) for p in itertools.permutations(S))/(np.linalg.norm(D)*np.linalg.norm(S))
        cos=max(np.max(abs(V@np.array(p))) for p in itertools.permutations(a))
        # include sign conventions
        cosfree=max(np.max(abs(V)@np.array(p)) for p in itertools.permutations(abs(a)))
        rows.append(dict(chi2=f['chi2'],min_relative_residual=float(residual),
                    angle=float(np.degrees(np.arccos(cos))),angle_free_sign=float(np.degrees(np.arccos(cosfree)))))
    return dict(rank=[5,6,3],normal=D.tolist(),min_residual=min(x['min_relative_residual'] for x in rows),rows=sorted(rows,key=lambda z:z['chi2']))
if __name__=='__main__':print(json.dumps(run(),indent=2))