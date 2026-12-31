from lepton import *
def see(x,t,r=9,detail=False):
    a,b=[np.r_[np.exp(y[:2]+1j*y[2:]),1.] for y in x[:8].reshape(2,4)]
    e,u=diag(a,[0,0],t)
    Y=matrix(b,r)
    M=Y@np.diag(np.exp(np.r_[x[8:],0.] if len(x)>8 else [0.,0.,0.]))@Y.T
    v,n,_=np.linalg.svd(M)
    n=n[::-1];V=u.conj().T@v[:,::-1]
    d=n**2-n[0]**2
    fac=np.sqrt(.002534/d[2])
    if detail:return dict(mnu_eV=(n*fac).tolist(),absV=abs(V).tolist(),charged_scale_GeV=m[2,2]/e[2],neutral_scale_eV=fac,mee_eV=abs((u.conj().T@M@u.conj())[0,0])*fac)
    return np.r_[e[:2]/e[2],d[1]/d[2],mix(V),fac*n[0]]
def err(x,t,r,m0):
    y=see(x,t,r)
    return np.r_[np.log(y[:6]/lt[:6]),np.angle(np.exp(1j*(y[6]-lt[6]))),np.log(y[7]/m0)]
