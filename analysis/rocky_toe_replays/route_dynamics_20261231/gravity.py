"""Exchange-mediated interaction of two commuting binary sector projectors."""
from routes import *
from scipy.fft import irfft
def green(N):
    k=2-2*np.cos(2*np.pi*np.arange(N)/N)
    s=k[:,None]+k[None,:]
    a=[]
    for x in k[:N//2+1]:
        w=s+x
        a.append(np.divide(1,w,where=w>0,out=np.zeros_like(w)).mean())
    return irfft(a)
def check():
    data=[]
    for n in [32,64,128,256]:
        g=green(n)
        assert abs(6*(g[0]-g[1])-(1-n**-3))<1e-12
        data.append(dict(N=n,ratios={str(r):float(4*np.pi*r*(r+1)*(g[r]-g[r+1])) for r in (2,4,8,12)}))
    assert abs(data[-1]['ratios']['12']-1)<.01
    E=rows()[1][1]
    C=E[2]+E[3];W=E[1]+E[3]
    gap=lambda H:float(np.ptp(np.linalg.eigvalsh(H)))
    assert gap(C)<1e-14 and gap(W)<1e-14 and abs(gap(E[3])-1/9)<1e-14
    # Repeated code projection after an exact pair phase of total angle pi.
    out=[]
    for m in [1,4,16,64,256,1024]:
        H=E[3]
        L=np.linalg.matrix_power(np.eye(2)+np.expm1(1j*np.pi/m)*H,m)
        out.append(dict(m=m,max_loss=float(1-min(np.linalg.svd(L,compute_uv=False))**2),
                        phase_gap=float(np.ptp(np.angle(np.linalg.eigvals(L))))))
    assert out[-1]['max_loss']<.002 and abs(out[-1]['phase_gap']-np.pi/9)<1e-6
    return dict(force=data,projection=out)
if __name__=='__main__':print(json.dumps(check(),indent=2))
