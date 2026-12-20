"""The unweighted nearest shell on the isolated class resolves both matter bands."""
from transition_net import *
def run():
    y=cloud();w=np.r_[1,1,1,np.full(24,2)]
    t=y*w@y.T;z=y[~(t==7).any(1)]
    a=z*w@z.T;A=(a==5).astype(np.int64);I=np.eye(128,dtype=np.int64)
    assert (A.sum(1)==26).all()
    spectra={-6:15,-2:76,2:12,6:16,10:4,14:4,26:1}
    for k,m in spectra.items():
        P=I;d=1
        for j in spectra:
            if j!=k:P=P@(A-j*I);d*=k-j
        assert np.array_equal(A@P,k*P) and P.trace()==d*m
    X=z[:,7:]
    assert np.array_equal(A@X,X*np.r_[np.full(4,14),np.full(16,6)])
    assert np.array_equal(X.T@X,np.diag([32]*4+[16]*16))
    R=(A-6*I)@(A-14*I)
    assert not (R@X).any()
    # robustness of a fixed graph filter to independent edge deletion
    rng=np.random.default_rng(382);out=[];U=X/np.linalg.norm(X,axis=0)
    for e in [.001,.01,.03,.05]:
        overlap=[];gaps=[]
        for _ in range(50):
            a=np.triu((rng.random(A.shape)>e)*A,1);a+=a.T
            w,v=np.linalg.eigh(a)
            p=(w-6)*(w-14);ix=np.argsort(abs(p))
            overlap.append(float(np.linalg.norm(U.T@v[:,ix[:20]])**2/20))
            gaps.append(float(abs(p[ix[20]])-abs(p[ix[19]])))
        out.append(dict(delete=e,mean_overlap=np.mean(overlap),worst=min(overlap),median_abs_gap=np.median(gaps)))
    return dict(eigenvalues=spectra,shell_sizes=layers(A.astype(bool)),penalty_gap=min(((k-6)*(k-14))**2 for k in spectra if k not in (6,14)),stress=out)
if __name__=='__main__':print(json.dumps(run(),indent=2))
