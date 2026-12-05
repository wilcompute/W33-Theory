"""Three-stage Gaussian vacuum and the leading compact-cosine speed correction."""
import numpy as np
def main(n,dt=1/260):
    I=np.eye(2); J=np.block([[0*I,I],[-I,0*I]])
    u=2*np.sin(np.pi*np.arange(n)/n); values=np.zeros((3,3)); max_vac=0
    for i in range(n):
        x,y,z=np.broadcast_arrays(u[i],u[:,None],u[None,:])
        d=np.stack((x,y,z),axis=-1).reshape(-1,3)
        d=d[np.sum(d*d,axis=1)>0]
        r=d/np.linalg.norm(d,axis=1)[:,None]
        e=np.cross(r,np.eye(3)[np.argmin(r,axis=1)]); e/=np.linalg.norm(e,axis=1)[:,None]
        P=np.stack((e,np.cross(r,e)),axis=-1)
        C=np.zeros((len(d),3,3)); C[:,0,0]=-d[:,1]; C[:,0,1]=d[:,0]
        C[:,1,0]=-d[:,2]; C[:,1,2]=d[:,0]; C[:,2,1]=-d[:,2]; C[:,2,2]=d[:,1]
        CP=C@P
        U=np.broadcast_to(np.eye(4),(len(d),4,4)); stages=[]
        for a in range(3):
            m=1+d[:,a]**4; L=np.sum(d*d,axis=1)+d[:,a]**6
            Dr=np.ones(d.shape); Dr[:,a]=m
            v=d*Dr
            K=L[:,None,None]*np.eye(3)*Dr[:,:,None]-v[:,:,None]*v[:,None,:]
            N=m[:,None,None]*np.eye(3)/Dr[:,:,None]
            Kp=np.swapaxes(P,-1,-2)@K@P; Np=np.swapaxes(P,-1,-2)@N@P
            A=np.concatenate((I-dt*dt*Np@Kp,dt*Np),axis=2)
            B=np.concatenate((-dt*Kp,np.broadcast_to(I,Kp.shape)),axis=2)
            step=np.concatenate((A,B),axis=1); stages.append(step); U=step@U
        ev,E=np.linalg.eig(U)
        assert np.all(np.sum(ev.imag<0,axis=1)==2) and np.max(abs(abs(ev)-1))<1e-10
        idx=np.argsort(ev.imag,axis=1)[:,:2]
        V=np.take_along_axis(E,idx[:,None,:],axis=2)
        H=1j*np.swapaxes(V.conj(),-1,-2)@J@V
        assert np.all(np.linalg.eigvalsh(H)>0)
        metric=np.linalg.inv(H)
        for a,step in enumerate(stages):
            W=CP@V[:,:2,:]
            CC=np.einsum('nki,nij,nkj->nk',W,metric,W.conj()).real
            values[a]+=CC.sum(axis=0)
            V=step@V
        Z=V@metric@np.swapaxes(V.conj(),-1,-2)
        E0=np.take_along_axis(E,idx[:,None,:],axis=2)
        Z0=E0@metric@np.swapaxes(E0.conj(),-1,-2)
        max_vac=max(max_vac,np.max(abs(Z-Z0)))
    values/=n**3
    mean=values.mean(axis=0)
    assert np.ptp(mean)<1e-10 and max_vac<1e-8
    print(n,values.tolist(),'speed coeff',(-mean/4).tolist(),'vacuum covariance residual',max_vac)
if __name__=='__main__':
    for n in (16,32,48):main(n)
