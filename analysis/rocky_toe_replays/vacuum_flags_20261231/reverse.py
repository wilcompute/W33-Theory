from vacuum import *
def test():
    D=[]
    for h in vac:
        P=np.outer(h,h.conj())
        rho=(np.eye(3)+16*P)/19
        assert np.allclose(18*rho,16*P+Z@rho@Z.conj().T+Z.conj().T@rho@Z)
        D.append(P+(np.eye(3)-P)/np.sqrt(17))
    D=np.array(D)
    T=(D[:,None,None].transpose(0,1,2,4,3)@np.array([Y(h) for h in np.eye(3)])@D[None,:,None]).reshape(6,6,3,9)
    s,H=np.linalg.eigh(T.conj()@T.swapaxes(-1,-2))
    M=(T*H[...,-1,None]).sum(2).reshape(6,6,3,3)
    U,v,_=np.linalg.svd(M)
    V=U[:,:,None].conj().swapaxes(-1,-2)@U[:,None,:]
    J=abs((V[...,0,0]*V[...,1,1]*V[...,0,1].conj()*V[...,1,0].conj()).imag)
    conflict=np.linalg.norm(D[:,None]@D[None,:]-D[None,:]@D[:,None],axis=(-2,-1))**2
    conflict=conflict[:,:,None]+conflict[:,None,:]+conflict[None,:,:]
    w=s[...,-1]
    score=w[:,:,None]+w[:,None,:]
    mask=np.isclose(conflict,conflict.max())
    mask&=np.isclose(score,score[mask].max())
    gap=np.min(abs(np.diff(v[np.where(mask)[:2]],axis=-1)))
    assert gap>1e-4 and J[mask].max()<1e-10
    return dict(count=int(mask.sum()),J_abs=np.unique(J[mask].round(10)).tolist(),
       smallest_eigen_gap=float((s[...,2]-s[...,1]).min()),minimum_mass_gap=float(gap),
       leading_spectra=np.unique(v[np.where(mask)[:2]].round(8),axis=0).tolist())
if __name__=='__main__':print(test())
