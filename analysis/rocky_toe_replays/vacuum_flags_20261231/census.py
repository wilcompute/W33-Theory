from vacuum import *
def axes(q=1/3):
    return np.array([b@np.diag(d)@b.conj().T for b in B for d in permutations([1,q,q*q])])
def census(q=1/3):
    D=axes(q)
    H=np.array([Y(h) for h in vac])
    R=D[:,None,None].transpose(0,1,2,4,3)@H@D[None,:,None]
    U,S,_=np.linalg.svd(R)
    P=S**2
    T=P.sum(-1)
    C=(P*np.roll(P,1,axis=-1)).sum(-1)
    # Are the six alignments stationary after feedback at every Euclidean momentum?
    stat=np.ones_like(T,dtype=bool)
    for t in (1.,2.):
        W=R@np.linalg.inv(R.conj().swapaxes(-1,-2)@R+t*np.eye(3))
        g=np.stack([np.einsum('abkij,abij->abk',W.conj(),D[:,None].transpose(0,1,3,2)@Y(e)@D[None,:]) for e in np.eye(3)],axis=-1)
        stat&=np.linalg.norm(g-(g*vac).sum(-1)[...,None]*vac.conj(),axis=-1)<1e-8
    winners=(T>=T.max()-1e-9)&(C>=C.max()-1e-9)
    pareto=np.ones_like(T,dtype=bool)
    for x,y in np.unique(np.round(np.stack([T.flatten(),C.flatten()],axis=1),8),axis=0):
        pareto&=~((x>=T-1e-7)&(y>=C-1e-7)&((x>T+1e-7)|(y>C+1e-7)))
    def pairs(mask):
        N=cp=zero=0;maxJ=0.
        for u,m in zip(U,mask):
            L=u[m]
            if not len(L):continue
            V=L[:,None].conj().swapaxes(-1,-2)@L[None,:]
            J=abs((V[...,0,0]*V[...,1,1]*V[...,0,1].conj()*V[...,1,0].conj()).imag)
            N+=J.size;cp+=np.sum(J>1e-9);zero+=np.sum(abs(V).min(axis=(-2,-1))<1e-8)
            maxJ=max(maxJ,J.max())
        return [int(N),int(cp),int(zero),float(maxJ)]
    return dict(q=q,extrema=[float(T.max()),float(C.max())],stationary=int(stat.sum()),pareto=int(pareto.sum()),
      s1s3_min=float((S[:,:, :,2]/S[:,:,:,0]).min()),all_pairs=pairs(T>0),stationary_pairs=pairs(stat),
      competitive_pairs=pairs(pareto),winner_spectra=np.unique(np.round(S[pareto],9),axis=0).tolist())
