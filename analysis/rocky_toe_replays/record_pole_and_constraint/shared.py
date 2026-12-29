"""Locality control with stress interchanged between species and a component tying them together."""
import numpy as np,json

def control():
    # Opposite spatial stress pulses. The total tensor vanishes, each piece need not be conserved.
    # With a shear M=diag(1,-1,0) and a unit impulse, inspect first propagated layer.
    n=32
    q=4*np.sin(np.pi*np.arange(n)/n)**2
    X,Y,Z=q[:,None,None],q[None,:,None],q[None,None,:]
    L=X+Y+Z
    inv=1/np.where(L==0,1,L)
    W=2-2*(X+Y)*inv+.5*((X-Y)*inv)**2
    d=np.minimum(np.arange(n),n-np.arange(n))
    r=d[:,None,None]+d[None,:,None]+d[None,None,:]
    raw=np.fft.ifftn(X*W).real
    tail=max(abs(raw[r>4]))
    # Scalar density and transverse current are zero for both pieces.
    # For deposit graph, pair constraints give an incidence matrix.
    pairs=[(0,1),(1,2),(2,3),(4,5)]
    incidence=lambda edges:np.array([np.eye(6)[a]-np.eye(6)[b] for a,b in edges])
    dim=lambda edges:6-int(np.linalg.matrix_rank(incidence(edges)))
    assert tail>1.e-4
    return dict(equal=0.,unit_difference=tail,tenth_difference=tail*.01,
                separate=dim(pairs),joined=dim(pairs+[(2,4)]))
if __name__=='__main__':print(json.dumps(control(),indent=2))
