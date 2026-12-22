import numpy as np, itertools, json
from numpy.linalg import eigvalsh,eigh,norm,matrix_rank
def graph(q):
    vec=[]
    for ps in itertools.combinations(range(4),2):
        free=[(i,j) for i in range(2) for j in range(ps[i]+1,4) if j not in ps]
        for v in itertools.product(range(q),repeat=len(free)):
            B=np.zeros((2,4),dtype=int)
            for i,p in enumerate(ps): B[i,p]=1
            for (i,j),x in zip(free,v): B[i,j]=x
            if (B[0,:2]@B[1,2:]-B[0,2:]@B[1,:2])%q: continue
            a=np.zeros(q*q,complex)
            for z in itertools.product(range(q),repeat=2):
                w=np.array(z)@B%q
                a[w[0]+q*w[1]]=np.exp(2j*np.pi*((pow(2,-1,q)*(w[:2]@w[2:]))%q)/q)
            vec.append(a/norm(a))
    V=np.stack(vec);G=V.conj()@V.T
    A=np.where(np.isclose(abs(G),q**-.5,atol=1e-8),G*np.sqrt(q),0)
    A=np.rint(A.real)+1j*np.rint(A.imag)
    return A
def central(q,f):
    if f==0:return 0.,q/(q+1)
    p=q/(q+1)
    lo,hi=-.55,.55
    for _ in range(57):
        e=(lo+hi)/2
        poly=e**3-e-f*(e*e-p)
        if poly>0:lo=e
        else:hi=e
    e=(lo+hi)/2
    z=(e*e-p)/(3*e*e-1-2*f*e)
    return e,z
results=[]
for q in [3,5,7]:
    A=graph(q);N=len(A);L=np.sqrt(q)*(q+1);D=A/L
    assert np.max(abs(D@D@D-D))<1e-12
    P0=np.eye(N)-D@D
    Pp=(D@D+D)/2;Pm=(D@D-D)/2
    v=np.eye(N)[:,0];w=[P@v for P in (Pm,P0,Pp)]
    weights=np.array([norm(z)**2 for z in w])
    assert np.max(abs(weights-[1/(2*(q+1)),q/(q+1),1/(2*(q+1))]))<1e-13
    K=np.column_stack([z/norm(z) for z in w]);u=K.conj().T@v
    maxerr=0.;reserr=0.
    for f in [-.4,-.2,-.01,0,.01,.2,.4]:
        H=D+f*np.outer(v,v)
        ev=eigvalsh(H)
        T=np.diag([-1.,0.,1.])+f*np.outer(u,u.conj())
        t,U=eigh(T)
        exact=np.sort(np.r_[np.repeat(-1,(q*q-1)//2),np.repeat(0,q*(q*q+1)-1),np.repeat(1,(q*q-1)//2),t])
        maxerr=max(maxerr,float(np.max(abs(ev-exact))))
        c,z=central(q,f);reserr=max(reserr,abs(c-t[1]),abs(z-abs(u.conj()@U[:,1])**2))
    assert maxerr<1e-11 and reserr<1e-11
    # all q+1 rays adjacent via a fixed common isotropic line
    b=np.flatnonzero(A[0])[0]
    clique=[0,int(b)]+list(map(int,np.flatnonzero((abs(A[0])>0)&(abs(A[b])>0))))
    J=A[np.ix_(clique,clique)]
    assert len(clique)==q+1 and np.max(abs(J@J-q*np.eye(q+1)))<1e-9
    ranks=[int(matrix_rank(P[np.ix_(clique,clique)],tol=1e-8)) for P in (Pm,P0,Pp)]
    assert ranks==[(q+1)//2,q+1,(q+1)//2]
    f=.4;ev=eigvalsh(D+f*np.diag(np.isin(np.arange(N),clique)))
    p=q/(q+1);rr=[]
    for s in [-1,1]:
        T=np.diag([0.,s])+f*np.outer([np.sqrt(p),np.sqrt(1-p)],[np.sqrt(p),np.sqrt(1-p)])
        rr+=list(eigvalsh(T))*((q+1)//2)
    exact=np.sort(np.r_[rr,np.repeat([-1,0,1],[(q*q+1)//2-ranks[0],q*(q*q+1)-ranks[1],(q*q+1)//2-ranks[2]])])
    assert np.max(abs(ev-exact))<1e-11
    results.append(dict(q=q,N=N,port_weights=weights.tolist(),dark_zero=q*(q*q+1)-1,full_spectrum_error=maxerr,residue_error=reserr,clique=clique,clique_ranks=ranks,clique_spectrum_error=float(np.max(abs(ev-exact)))))
print(json.dumps(results,indent=2))
