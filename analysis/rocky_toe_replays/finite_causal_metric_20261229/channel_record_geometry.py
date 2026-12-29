"""Single-carrier unitary Choi record geometry; Python 3, numpy, scipy."""
import numpy as np
from scipy.linalg import expm
from pathlib import Path
import json,itertools
def herm_basis(d):
    b=[]
    for i in range(d):
        for j in range(i+1,d):
            x=np.zeros((d,d),complex); x[i,j]=x[j,i]=1
            y=np.zeros_like(x); y[i,j]=-1j;y[j,i]=1j
            b +=[x*np.sqrt(d/2),y*np.sqrt(d/2)]
    for k in range(1,d):
        x=np.zeros((d,d),complex);x[np.arange(k),np.arange(k)]=1;x[k,k]=-k
        b.append(x*np.sqrt(d/(k*(k+1))))
    assert np.max(np.abs(np.array([[np.trace(x@y).real/d for y in b] for x in b])-np.eye(d*d-1)))<1e-14
    return b
def geom(d, X, hs, h):
    # Use only overlap probabilities to obtain derivative Gram.
    vs=[np.zeros(3)]
    eye=np.eye(3)
    for i in range(3): vs.extend([h*eye[i],-h*eye[i]])
    for i,j in itertools.combinations(range(3),2):
        vs.extend([h*(s*eye[i]+t*eye[j]) for s,t in itertools.product([1,-1],repeat=2)])
    def u(t):
        B=sum((t[i]*X[i] for i in range(3)))+sum((.5*t[i]*t[j]*hs[i,j] for i in range(3) for j in range(3)))
        return expm(1j*B)
    us=[u(t) for t in vs]
    gram=np.array([[abs(np.trace(a.conj().T@b)/d)**2/2 for b in us] for a in us])
    def v(t): 
        a=np.zeros(len(vs)); a[next(i for i,s in enumerate(vs) if np.linalg.norm(t-s)<1e-12)]=1;return a
    e=v(np.zeros(3))
    D=np.array([(v(h*i)-v(-h*i))/(2*h) for i in eye])
    H=[]
    for i in range(3):
        for j in range(i,3):
            if i==j: H.append((v(h*eye[i])+v(-h*eye[i])-2*e)/h**2)
            else:H.append(sum(s*t*v(h*(s*eye[i]+t*eye[j])) for s,t in itertools.product([1,-1],repeat=2))/(4*h*h))
    H=np.array(H)
    g=D@gram@D.T; dg=H@gram@D.T
    b=H@gram@H.T-dg@np.linalg.inv(g)@dg.T
    inds=list(itertools.combinations_with_replacement(range(3),2))
    def r(i,j,k,l):
        def ix(a,b):return inds.index(tuple(sorted([a,b])))
        return b[ix(i,k),ix(j,l)]-b[ix(i,l),ix(j,k)]
    R=np.array([[[[r(i,j,k,l) for l in range(3)] for k in range(3)]for j in range(3)]for i in range(3)])
    scalar=np.einsum('ik,jl,ijkl',np.linalg.inv(g),np.linalg.inv(g),R)
    return dict(g_error=float(np.max(np.abs(g-np.eye(3)))),scalar=float(scalar),sectional=[float(R[i,j,i,j]/(g[i,i]*g[j,j]-g[i,j]**2)) for i,j in itertools.combinations(range(3),2)])
def central_loop(d,N):
    us=[np.diag(np.exp(1j*(2*np.pi*k/N)*np.array([1/d]*(d-1)+[-(d-1)/d]))) for k in range(N)]
    prod=np.prod([np.trace(us[k].conj().T@us[(k+1)%N])/d for k in range(N)])
    return dict(N=N,phase=float(np.angle(prod)),phase_error=float(abs(np.angle(prod*np.exp(2j*np.pi/d)))),modulus=float(abs(prod)))
def main():
    d=3;b=herm_basis(d);X=[b[0],b[1],b[-2]]
    N=b[-1]; assert max(abs(np.trace(x@N)) for x in X)<1e-14
    data={}
    for a in [0.,1.,3.]:
        hs=np.zeros((3,3,d,d),complex); hs[0,0]=a*N;hs[1,1]=-a*N
        exact=[1.5-a*a,1.5,1.5]
        vals=[geom(d,X,hs,h) for h in [.08,.04,.02,.01,.005]]
        assert abs(vals[-1]['scalar']-2*sum(exact))<.005
        data[str(a)]=dict(exact_sectional=exact,exact_scalar=2*sum(exact),reconstruction=vals)
    # d=4 free normal jet: 3 tangent + 6 normal Hermitian directions.
    basis=herm_basis(4); X4=basis[:3]; normals=basis[3:9]
    assert np.linalg.matrix_rank(np.array([(x.real.flatten().tolist()+x.imag.flatten().tolist()) for x in X4+normals]))==9
    # In exponential normal coordinates, choose six independent Hessian normals.
    # Verify the full metric-response map for normal variations at the origin.
    inds=list(itertools.combinations_with_replacement(range(3),2))
    H4=np.zeros((3,3,4,4),complex)
    for (i,j),n in zip(inds,normals): H4[i,j]=H4[j,i]=n
    response=np.array([[-2*np.trace(eta@H4[i,j]).real/4 for eta in normals] for i,j in inds])
    assert np.max(np.abs(response+2*np.eye(6)))<1e-14
    # Noncommuting but intrinsically flat chart: two diagonal directions on
    # the left, one orthogonal off-diagonal direction on the right.
    A,B,C=b[-2],b[-1],b[0]
    assert np.linalg.norm(A@C-C@A)>1
    flat=[]
    for x,y,z in [(0,0,0),(.2,.4,.7),(-.9,.5,1.2)]:
        V=expm(1j*z*C)
        body=[V.conj().T@A@V,V.conj().T@B@V,C]
        g=np.array([[np.trace(a@b).real/3 for b in body] for a in body])
        assert np.max(abs(g-np.eye(3)))<1e-14
        flat.append(dict(coordinates=[x,y,z],metric=g.tolist()))
    loops={str(d):[central_loop(d,N) for N in [16,64,256,1024]] for d in [2,3,4,7]}
    assert all(v[-1]['phase_error']<1e-4 for v in loops.values())
    out=dict(curvature=data,central_loops=loops,local_free_normal_dimension={str(d):d*d-1-3 for d in range(2,6)},su4_normal_jet_rank=int(np.linalg.matrix_rank(response)),su4_metric_response=response.tolist(),flat_noncommuting_chart=flat)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
if __name__=="__main__":main()
