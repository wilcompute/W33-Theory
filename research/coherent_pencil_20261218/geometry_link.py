"""Which parts of hopping and intercell exchange follow from the ray metric?"""
import json,numpy as np
from mobile_chain import cell
def link(x):
    a,b,f=x
    z=(f*np.sin(b))**2
    g=z*(1-z)
    # Third ray: the two orthogonal components have squared norms 1-z and z.
    # Coherent state overlap for a relative 120 degree step.
    overlap=abs(1-z+z*np.exp(2j*np.pi/3))**2
    assert np.isclose(overlap,1-3*g)
    rows=[]
    for h in [0,1e-5,.0002/3]:
        w,q,a0=cell(x,h,192)
        n=192
        t=np.arange(n)*2*np.pi/n
        R=np.cos(a)*np.cos(b);C=f*np.sin(a)*np.sin(b)
        L=np.eye(n)
        hop=lambda k:np.roll(L,k,0)+np.roll(L,-k,0)
        H=.0002*(2*L-hop(1))/(2*np.pi/n)**2-np.diag((R*C*np.sin(t))**2/(R**2+C**2+2*R*C*np.cos(t)))-h*hop(n//3)
        v,U=np.linalg.eigh(H)
        assert np.allclose(v[:6]-v[0],w)
        U=U[:,:2]
        X=U.T@(np.sin(t)[:,None]*U)
        Y=U.T@(np.cos(t)[:,None]*U)
        assert max(abs(X.diagonal()))<1e-6 and abs(Y[0,1])<1e-6
        # -lambda Tr(P_i P_j) projected onto the two lowest rotor states.
        xx=2*g*X[0,1]**2
        yy=Y.trace()/2; dz=(Y[0,0]-Y[1,1])/2
        rows.append(dict(h=h,angle=a0,xx=xx,z_per_bond=2*g*yy*dz,zz=2*g*dz**2,
           leading_Ising_threshold=w[1]/(2*xx),gap_ratio=w[2]/w[1]))
    return dict(metric=g,overlap=overlap,rows=rows)
if __name__=='__main__':
    print(json.dumps({k:link(v['shape']) for k,v in json.load(open('flavor_frames.json')).items()},indent=2))
