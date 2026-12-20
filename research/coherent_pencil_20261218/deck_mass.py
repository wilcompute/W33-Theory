"""A Wilson projection of the 10, its signed ratio and shape controls."""
import numpy as np,itertools,json
from level_twelve import X,Z
def project(a,b):
    return (np.eye(12)+a*np.linalg.matrix_power(X(12),6))@(np.eye(12)+b*np.linalg.matrix_power(Z(12),6))/4
def run():
    I=np.eye(12)
    u=-np.linalg.matrix_power(X(12),6);v=-np.linalg.matrix_power(Z(12),6)
    K=u+v+u@v
    p=project(-1,-1)
    assert np.allclose(K,4*p-I)
    # positive sign for D, negative sign for Delta on generator one
    g=np.diag([1]*6+[-1]*4)
    W=(np.eye(120)-np.kron(g,u))@(np.eye(120)+np.kron(np.eye(10),v))/4
    assert np.allclose(W@W,W)
    m=W@np.kron(np.eye(10),K)@W
    vals=np.linalg.eigvalsh(m).round(8)
    assert (vals==-1).sum()==18 and (vals==3).sum()==12
    out=[]
    for tau in [1j,.5+np.sqrt(.75)*1j,.01+1j]:
        for t in [.15,.3,.6,1.]:
            # weights of the three deck displacement classes by periodized Gaussian
            a,b,c=[sum(np.exp(-np.pi*abs(i+r/2+(j+s/2)*tau)**2/(tau.imag*t))
                 for i,j in itertools.product(range(-10,11),repeat=2)) for r,s in [(1,0),(0,1),(1,1)]]
            out.append(dict(tau=str(tau),time=t,weights=[a,b,c],
               ratios=[(a+b+c)/abs(x) for x in [-a+b-c,a-b-c,-a-b+c]]))
    return dict(rank=int(np.trace(W).real.round()),eigen_counts=[18,12],heat=out,
        common_identity_allowed=[(z-3)/(z+1) for z in [2.982,3.032]])
if __name__=='__main__':print(json.dumps(run(),indent=2))