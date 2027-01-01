from gauge import left
from census import *
def minors(A):
    return (np.roll(np.roll(A,1,-2),1,-1)*np.roll(np.roll(A,-1,-2),-1,-1)-np.roll(np.roll(A,1,-2),-1,-1)*np.roll(np.roll(A,-1,-2),1,-1))
def cert(q):
    D=axes(q)[12:]
    h=np.vstack([np.eye(3),(np.eye(3)+np.roll(np.eye(3),1,axis=0))])
    M=D[:,None,None].transpose(0,1,2,4,3)@np.array([Y(x) for x in h])@D[None,:,None]
    t=M[:,:,:3].reshape(12,12,3,9)
    m=minors(M).reshape(12,12,6,9)
    m[:,:,3:]=(m[:,:,3:]-m[:,:,:3]-np.roll(m[:,:,:3],1,axis=2))/np.sqrt(2)
    R=np.zeros((12,12,9,3,3),complex)
    for k in range(3):
        R[...,k,k]=m[:,:,k]
        R[...,k,k-1]=R[...,k-1,k]=m[:,:,k+3]/np.sqrt(2)
    L=R.reshape(12,12,27,3)
    ev,V=np.linalg.eigh(t.conj()@t.swapaxes(-1,-2))
    h=V[...,-1]
    U,S,_=np.linalg.svd((h[...,None]*t).sum(2).reshape(12,12,3,3))
    V=U[:,:,None].conj().swapaxes(-1,-2)@U[:,None,:]
    J=(V[...,0,0]*V[...,1,1]*V[...,0,1].conj()*V[...,1,0].conj()).imag
    bestT=ev[...,-1]
    same=np.equal.outer(np.arange(12)//6,np.arange(12)//6)
    cross_bound=np.linalg.svd(L[~same],compute_uv=False)[:,0]**2
    # Same-basis minors have the form a h_i^2 + b h_j h_k in that basis.
    # Bound their squared moduli by a quadratic in p_i=abs(h_i)^2.
    bounds=[]
    for p in [2,3]:
        b=B[p]
        H=b.T@np.array([Y(x) for x in b.T])@b
        for d,e in product(permutations([1,q,q*q]),repeat=2):
            F=H*np.array(d)[None,:,None]*np.array(e)
            A=minors(F).reshape(3,9)
            C=(minors(np.roll(F,1,0)+np.roll(F,2,0))-np.roll(minors(F),1,0)-np.roll(minors(F),2,0)).reshape(3,9)
            assert np.all((abs(A)>1e-10).sum(0)==1)
            assert np.array_equal(abs(A)>1e-10,abs(C)>1e-10)
            aa,cc,ac=[z.sum(1) for z in [abs(A)**2,abs(C)**2,abs(A*C)]]
            bounds.append([max(aa),max((cc+ac.sum()-ac)/2)])
    bb=np.max(bounds,axis=0)
    win=np.isclose(bestT,bestT.max(),rtol=1e-10)
    assert win.sum()==12 and np.all(same[win])
    loss=(S**2*np.roll(S**2,1,axis=2)).sum(-1)
    assert max(bb[1],max(cross_bound))<bb[0]
    assert np.allclose(loss[win],bb[0])
    assert np.allclose(abs((h[win]@vac.conj().T)).max(1),1)
    assert np.allclose(S[win],np.sqrt([91/3,91/3,67/3])*np.array([1,q**2,q**4]))
    # Constrain one right clock to the conjugate basis. Optimize trace only.
    other=(~same)&np.isclose(bestT,bestT[~same].max(),rtol=1e-10)
    pair=win[:,:,None]&other[:,None,:]
    a=abs(V[pair][:,::-1,::-1])
    assert np.allclose(a,a[0]) and np.allclose(abs(J[pair]),abs(J[pair][0]))
    ix=np.argwhere(pair)[0];i,j,k=ix
    K=D[:,None]@D[None,:]-D[None,:]@D[:,None]
    gap=(abs(K)**2).sum((-1,-2))
    assert np.allclose(gap[same],0) and np.ptp(gap[~same])<1e-10 and gap.max()>0
    conflict=gap[:,:,None]+gap[:,None,:]+gap[None,:,:]
    anti=np.isclose(conflict,conflict.max())
    score=bestT[:,:,None]+bestT[:,None,:]
    opt=anti&np.isclose(score,np.max(score[anti]),rtol=1e-10)
    assert np.array_equal(opt,pair|pair.swapaxes(1,2))
    assert np.all(abs(J[opt])>1e-12)
    heights=np.stack([h[i,j],h[i,k]])
    assert np.linalg.matrix_rank(heights)==2
    assert all(left(h[a,b],h[a,c])==12 for a,b,c in np.argwhere(opt))
    assert np.array_equal(win,np.isclose(ev[...,-1],bestT.max(),rtol=1e-11))
    assert np.all(ev[...,-1]-ev[...,-2]>1e-8)
    cutoff=(bestT.max()-bestT[other].max())/(2*gap.max())
    return dict(threshold=cutoff,q=q,anti_minima=int(opt.sum()),commutator_norm_sq=gap.max(),trace_max=bestT.max(),minor_max=bb[0],mixed_coefficient_max=bb[1],opposite_bound=max(cross_bound),
      winners=int(win.sum()),aligned_ratios=(S[win][0]/S[win][0,0]).tolist(),frustrated_pairs=int(pair.sum()),
      forced_J_abs=float(abs(J[pair][0])),forced_CKM=a[0].tolist(),forced_ratios=(S[i,k]/S[i,k,0]).tolist(),
      height_overlap_sq=float(abs(np.vdot(h[i,j],h[i,k]))**2))
if __name__=='__main__':print(cert(1/3))
