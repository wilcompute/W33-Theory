"""Exact polynomial test for a symmetry-breaking split, plus numerical local orientations."""
from sectors import np,C,X,p,t,group,it,step,json
def pf(M):
    # Fraction-free skew elimination, Python integers
    sign=1;prev=1
    for i in range(0,len(M),2):
        j=next((j for j in range(i+1,len(M)) if M[i,j]),None)
        if j is None:return 0
        if j!=i+1:
            M[[j,i+1]]=M[[i+1,j]]
            M[:,[j,i+1]]=M[:,[i+1,j]]
            sign=-sign
        u=M[i,i+2:];v=M[i+1,i+2:];pivot=M[i,i+1]
        D=M[i+2:,i+2:]
        Y=pivot*D-np.outer(u,v)+np.outer(v,u)
        assert not np.any(Y%prev)
        D[:]=Y//prev
        prev=pivot
    return sign*prev
R={(j,i):abs(next(R for R,P in group if (P==t[j]@t[i]).all())) for i,j in it.product(range(4),repeat=2)}
def raw(v,u):
    return np.block([[int(C(v-u)[j,i].imag)*R[j,i]-int(C(v+u)[j,i].imag)*np.eye(6,dtype=int) for i in range(4)]for j in range(4)]).astype(object)
def check():
    for h,z in it.product(range(-6,7),repeat=2):
        v=np.array([1,1,h])
        d=h*h-1
        for i,(u,f) in enumerate([
            (np.array([1,-1,0])*z,z**4-6*d*z*z-3*d*(h*h+3)),
            (np.array([h,h,-2])*z,(h*h-4)**2*z**4-6*d*(h*h+4)*z*z-3*d*(h*h+3))]):
            assert pf(raw(v,u))==16*int(u@u)**2*f*f,(h,z,i)
def nodes(h):
    d=h*h-1
    x=np.sqrt(3*d+np.sqrt(12*h*h*d))
    y=np.sqrt(max(np.roots([(h*h-4)**2,-6*d*(h*h+4),-3*d*(h*h+3)])))
    return [[0,0],[x,0],[-x,0],[0,y],[0,-y]]
def measure(h,coord):
    def walk(z):
        x,y=z[3:]
        v=np.array([1,1,h])
        u=np.array([x+h*y,-x+h*y,-2*y])
        return step(4,v-u,v+u,z[:3])/(v@v+u@u)
    z=np.r_[np.zeros(3),coord]
    w=walk(z)
    _,sv,q=np.linalg.svd(w-np.eye(20))
    assert sv[-4]<1e-12 and sv[-5]>.3
    Q=q[-4:].conj().T
    eps=1.e-5
    g=np.array([1j*Q.conj().T@(walk(z+e)-walk(z-e))@Q/(4*eps) for e in np.eye(5)*eps])
    gram=np.einsum('aij,bji->ab',g,g).real/4
    a,U=np.linalg.eigh(gram)
    V=np.einsum('ab,bij->aij',(U/np.sqrt(a)).T,g)
    chi=np.linalg.det(U)*np.trace(np.linalg.multi_dot(list(V))).real/4
    err=max(np.linalg.norm(A@B+B@A-2*np.eye(4)*int(i==j)) for i,A in enumerate(V) for j,B in enumerate(V))
    return dict(center=coord,speeds=np.sqrt(a).tolist(),orientation=chi,Clifford_error=err)
if __name__=='__main__':
    check()
    rows=[measure(1.001,z) for z in nodes(1.001)]
    print(rows)
    (p/'split.json').write_text(json.dumps(rows,indent=1)+'\n')
