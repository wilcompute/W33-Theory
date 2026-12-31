from flavor import *
lt=np.r_[m[2,:2]/m[2,2],7.49e-5/.002534,np.sqrt([.307,.561,.02195]),np.deg2rad(177)]
def lep(x,l,t,detail=False):
    a,b=[np.r_[np.exp(y[:2]+1j*y[2:]),1.] for y in x.reshape(2,4)]
    e,u=diag(a,l,t)
    n,v=diag(b,l,l)
    V=u.conj().T@v
    d=n**2-n[0]**2
    if detail:
        fac=np.sqrt(.002534/d[2])
        return dict(mnu_eV=(fac*n).tolist(),absV=abs(V).tolist(),charged_scale_GeV=m[2,2]/e[2],neutral_scale_eV=fac)
    return np.r_[e[:2]/e[2],d[1]/d[2],mix(V)]
def error(x,l,t):
    y=lep(x,l,t)
    return np.r_[np.log(y[:-1]/lt[:-1]),np.angle(np.exp(1j*(y[-1]-lt[-1])))]
