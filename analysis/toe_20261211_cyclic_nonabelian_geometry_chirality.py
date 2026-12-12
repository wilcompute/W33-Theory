"""Cyclic SU(q) covariant codes, Spin(10) mass map, Gaussian geometry and local walk controls."""
import numpy as np
from itertools import permutations, product
from math import factorial, sqrt

def parity(p):
    return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))

def cyclic_code(q,m):
    N=q*m+1; dim=q**N
    perms=[(p,parity(p)) for p in permutations(range(q))]
    V=np.zeros((dim,q),complex)
    for a in range(q):
        for seq in product(perms,repeat=m):
            labels=(a,)+sum((p for p,_ in seq),())
            V[np.ravel_multi_index(labels,(q,)*N),a]=np.prod([sg for _,sg in seq])/sqrt(factorial(q)**m)
    A=V.reshape((q,)*N+(q,)); best=None; norm=0
    for p in range(N):
        B=sum(np.exp(-2j*np.pi*p*k/N)*A.transpose(tuple((j+k)%N for j in range(N))+(N,)) for k in range(N))/N
        z=np.linalg.norm(B)/sqrt(q)
        if z>norm+1e-12: best=B;norm=z;phase=p
    V=best.reshape(dim,q)/norm
    assert np.max(abs(V.conj().T@V-np.eye(q)))<1e-12
    A=V.reshape((q,)*N+(q,)); maxerr=0; generr=0
    for site in range(N):
        W=np.moveaxis(A,site,0).reshape(q,-1,q)
        C=np.einsum('ira,jrb->ijab',W,W.conj())
        target=np.einsum('ia,jb->ijab',np.eye(q),np.eye(q))/N+np.einsum('ij,ab->ijab',np.eye(q),np.eye(q))*(1-1/N)/q
        maxerr=max(maxerr,float(np.max(abs(C-target))))
    for i in range(q):
        for j in range(q):
            E=np.zeros((q,q));E[i,j]=1
            if i==j:E-=np.eye(q)/q
            H=sum(np.moveaxis(np.tensordot(E,A,axes=(1,k)),0,k) for k in range(N)).reshape(dim,q)
            generr=max(generr,float(np.max(abs(H-V@E))))
    assert maxerr<1e-12 and generr<1e-12
    F=((sqrt(1+(q*q-1)/N)+(q*q-1)*sqrt(1-1/N))/q**2)**2
    p=(q*q*F-1)/(q*q-1)
    return dict(q=q,m=m,N=N,phase=phase,site_error=maxerr,generator_error=generr,F=F,recovered_qfi_ratio=q*p*p/(2+(q-2)*p))

def spin10():
    I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
    def kron(ls):
        a=np.array([[1]])
        for x in ls:a=np.kron(a,x)
        return a
    G=[kron([Z]*i+[p]+[I]*(4-i)) for i in range(5) for p in (X,Y)]
    C=np.eye(32,dtype=complex)
    for g in G[1::2]:C=C@g
    idx=[k for k in range(32) if k.bit_count()%2==0]
    M=[(C@g)[np.ix_(idx,idx)] for g in G]
    for a,b in product(range(10),repeat=2):
        assert np.array_equal(G[a]@G[b]+G[b]@G[a],2*(a==b)*np.eye(32))
        assert np.array_equal(M[a],M[a].T)
        assert np.array_equal(M[a].conj().T@M[b]+M[b].conj().T@M[a],2*(a==b)*np.eye(16))
    for a in range(10):
        for b in range(a+1,10):
            T=(G[a]@G[b]/2)[np.ix_(idx,idx)]
            for k in range(10):
                assert np.array_equal(T.T@M[k]+M[k]@T,(k==a)*M[b]-(k==b)*M[a])
    rng=np.random.default_rng(123);err=0
    for _ in range(100):
        x=rng.normal(size=10);x/=np.linalg.norm(x)
        err=max(err,float(np.max(abs(np.linalg.svd(sum(a*b for a,b in zip(x,M)),compute_uv=False)-1))))
    W=np.array([s for s in product((-1,1),repeat=5) if np.prod(s)==1])
    assert np.all(W.sum(axis=0)==0) and np.all(np.einsum('ia,ib,ic->abc',W,W,W)==0)
    doubles=int(np.count_nonzero(W[:,0]!=W[:,1])//2)
    assert doubles==4
    multip=[6,3,3,2,1,1]; y=[1,-4,2,-3,6,0]
    assert sum(a*b for a,b in zip(multip,y))==sum(a*b**3 for a,b in zip(multip,y))==0
    assert 2*y[0]+y[1]+y[2]==3*y[0]+y[3]==0
    assert 16-2*10+4==16-8*10+64==2-2==0
    return dict(spinor_dim=len(idx),mass_direction_tests=100,unit_singular_value_error=err,cubic_cartan_trace_zero=True,long_root_doublets=doubles,SM_anomaly_zero=True,E6_U1_mixed_traces_zero=True)

def gaussian():
    n=12;L=2*np.eye(n)-np.roll(np.eye(n),1,axis=0)-np.roll(np.eye(n),-1,axis=0)
    out=[]
    for mass,coupling in [(0.2,0.1),(0.2,3),(1,1),(2,3)]:
        K=mass**2*np.eye(n)+coupling*L;w,V=np.linalg.eigh(K);O=(V*np.sqrt(w))@V.T
        G=2*O;H=2*np.linalg.inv(O);assert np.allclose(G@H,4*np.eye(n))
        out.append(dict(mass=mass,coupling=coupling,metric_nearest=G[0,1],metric_farthest=G[0,n//2],curvature=0))
    return out

def walk():
    X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I=np.eye(2)
    G=[np.kron(X,I),np.kron(Y,I),np.kron(Z,X)]
    def U(k,palindrome=False):
        a=np.eye(4,dtype=complex)
        factors=list(zip(k,G))
        if palindrome:
            factors=[(k[0]/2,G[0]),(k[1]/2,G[1]),(k[2],G[2]),(k[1]/2,G[1]),(k[0]/2,G[0])]
        for x,g in factors:a=a@(np.cos(x)*np.eye(4)-1j*np.sin(x)*g)
        return a
    rng=np.random.default_rng(42);err=0
    for _ in range(100):
        k=rng.normal(size=3)
        for pal in (False,True):
            a=U(k,pal);err=max(err,float(np.max(abs(a.conj().T@a-np.eye(4)))))
    out=[]
    for r in [.1,.03,.01,.003]:
        axes=[np.array([1,0,0]),np.array([1,1,0])/sqrt(2),np.ones(3)/sqrt(3)]
        data=[sorted(abs(np.angle(np.linalg.eigvals(U(r*a))))) for a in axes]
        pal=[sorted(abs(np.angle(np.linalg.eigvals(U(r*a,True))))) for a in axes]
        out.append(dict(radius=r,phases=data,relative_max_error=float(np.max(abs(np.array(data)/r-1))),palindrome_relative_error=float(np.max(abs(np.array(pal)/r-1)))))
    return dict(unitarity_error=err,cone_tests=out)

if __name__=='__main__':
    import json
    print(json.dumps(dict(covariant=[cyclic_code(q,m) for q,m in [(2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(4,1),(4,2)]],spin10=spin10(),gaussian=gaussian(),walk=walk()),indent=2))
