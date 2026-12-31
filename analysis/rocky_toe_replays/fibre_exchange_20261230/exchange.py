"""Exchange-driven graph toy with a one-record sector, three-qubit real amplitude pulses."""
from fibre import np,json,solve
from hopf import octprod
from itertools import product
from scipy.sparse.csgraph import shortest_path
I=np.eye(8)
L=np.array([octprod(np.broadcast_to(e,I.shape),I).T for e in I[1:]])
def label(M):
    col=np.arange(8)
    dest=abs(M).argmax(0)
    signs=M[dest,col]
    code=int(dest[0])
    assert np.array_equal(dest,col^code) and np.array_equal(M,I[:,col^code]*signs)
    return dict(xor=code,negative_inputs=col[signs<0].tolist())
def rotate(x,y,step):
    g=x@y
    a=(L@x)@y
    a/=np.linalg.norm(a)
    ep=np.exp(-2*step)
    half=np.arctan2(np.sqrt(1-g),np.sqrt(1+g))
    theta=half-np.arctan(ep*np.tan(half))
    return np.cos(theta)*x+np.sin(theta)*(a@L.reshape(7,64)).reshape(8,8)@x
def test(seed,events=3000):
    X,w,_=solve(.1,np.zeros(720))
    rng=np.random.default_rng(seed)
    mask=np.eye(120,dtype=bool);mask[tuple(w.E.T)]=True;mask|=mask.T.copy()
    D=shortest_path(mask,directed=False,unweighted=True)
    t=np.zeros(120,int);born=lost=count=0;error=0.
    # A scheduled attempt is made at a sampled site, with a random direct peer.
    # Only failures actuate an update. One additional friend of a friend is eligible.
    timeline=[]; initial=mask.copy()
    for k in range(events):
        i=int(rng.integers(120)); peers=np.flatnonzero(mask[i]);peers=peers[peers!=i]
        if not len(peers):continue
        j=int(rng.choice(peers))
        t[i]=t[j]=max(t[i],t[j])+1
        if rng.random()>(1-X[i]@X[j])/2:continue
        count+=1
        x,y=X[[i,j]]
        dt=.25
        X[i],X[j]=rotate(x,y,dt),rotate(y,x,dt)
        z=x+np.tanh(dt)*y
        error=max(error,np.linalg.norm(X[i]-z/np.linalg.norm(z)))
        # Exchange neighbour labels and compare affected candidates.
        contacts=np.flatnonzero(mask[i]|mask[j])
        for a in (i,j):
            for b in contacts:
                if a==b:continue
                # Reading a candidate record consumes an additional causal event.
                t[a]=t[b]=max(t[a],t[b])+1
                g=X[a]@X[b]
                if mask[a,b] and g<.70:
                    mask[a,b]=mask[b,a]=False;lost+=1
                elif not mask[a,b] and g>.73:
                    mask[a,b]=mask[b,a]=True;born+=1
        timeline.append(int(t.max()))
    assert error<1e-10 and np.all(np.diff(timeline)>=0)
    return dict(seed=seed,attempts=events,acted=count,births=born,ends=lost,
                max_depth=int(t.max()),longest_new_edge_in_original_hops=float(D[mask].max()),
                final_edges=int((mask.sum()-120)//2),pulse_error=float(error))
if __name__=='__main__':print(json.dumps(dict(gates=[label(m) for m in L],trials=[test(s) for s in range(3)]),indent=2))
