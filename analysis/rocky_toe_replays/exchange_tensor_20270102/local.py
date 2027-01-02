import sys,json
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path[:0]=[str(root.parent/n) for n in ('record_space_20270101','record_sector_20270101','exchange_hierarchy_20270101','return_gravity_20270101','clock_covariance_20270102')]
from heat import exprel,np,coin,adj,X
def test(N,t,q,u,phase=None):
    h=2*np.pi/N
    n=np.ones(3)/np.sqrt(3);C=coin(n*n)
    T=sum(r*coin(row) for r,row in zip(u,np.eye(3)))
    if phase is not None:
        Q=np.diag(X[:,phase]);T+=1j*(Q@C-C@Q)
    v=np.arange(-N//4,N//4)
    v=v[t*np.sin(np.maximum(abs(v)-1,0)*h)**2/(3*h*h)<42]
    idx=np.stack(np.meshgrid(v,v,v,indexing='ij'),-1).reshape(-1,3)
    idx=idx[t*np.sin(np.maximum(abs(idx)-1,0)*h)**2@np.ones(3)/(3*h*h)<42]
    z=S=D1=0
    for start in range(0,len(idx),8192):
        k=idx[start:start+8192]*h
        def base(k):
            D=np.exp(-1j*k@X.T);U=D[:,:,None]*C
            return D,(adj(U)-U)/(2j*h),(np.sin(k)**2).mean(1)/h**2
        D,H,e=base(k)
        E,K,f=base(k+h*q)
        z+=np.exp(-t*e).sum()
        H1=(T*D.conj()[:,None,:]-E[:,:,None]*T)/(4j*h)
        L1=K@H1+H1@H
        R=np.exp(-t*np.minimum(e,f))*exprel(-t*abs(e-f))
        D1-=np.sum(np.trace(L1,axis1=1,axis2=2)*R)/4
        S-=np.sum(R*((np.sin(k)*np.sin(k+h*q))@(n*u)))/h**2
    return [float(2*S/z),float(2*D1.real/z),float(-D1.imag/z)]
if __name__=='__main__':
    rows=[]
    for q in [[1,0,0],[0,1,0],[0,1,1],[1,1,1]]:
        q=np.array(q);u=np.array([-2,1,1])/np.sqrt(6)
        R=2*q**2@u/np.sqrt(3)
        a,b=[test(1024,t,q,u) for t in [.2,.1]]
        y=2*np.array(b)-a
        print(q,R,y,(y[0]-y[1])/2,flush=True)
        assert abs((y[0]-y[1])/2-R/8)<3e-5
        rows.append(dict(q=q.tolist(),R=R,a=a,b=b,y=y.tolist()))
    (root/'local.json').write_text(json.dumps(rows,indent=1)+'\n')
