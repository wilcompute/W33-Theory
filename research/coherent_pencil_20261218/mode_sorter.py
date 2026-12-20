"""Compile the 128-port spectral readout into parallel signed balanced two-mode gates."""
from transition_net import *
def build():
    y=cloud();w=np.r_[1,1,1,np.full(24,2)];z=y[~(y*w@y.T==7).any(1)]
    A=z*w@z.T==5;X=z[:,7:]
    groups=defaultdict(list)
    for n,x in enumerate(z[:,11:]):
        i,j=map(int,np.flatnonzero(x))
        groups[i,j].append((int(x[i]),int(x[j]),n))
    assert len(groups)==32
    layers=[[] for _ in range(5)]
    for g in groups.values():
        a,b,c,d=[v[2] for v in sorted(g)]
        layers[0].extend([(a,b,1),(c,d,1)])
        layers[1].extend([(a,c,1),(b,d,1)])
    def layer(M,steps,noise=None):
        assert len({v for i,j,s in steps for v in (i,j)})==2*len(steps)
        for i,j,s in steps:
            a,b=M[i].copy(),M[j].copy()*s
            M[i]=(a+b)/np.sqrt(2);M[j]=(a-b)/np.sqrt(2)
        if noise is not None:
            rng,sigma,eta=noise
            sel=[v for i,j,s in steps for v in (i,j)]
            M[sel]*=np.sqrt(eta)*np.exp(1j*rng.normal(0,sigma,(len(sel),1)))
    M=X.astype(float)
    for L in layers[:2]:layer(M,L)
    assert np.max((abs(M)>1e-8).sum(1))==1
    for level in range(2,5):
        for x in M.T:
            a=np.flatnonzero(abs(x)>1e-8)
            if len(a)==1:continue
            for i,j in a.reshape(-1,2):
                layers[level].append((int(i),int(j),int(np.sign(x[i]*x[j]))))
        layer(M,layers[level])
    ports=np.argmax(abs(M),axis=0)
    U=np.eye(128)
    for L in layers:layer(U,L)
    V=X/np.linalg.norm(X,axis=0)
    phases=np.sign((U[ports]@V).diagonal())
    assert np.allclose(U[ports]*phases[:,None],V.T)
    assert np.allclose(U@U.T,np.eye(128))
    assert np.allclose(U[ports]@A,np.r_[np.full(4,14),np.full(16,6)][:,None]*U[ports])
    rng=np.random.default_rng(786);trials=[]
    for _ in range(256):
        B=V.astype(complex)
        for L in layers:layer(B,L,(rng,.01,.999))
        trials.append(abs(B[ports].diagonal())**2)
    return dict(layers=layers,counts=list(map(len,layers)),ports=ports.tolist(),phases=phases.tolist(),
                mean_correct=np.mean(trials,axis=0).tolist())
if __name__=='__main__':print(json.dumps(build(),indent=2))
