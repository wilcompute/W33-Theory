from itertools import product
import numpy as np
import sympy as s
E=[v for v in product([0,1],repeat=3) if any(v)]
def kernel(L):
    keys=[(x,e) for x in product(range(L+1),repeat=3) for e in E if max(a+b for a,b in zip(x,e))<=L]
    B={}
    for i,(x,e) in enumerate(keys):
        for sign,y in [(-1,x),(1,tuple(a+b for a,b in zip(x,e)))]:
            for j,b in enumerate([sign*u for u in e]+[sum(e)*(4-sum(e))]):
                if b:B.setdefault((y,j),{})[i]=b
    A=s.MutableSparseMatrix(len(B),len(keys),{(j,i):b for j,row in enumerate(B.values()) for i,b in row.items()})
    target=s.Matrix([(-1)**(sum(e)+1) for e in E])
    C=s.Matrix([[int(e==f) for x,f in keys] for e in E])
    H=A.col_join(C)
    t=s.zeros(len(B),1).col_join(target)

    try:
        sol,params=H.gauss_jordan_solve(t)
    except ValueError:return
    w=sol.subs({b:0 for b in params})
    assert H*w==t
    return [(x,e,v) for (x,e),v in zip(keys,w) if v]
def test():
    assert kernel(1) is None and kernel(2) is None
    w=kernel(3)
    x,y,z,t=s.symbols("x y z t")
    F=[sum(v*x**i*y**j*z**k for (i,j,k),f,v in w if f==e) for e in E]
    reverse=[s.expand(x**3*y**3*z**3*a.subs({x:1/x,y:1/y,z:1/z})) for a in F]
    I=s.groebner(F+reverse+[x*y*z*t-1],t,x,y,z,order="grevlex")
    assert list(I)==[1]
    X=np.array([x for x,e,v in w])
    W=np.zeros((len(w),7))
    for i,(x,e,v) in enumerate(w): W[i,E.index(e)]=float(v)
    ev=np.array(E)
    G=np.eye(3)-np.ones((3,3))/4

    l=np.diag(ev@G@ev.T)
    def rows(k):
        z=np.exp(1j*k@ev.T)
        D=np.concatenate([(z-1)[:,:,None]*ev[None,:,:],((1+z)*l)[:,:,None]],axis=2)
        A=np.exp(1j*k@X.T)@W
        assert np.max(abs(np.einsum('ij,ijk->ik',A,D)))<1e-10
        return D,A
    stats={}
    for n in [5,8,13,20,31]:
        k=np.array(list(product(range(n),repeat=3)))[1:]*2*np.pi/n
        D,A=rows(k)
        d=np.linalg.svd(D,compute_uv=False)[:,-1]
        g=np.sum(abs(A)**2,axis=1)
        stats[n]=[float(min(d)),float(min(g))]
        assert min(d)>1e-7 and min(g)>1e-8
    # Dual tensor carried by a stress is the weighted second moment.
    B=np.stack([np.outer(e,e).reshape(-1) for e in ev])
    assert np.linalg.matrix_rank(B)==6
    k=np.array([[1.,2.,-3.]])
    defects=[]
    tensor_errors=[]
    for h in [.1,.01,.001,.0001]:
        D,A=rows(k*h)
        # D^dagger stress constraints + one compatibility condition.
        U=np.linalg.svd(np.vstack([D[0].conj().T,A]),full_matrices=True)[2][5:].conj().T
        moment=(B.T@U).T.reshape(2,3,3)
        tensor_errors.append([float(np.linalg.norm(moment@k[0])),float(np.linalg.norm(np.einsum('aij,ij->a',moment,G)))])
        defects.append(float(np.linalg.norm(np.array([(-1)**(sum(e)+1) for e in E])@U)))
    return dict(reciprocal_basis=str(I),TT_errors=tensor_errors,terms=[(x,e,str(v)) for x,e,v in w],grid_min_singular_and_penalty=stats,metric_defect=defects)
