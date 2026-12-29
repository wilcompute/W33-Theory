"""Local loss of trace and divergence into fresh records. One-particle sector of passive bosons."""
import json,numpy as np
axes=np.eye(3)
basis=np.array([np.diag(v) for v in axes]+[(np.outer(u,v)+np.outer(v,u))/np.sqrt(2)
      for i,u in enumerate(axes) for v in axes[i+1:]])
def run(n):
    k=2*np.pi*np.fft.fftfreq(n)
    K=np.stack(np.meshgrid(k,k,k,indexing='ij'),-1).reshape(-1,3)
    def counts(q,trace=True):
        D=np.einsum('aij,bj->bia',basis,q)
        if trace:D=np.concatenate([D,np.broadcast_to(np.trace(basis,axis1=1,axis2=2),(len(q),1,6))],axis=1)
        W=np.linalg.eigvalsh(D.conj().transpose(0,2,1)@D)
        z,t=np.unique((abs(W)<1e-10).sum(1),return_counts=True)
        return {str(i):int(j) for i,j in zip(z,t)},float(np.min(W[W>1e-10]))
    q=np.exp(1j*K)-1
    full,gap=counts(q)
    assert full=={'2':n**3-1,'5':1}
    return dict(n=n,dark=full,gap=gap,dispersion=float(np.min(np.sum(abs(q[1:])**2,1))),
                centered=counts(1j*np.sin(K))[0],without_trace=counts(q,False)[0])
if __name__=='__main__':print(json.dumps([run(n) for n in (6,12,24,36)],indent=2))
