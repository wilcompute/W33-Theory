"""Common tetrahedral tree-pair readout of ADM kinetic and curvature."""
from itertools import combinations
import math,json
import numpy as np
from scipy.integrate import solve_ivp

D=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],dtype=float)
D=np.array([D[i]-D[j] for i,j in combinations(range(4),2)]).T
trees=[S for S in combinations(range(6),3) if abs(np.linalg.det(D[:,S]))>1]
assert len(trees)==16
pairs=list(combinations(range(6),2))
psi=np.array([1,-1j,0])/np.sqrt(2)
def geometry(z,u,H):
    B=D*np.sqrt(z)[None,:]
    A=B@B.T
    e,Q=np.linalg.eigh(A)
    W=(Q/np.sqrt(e))@Q.T@B
    F={}; p={}
    for i,j in pairs:
        x=W[:,i]; y=W[:,j]; n=np.cross(x,y)
        p[i,j]=n@n
        x=x/np.linalg.norm(x); n=n/np.linalg.norm(n)
        F[i,j]=np.column_stack([x,np.cross(n,x),n])
    C=H-np.trace(H)*np.eye(3)
    weights=np.array([math.prod(z[i] for i in S) for S in trees])
    weights=weights/weights.sum()
    pairerr=max(abs(p[i,j]-sum(w for S,w in zip(trees,weights) if i in S and j in S)) for i,j in pairs)
    biverr=np.max(abs(sum(p[k]*np.outer(F[k][:,2],F[k][:,2]) for k in pairs)-np.eye(3)))
    curv=sum(p[k]* (F[k][:,2]@C@F[k][:,2]) for k in pairs)
    M=np.linalg.inv(A)@(B*u[None,:])@B.T
    K=(np.trace(M@M)-np.trace(M)**2)/4
    P=np.array([sum(u[i]*u[j] for i,j in combinations(S,2)) for S in trees])
    assert pairerr<1e-12 and biverr<1e-12 and abs(curv-np.trace(C))<1e-12 and abs(weights@P+2*K)<1e-12
    return F,p,weights,P,K,2*curv,pairerr,biverr

def loop(frame,H,eps):
    v,w=frame[:,0],frame[:,1]
    points=[np.zeros(3),eps*v,eps*(v+w),eps*w,np.zeros(3)]
    U=np.eye(3)
    for a,b in zip(points,points[1:]):
        dx=b-a
        def ode(t,y):
            grad=H@(a+t*dx)
            # conformal orthonormal coframe, metric exp(x^T H x) I
            G=np.outer(grad,dx)-np.outer(dx,grad)
            return (G@y.reshape(3,3)).ravel()
        U=solve_ivp(ode,[0,1],U.ravel(),rtol=2e-11,atol=2e-13).y[:,-1].reshape(3,3)
    return frame.T@U@frame

def run():
    rows=[]
    configs=[
      ([1]*6,[1]*6,np.diag([-0.3,-0.2,0.1])),
      ([1,2,3,4,5,6],[2,-1,0,1,-2,0],np.array([[.2,.1,-.17],[.1,-.1,.23],[-.17,.23,.3]])),
      ([3,2,7,1,9,4],[1,0,0,0,0,-1],np.array([[-.2,.11,.03],[.11,.3,-.12],[.03,-.12,-.1]])),
      ([1]*6,[1,0,0,0,0,-1],np.zeros((3,3))),
      ([1,8,3,2,6,1],[0]*6,np.array([[.1,.3,0],[.3,-.7,.1],[0,.1,.2]]))]
    for z,u,H in configs:
        z,u=np.array(z),np.array(u)
        F,p,w,P,K,R,perr,berr=geometry(z,u,H)
        data=[]
        for Q in (53,211,853,3413):
            theta=2*math.pi/Q
            eps=math.sqrt(theta)
            U={k:loop(F[k],H,eps) for k in pairs}
            uniterr=max(np.linalg.norm(V.T@V-np.eye(3)) for V in U.values())
            assert uniterr<1e-9
            raw_curv=2*sum(p[k]*np.vdot(psi,U[k]@psi).imag/theta for k in pairs)
            # Same scalar bus kinetic phase and embedded three-mode curvature holonomy
            estimates={}
            for r in (0,1,2,4,-2,-4):
                amps=[]
                for S,phase in zip(trees,P):
                    W=np.eye(3)
                    for k in combinations(S,2):
                        W=np.linalg.matrix_power(U[k],r)@W
                    amps.append(np.exp(-1j*theta*phase)*np.vdot(psi,W@psi))
                amp=w@np.array(amps)
                target=K+r*R/4
                estimates[str(r)]={"complex":[float(amp.real),float(amp.imag)],"estimate":float(amp.imag/(2*theta)),"target":float(target),"error":float(abs(amp.imag/(2*theta)-target))}
            if Q==3413:
                assert abs(raw_curv-R)<.002 and max(v["error"] for v in estimates.values())<.002
            data.append({"Q":Q,"curvature_estimate":float(raw_curv),"error":float(abs(raw_curv-R)),"unitarity":float(uniterr),"multiplicity":estimates})
        rows.append({"z":z.tolist(),"u":u.tolist(),"H":H.tolist(),"kinetic":float(K),"R":float(R),"pair_error":float(perr),"bivector_error":float(berr),"data":data})
    # Sample exact trace identity for general synthetic 3D Riemann operators; not restricted to conformal Hessians.
    # Every symmetric 3x3 operator corresponds to H-tr(H)I with H=C-tr(C)I/2.
    checks=0
    for i in range(100):
        C=np.array([[i%7-3,1+i%3,-2],[1+i%3,i%11-5,3],[-2,3,2-i%5]],dtype=float)
        H=C-.5*np.trace(C)*np.eye(3)
        _,_,_,_,_,R,_,_=geometry(np.array([1+(i*3+j*j)%13 for j in range(6)]),np.array([(i+j*4)%9-4 for j in range(6)]),H)
        assert abs(R-2*np.trace(C))<1e-10
        checks+=1
    return {"settings":len(rows),"curvature_loops":len(rows)*4*15,"relative_phase_tests":len(rows)*4*6,"general_Riemann_checks":checks,"rows":rows}
if __name__=="__main__":
    print(json.dumps(run(),indent=2))
