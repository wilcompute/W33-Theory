"""Tetrahedral nearest-neighbor kinetic model. Tests both the continuum cone and its lattice defects."""
from relative_triplet import triplet
import numpy as np,itertools,json
from scipy.linalg import null_space
def cross(q):
    a,b,c=q
    return np.array([[0,-c,b],[c,0,-a],[-b,a,0]])
def check(q):
    # helicity generators act on tensors by the sum on both slots
    X=1j*cross(q);E=np.eye(3)
    B=np.array([np.diag(v) for v in E]+[(np.outer(a,b)+np.outer(b,a))/np.sqrt(2) for a,b in itertools.combinations(E,2)])
    coeff=np.einsum('aij,bij->ab',B,(X@B-B@X)/2)
    F=np.c_[B@q,B.trace(axis1=1,axis2=2)]
    V=null_space(F.T);assert V.shape==(6,2)
    assert np.allclose(F.T@coeff@V,0)
    speed=np.linalg.norm(q)
    assert np.allclose(np.linalg.eigvalsh(V.T@coeff@V),[-speed,speed])
    assert np.allclose(np.linalg.eigvalsh(coeff),speed*np.array([-1,-.5,0,0,.5,1]))
    return speed
def run():
    V=triplet();I=np.eye(3);rng=np.random.default_rng(213)
    def symbol(k,f):return np.sin(V@k)@(V@f.T)/4
    frames=[I,np.array([[1.1,.12,0],[0,.93,.04],[0,0,1.02]])]
    out=[]
    for f in frames:
        # Invert the resolvent of the vector generator on its transverse sector.
        ks=np.vstack([I,I[0]+I[1],I[0]+I[2],I[1]+I[2]])*1e-4
        values=[]
        for k in ks:
            q=symbol(k,f)
            check(q)
            a=np.cross(q,I[np.argmin(abs(q))]);a/=np.linalg.norm(a)
            omega=1e-4;X=1j*cross(q)
            corr=(a@np.linalg.solve(omega**2*I+X@X,a)).real
            values.append((1/corr-omega**2)/1e-8)
        G=np.diag(values[:3])
        for (i,j),v in zip(itertools.combinations(range(3),2),values[3:]):
            G[i,j]=G[j,i]=(v-G[i,i]-G[j,j])/2
        assert np.allclose(G,f.T@f,atol=1e-7)
        err=[]
        for _ in range(20):
            k=rng.normal(size=3)*.05
            q=symbol(k,f)
            err.append(abs(check(q)-np.linalg.norm(f@k)))
        out.append(dict(reconstructed=G.tolist(),finite_k_max=max(err)))
    z=[]
    for n in [8,16,32,64]:
        k=np.indices((n,n,n)).reshape(3,-1).T*2*np.pi/n
        modes=np.sin(k@V.T)@V/4
        gap=1-np.cos(k@V.T).mean(axis=1)
        count=int(sum(np.linalg.norm(modes,axis=1)<1e-9))
        assert count==12*n-8 and sum(gap<1e-9)==4
        z.append(dict(n=n,zeros=count,zero_laplacian=int(sum(gap<1e-9))))
    return dict(metrics=out,nodal=z,body_diagonal_speeds=[float(check(symbol(r*np.ones(3)/np.sqrt(3),I))/r) for r in [.01,.1,.5]],
        independent_axis_perturbation=float(np.linalg.norm(symbol(.001*I[0],np.diag([1.01,1,1])))/np.linalg.norm(symbol(.001*I[0],I))-1))
if __name__=='__main__':print(json.dumps(run(),indent=2))
