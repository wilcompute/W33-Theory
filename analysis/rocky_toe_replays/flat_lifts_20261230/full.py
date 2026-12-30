"""Match every edge through unit records, then measure unprojected deficits."""
from lift import np,json,setup,Path
def solve(t,b):
    X,w,A,blocks=setup();i,j=w.E.T
    d=json.loads(Path(__file__).with_name('witness.json').read_text())
    y=np.array(d['Y'])/1e12;u=np.array(d['u']).reshape(120,4)/1e12
    J,_=blocks(y)
    right=np.linalg.pinv(np.c_[A,J])
    base=(X[i]*X[j]).sum(1); goal=base-t*t*b
    hist=[]
    for k in range(60):
        Z=np.c_[X+t*t*u,t*y]
        Z/=np.linalg.norm(Z,axis=1)[:,None]
        G=(Z[i]*Z[j]).sum(1)
        err=(G-goal)/(t*t)
        hist.append(np.linalg.norm(err))
        if hist[-1]<5e-11:break
        adj=(right@err).reshape(2,120,4)
        u+=adj[0];y+=adj[1]
    goal_gap=w.gap(np.arccos(goal));gap=w.gap(np.arccos(G))
    assert np.isfinite(gap).all() and abs(G-goal).max()<2e-12
    return Z,w,dict(t=t,target=float(np.linalg.norm(t*t*b)),steps=len(hist),
        gram_max=abs(G-goal).max(),gap_max=abs(gap-goal_gap).max(),
        gap_norm=np.linalg.norm(goal_gap),min_eig=np.linalg.eigvalsh(Z.T@Z)[0],
        hidden_max=np.linalg.norm(Z[:,4:],axis=1).max())
def tests():
    b=np.random.default_rng(47).normal(size=720)
    b/=np.linalg.norm(b)
    return [solve(t,v)[2] for t in (.1,.05) for v in (0*b,.001*b,np.ones(720)*.00001)]
if __name__=='__main__':print(json.dumps(tests(),indent=2))
