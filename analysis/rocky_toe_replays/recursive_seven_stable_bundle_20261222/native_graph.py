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
