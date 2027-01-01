"""Nearest-neighbour messenger realization of the three Wilson filters."""
from pathlib import Path
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np,json,itertools
rng=np.random.default_rng(533)
w=np.exp(2j*np.pi/5)
out=[]
def test(rho):
    # Gauge twists are localized arbitrarily along a five-site circle.
    def U():
        return np.linalg.qr(rng.normal(size=(5,5))+1j*rng.normal(size=(5,5)))[0]
    G=[U() for i in range(5)]
    W=np.diag(w**np.arange(5))
    links=[G[(i+1)%5]@(W if i==4 else np.eye(5))@G[i].conj().T for i in range(5)]
    H=G[0]@W@G[0].conj().T
    # M barY_j (Y_j-rho U Y_prev), Y0=X. No loop among heavy variables.
    K=np.eye(100,dtype=complex)
    J=np.zeros((100,5),complex)
    J[:5]=rho*links[0]
    for i in range(1,20): K[5*i:5*i+5,5*i-5:5*i]=-rho*links[i%5]
    Y=np.linalg.solve(K,J)
    blocks=[np.eye(5)]+[Y[5*i-5:5*i]/rho**i for i in (5,10,15,20)]
    for i,T in enumerate(blocks): assert np.allclose(T,np.linalg.matrix_power(H,i))
    P=sum(blocks)/5
    assert np.allclose(P@P,P) and np.allclose(P@H,P)
    assert np.allclose(blocks[4],H.conj().T)
    Z=sum(rho**(2*j) for j in range(21))
    assert np.allclose(np.eye(5)+Y.conj().T@Y,Z*np.eye(5))
    def project(A): return np.diag(G[0].conj().T@A@G[0])
    p,a,b=map(project,(P,np.eye(5)-H,np.eye(5)-blocks[4]))
    for i,j,k in itertools.product(range(5),repeat=3):
        if (i+j+k)%5: continue
        val=p[i]*(a[j]*b[k]+a[k]*b[j])/2
        cos=np.cos(2*np.pi*j/5)
        assert np.allclose(val,-cos*(i==0)*(2-2*cos))
        assert np.allclose(p[i]*a[j]*a[k],(i==0)*(2-2*cos))
    # F_Y can be solved without a superpotential remainder because the multipliers are linear.
    y=Y@rng.normal(size=5)
    grad=y*y
    dual=-np.linalg.solve(K.T,grad)
    assert np.linalg.norm(K.T@dual+grad)<1e-10
    return dict(rho=rho,heavy_block_min=float(np.linalg.svd(K,compute_uv=False)[-1]),kinetic=Z,
                max_endpoint_rescale=rho**-20,cubic_factor=Z**(-1.5))
out=[test(r) for r in (1.,.9,.5)]
print(out)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
