"""Transport algebra controls and exact qutrit Yukawa-code logical operations."""
import numpy as np
from itertools import product
from math import sin,pi
import json

def transport():
    rng=np.random.default_rng(42);rows=[]
    det=lambda a,b:a[0]*b[1]-a[1]*b[0]
    add=lambda a,b:tuple(x+y for x,y in zip(a,b))
    for n in (17,33,65,129):
        f=rng.integers(-3,4,n);g=rng.integers(-3,4,n);S=np.roll(np.eye(n,dtype=int),-1,axis=0)
        sf=np.roll(f,-1);D=lambda x:np.roll(x,-1)-x
        assert np.array_equal(D(f*g),D(f)*g+sf*D(g))
        assert np.array_equal(S@np.diag(f)-np.diag(f)@S,np.diag(D(f))@S)
        jac=0.
        for _ in range(1000):
            a,b,c=[tuple(map(int,x)) for x in rng.integers(-3,4,(3,2))]
            assert (det(a,b)+det(add(a,b),c)-det(b,c)-det(a,add(b,c)))%n==0
            k=lambda a,b:n*sin(2*pi*det(a,b)/n)/(2*pi)
            jac=max(jac,abs(k(a,b)*k(add(a,b),c)+k(b,c)*k(add(b,c),a)+k(c,a)*k(add(c,a),b)))
        omega=np.exp(4j*pi/n);U=np.diag(omega**np.arange(n));V=np.roll(np.eye(n),1,axis=0)
        assert np.linalg.norm(U@V-omega*V@U)<1e-10
        rows.append(dict(n=n,associativity_checks=1000,jacobi_residual=jac,fixed_det3_error=abs(n*sin(6*pi/n)/(2*pi)-3)))
    # fixed counterexample to sine-of-volume Nambu bracket
    a,b,c,d,e=(1,1,1),(0,1,0),(1,0,-1),(-1,-1,1),(2,-2,-2)
    triple=lambda a,b,c:int(round(np.linalg.det(np.array([a,b,c]))))
    n=17;k=lambda a,b,c:sin(2*pi*triple(a,b,c)/n)
    lhs=k(c,d,e)*k(a,b,add(add(c,d),e))
    rhs=k(a,b,c)*k(add(add(a,b),c),d,e)+k(a,b,d)*k(c,add(add(a,b),d),e)+k(a,b,e)*k(c,d,add(add(a,b),e))
    assert abs(lhs-rhs)>1
    # exact defect = 2 sin(4pi/17) sin(8pi/17) - sin(4pi/17) sin(16pi/17), with negative sign
    return dict(torus=rows,nambu_vectors=[a,b,c,d,e],nambu_defect=lhs-rhs)

def yukawa():
    # C = |k_L> = sum_s |s,s+k,s+2k>/sqrt3
    w=np.exp(2j*pi/3);V=np.zeros((27,3),complex)
    for s,k in product(range(3),repeat=2):V[9*s+3*((s+k)%3)+(s+2*k)%3,k]=1/np.sqrt(3)
    X=np.roll(np.eye(3),1,axis=0);Z=np.diag(w**np.arange(3));I=np.eye(3)
    LX=np.kron(np.kron(I,X),X.T);LZ=np.kron(np.kron(I,Z.conj()),Z)
    assert np.allclose(LX@V,V@X) and np.allclose(LZ@V,V@Z)
    rec=[]
    for e in range(3):
        a,b=[i for i in range(3) if i!=e];p=np.zeros((9,9))
        for x,y in product(range(3),repeat=2):
            k=((y-x)*pow(b-a,-1,3))%3;s=(x-a*k)%3
            p[3*k+(s+e*k)%3,3*x+y]=1
        W=V.reshape(3,3,3,3).transpose(a,b,e,3).reshape(9,3,3)
        W=np.einsum('ab,bcd->acd',p,W).reshape(3,3,3,3)
        target=np.einsum('ak,bc->abck',I,I/np.sqrt(3))
        assert np.allclose(W,target)
        rec.append(dict(erased=e,survivors=[a,b],matrix=p.astype(int).tolist()))
    # Exhaust all cube-root product diagonal gates; only diagonal logical Cliffords.
    masks=[]
    for v in product(range(3),repeat=9):
        phase=np.array([[sum(v[3*j+(s+j*k)%3] for j in range(3))%3 for s in range(3)] for k in range(3)])
        if np.any(phase!=phase[:,0,None]):continue
        masks.append(tuple((phase[:,0]-phase[0,0])%3))
    assert len(set(masks))==9
    return dict(weight_two_logical_X=[0,1,2],weight_two_logical_Z=[0,2,1],recoveries=rec,
        diagonal_transversal_cube_root_count=len(masks),logical_diagonal_phase_pairs=sorted(set(masks)),
        general_diagonal_constraint='sum_s phases independent of k implies each logical relative phase cubed is one')
if __name__=='__main__':print(json.dumps(dict(transport=transport(),yukawa=yukawa()),indent=2,default=int))
