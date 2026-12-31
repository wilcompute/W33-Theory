"""One fixed tick using the earlier six-state bank, conditional rotations and a local shift."""
from pathlib import Path
import sys,itertools,json
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'fibre_exchange_20261230'))
from exchange import L,np
def test(N=17):
    me=[-1,0,1,1,2,3]
    states=list(itertools.product(range(3),range(6)))
    gate={(0,2):(1,1),(2,2):(1,4),(1,2):(0,4),(0,1):(1,0),(0,4):(1,2),
          (2,1):(1,3),(2,4):(1,5),(1,1):(0,2),(1,4):(2,2)}
    def energy(x):return x[0]+me[x[1]]
    for E in sorted(set(map(energy,states))):
        c=[x for x in states if energy(x)==E]
        gate.update(zip([x for x in c if x not in gate],[x for x in c if x not in gate.values()]))
    mu=.37; I=np.eye(8)
    A=np.diag([1,-1]*4)
    # Odd XOR indices anticommute with A.
    def rot(a):return np.cos(mu)*I+np.sin(mu)*L[a-1]
    R=[rot(1),rot(3),rot(5)]
    active={gate[s,2]:s for s in range(3)}
    W=np.zeros((144,144))
    for x,y in gate.items():
        B=A if x[1]==2 else R[active[x]]@A if x in active else I
        assert np.allclose(B@B,I)
        W[8*states.index(y):8*states.index(y)+8,8*states.index(x):8*states.index(x)+8]=B
    E=np.repeat(list(map(energy,states)),8)
    assert np.max(abs(W.T@W-np.eye(144)))<1e-12 and np.max(abs(W*E-W*E[:,None]))==0
    init=np.zeros((N,144))
    ready=[8*states.index((s,2)) for s in range(3)]
    for k in ready:init[0,k]=1/np.sqrt(3)
    dirs=np.array([1,-1]*4)
    def tick(z):
        p=z@W.T
        for k in ready:
            for j,d in enumerate(dirs):p[:,k+j]=np.roll(p[:,k+j],d)
        return p
    f=init.copy();ideal=np.zeros((3,N,8));ideal[:,0,0]=1/np.sqrt(3)
    rows=[]
    for step in range(1,9):
        mid=tick(f);f=tick(mid)
        for s in range(3):
            ideal[s]=ideal[s]@R[s].T
            for j,d in enumerate(dirs):ideal[s,:,j]=np.roll(ideal[s,:,j],d)
        actual=np.array([f[:,k:k+8] for k in ready])
        a=actual.reshape(3,-1)
        ev=np.linalg.eigvalsh(a@a.T)
        ev=ev[ev>1e-13]
        assert abs(actual-ideal).max()<1e-13 and abs((actual**2).sum()-1)<1e-12
        assert abs((f*f*E).sum()-2)<1e-12
        probs=(f*f).sum(1)
        outside=np.minimum(np.arange(N),N-np.arange(N))>step
        assert probs[outside].sum()==0
        rows.append([step,float(-ev@np.log2(ev)),float(probs[step]+probs[-step]),float(abs(actual-ideal).max())])
    return dict(columns=['cycles','label_entropy_bits','front_probability','cycle_error'],rows=rows)
if __name__=='__main__':print(json.dumps(test(),indent=2))
