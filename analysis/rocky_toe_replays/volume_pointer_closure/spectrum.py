"""Modewise quantization of the reduced tangent theory. Gauge removal is supplied."""
import numpy as np,json
def basis():
    return np.array([np.diag(v) for v in np.eye(3)]+[(np.outer(v,w)+np.outer(w,v))/np.sqrt(2)
        for i,v in enumerate(np.eye(3)) for w in np.eye(3)[i+1:]])
def modes(n):
    k=2*np.pi*np.fft.fftfreq(n)
    K=np.stack(np.meshgrid(k,k,k,indexing='ij'),-1).reshape(-1,3)
    q=2*np.sin(K/2)
    w=np.linalg.norm(q,axis=1)
    u=q[w>0]/w[w>0,None]
    S=basis()
    # momentum constraints and trace, equivalent to TT gauge on the nonzero reduced modes
    m=np.concatenate([np.einsum('aij,bj->bia',S,u),np.broadcast_to(np.trace(S,axis1=1,axis2=2),(len(u),1,6))],axis=1)
    rank=np.linalg.matrix_rank(m)
    assert np.all(rank==4)
    # staggered symbols in the centered Fourier basis, not a collocated derivative
    return dict(n=n,nonzero=len(u),oscillators=int(sum(6-rank)),gap=w[w>0].min(),
        zero_corner_count=int(sum(np.linalg.norm(np.sin(K),axis=1)<1.e-12)))
def chern(n,sign):
    # independent spin-2 eigenline by diagonalization, not the square of a chosen photon frame
    S=basis()
    axes=np.eye(3)
    L=np.array([np.cross(e,axes).T for e in axes])
    def vector(t,p):
        u=np.array([np.sin(t)*np.cos(p),np.sin(t)*np.sin(p),np.cos(t)])
        A=np.einsum('a,aij->ij',u,L)
        J=1j*np.einsum('aij,bij->ab',S,A@S-S@A)
        val,U=np.linalg.eigh(J)
        j=np.argmax(sign*val)
        v=U[:,j]
        assert abs(val[j]-sign*2)<1e-12
        T=np.einsum('a,aij->ij',v,S)
        assert np.linalg.norm(T@u)+abs(np.trace(T))<1e-12
        return v
    grid=np.array([[vector(t,p) for p in np.arange(2*n)*np.pi/n] for t in np.linspace(0,np.pi,n+1)])
    def edge(a,b):return np.sum(a.conj()*b,axis=-1)
    a=grid[:-1];b=grid[1:]
    c=np.roll(b,-1,axis=1);d=np.roll(a,-1,axis=1)
    return np.angle(edge(a,b)*edge(b,c)*edge(c,d)*edge(d,a)).sum()/(2*np.pi)
def ladder(d):
    # Finite oscillator vacuum dynamical structure factor. No exact finite CCR.
    w=.37
    a=np.diag(np.sqrt(np.arange(1,d)),1)
    X=(a+a.T)/np.sqrt(2*w)
    H=w*(a.T@a+.5*np.eye(d))
    E,U=np.linalg.eigh(H)
    weights=abs(U.T@X@U[:,0])**2
    assert np.count_nonzero(weights>1e-11)==1
    return dict(gap=E[1]-E[0],pole_weight=weights[1],CCR_defect=np.linalg.norm(a@a.T-a.T@a-np.eye(d)))
if __name__=='__main__':
    c=[chern(16,s) for s in (1,-1)]
    assert np.allclose(c,[4,-4])
    print(json.dumps(dict(chern=c,grids=[modes(n) for n in (6,12,24)],oscillator=ladder(12)),indent=2))
