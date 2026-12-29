"""Conserved quadrupole exchange. Compare a local recurrence with a separate TT sum and elliptic constraints."""
import numpy as np,json
def test(n=32,dt=.5):
    k=4*np.sin(np.pi*np.arange(n)/n)**2
    X=k[:,None,None]
    L=X+k[None,:,None]+k[None,None,:]
    u=X/np.where(L==0,1,L)
    dist=np.minimum(np.arange(n),n-np.arange(n))
    radius=dist[:,None,None]+dist[None,:,None]+dist[None,None,:]
    delta=(radius==0).astype(float)
    def axis(A,i=0):return 2*A-np.roll(A,1,i)-np.roll(A,-1,i)
    def pulse(t):return float(t in (2,3,4))
    # Retarded inverse of L + second time difference, separately evolved
    real=[0*delta,0*delta]
    spec=[0*delta,0*delta]
    for i in range(1,15):
        r=real[-1]
        real.append(2*r-real[-2]+dt**2*(pulse(i)*delta-sum(axis(r,j) for j in range(3))))
        spec.append(2*spec[-1]-spec[-2]+dt**2*(pulse(i)-L*spec[-1]))
    def w(A,i):return (2*A[i]-A[i-1]-A[i+1])/dt**2
    def w4(A,i):return (2*w(A,i)-w(A,i-1)-w(A,i+1))/dt**2
    rows=[]
    for i in range(2,11):
        local=.5*axis(w4(real,i)-2*axis(w(real,i))+axis(axis(real[i])))
        tt=.5*X*(1-u)**2*w4(spec,i)
        dw=(2*pulse(i)-pulse(i-1)-pulse(i+1))/dt**2
        constraint=.5*X*(u*u*L*pulse(i)+(u*u-2*u)*dw)
        parts=[np.fft.ifftn(x).real for x in (tt,constraint)]
        total=sum(parts)
        outside=radius>i+2
        rows.append(dict(tick=i,tt=max(abs(parts[0][outside])),outside=max(abs(total[outside])),
                         discrepancy=float(abs(total-local).max())))
    assert max(r['discrepancy'] for r in rows)<1e-10 and rows[0]['tt']>1e-6
    assert max(r['outside'] for r in rows)<1e-11
    return rows
if __name__=='__main__':print(json.dumps(test(),indent=2))
