"""Two-edge descent and neutral moves from the heat bath witness."""
from toe_20261218_anneal import B,weights,np,json,Path
f=Path(__file__).with_name('toe_20261218_anneal.json')
x=np.ones(216,dtype=int)
x[json.loads(f.read_text())['negative']]=-1
rng=np.random.default_rng(177)
inc=[np.flatnonzero((B==i).any(1)) for i in range(216)]
pairs=np.array([(i,j) for i in range(216) for j in range(i)])
a,b=pairs.T
ids=np.zeros((216,216),int)
ids[a,b]=ids[b,a]=np.arange(len(a))
u,v=np.triu_indices(4,1)
keys=ids[B[:,u],B[:,v]].ravel()
def cost(x):
    w=weights*np.prod(x[B],1)
    h=w[np.array(inc)].sum(1)
    d=h[a]+h[b]-2*np.bincount(keys,weights=np.repeat(w,6),minlength=len(a))
    return int((4320-w.sum())//2),np.r_[h,d].astype(int)
z=x.copy()
best=cost(z)[0]
for k in range(6000):
    E,d=cost(x)
    if E<best:
        best=E
        z=x.copy()
    if k%30==29 or d.min()>0:
        x=z.copy()
        x[rng.choice(216,rng.integers(3,15),replace=False)]*=-1
    else:
        j=rng.choice(np.flatnonzero(d==d.min()))
        x[j if j<216 else pairs[j-216]]*=-1
E,d=cost(z)
w=weights*np.prod(z[B],1)
out=dict(loss=E,negative=np.flatnonzero(z<0).tolist(),heavy=int((w==-4).sum()),unit=int((w==-1).sum()),min_gap=int(d.min()),neutral=int((d==0).sum()),signed_squares=np.sign(w).astype(int).tolist())
print(E,out['heavy'],out['unit'],d.min(),out['neutral'])
Path(__file__).with_suffix('.json').write_text(json.dumps(out)+'\n')
