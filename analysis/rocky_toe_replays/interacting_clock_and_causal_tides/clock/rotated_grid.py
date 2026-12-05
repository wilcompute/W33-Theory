"""Real Gaussian full-zone numerical stability test for the three-stage clock."""
import numpy as np
def run(n=64,dt=1/260):
    I=np.eye(2); max_drift=0.; max_phi=0.; min_phi=1.; count=0
    u=2*np.sin(np.pi*np.arange(n)/n)
    for i in range(n):
        x,y,z=np.broadcast_arrays(u[i],u[:,None],u[None,:])
        d=np.stack((x,y,z),axis=-1).reshape(-1,3)
        d=d[np.sum(d*d,axis=1)>0]
        # Link-center change of phases makes the same d real for all stages.
        r=d/np.linalg.norm(d,axis=1)[:,None]
        e=np.cross(r,np.eye(3)[np.argmin(r,axis=1)])
        e/=np.linalg.norm(e,axis=1)[:,None]
        P=np.stack((e,np.cross(r,e)),axis=-1)
        U=np.broadcast_to(np.eye(4),(len(d),4,4))
        for k in range(3):
            m=1+d[:,k]**4; L=np.sum(d*d,axis=1)+d[:,k]**6
            Dr=np.ones(d.shape); Dr[:,k]=m
            v=d*Dr
            K=L[:,None,None]*np.eye(3)*Dr[:,:,None]-v[:,:,None]*v[:,None,:]
            N=m[:,None,None]*np.eye(3)/Dr[:,:,None]
            Kp=np.swapaxes(P,-1,-2)@K@P; Np=np.swapaxes(P,-1,-2)@N@P
            a=np.concatenate((I-dt*dt*Np@Kp,dt*Np),axis=2)
            b=np.concatenate((-dt*Kp,np.broadcast_to(I,Kp.shape)),axis=2)
            U=np.concatenate((a,b),axis=1)@U
        ev=np.linalg.eigvals(U)
        max_drift=max(max_drift,np.max(abs(abs(ev)-1)))
        phase=abs(np.angle(ev))
        max_phi=max(max_phi,phase.max());min_phi=min(min_phi,phase.min())
        count+=len(d)
    print('grid',n,'nonzero momenta',count,'modulus drift',max_drift,'phase range',min_phi,max_phi)
    assert max_drift<1e-11 and .0<min_phi<max_phi<np.pi
if __name__=='__main__':run()
