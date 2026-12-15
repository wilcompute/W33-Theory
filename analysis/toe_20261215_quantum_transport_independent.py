import numpy as np
from itertools import product, combinations, permutations
from scipy.linalg import eigh
from math import factorial
import json
V=np.array([v for v in product(range(3),repeat=4) if next((x for x in v if x),0)==1])
J=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
A=(V@J@V.T%3==0).astype(float)-np.eye(40)
lines=[('E',i) for i in range(6)]+[('Q',i) for i in range(6)]+[('L',i,j) for i in range(6) for j in range(i+1,6)]
classes=[]
for l in lines:
    v=np.zeros(7,dtype=int)
    if l[0]=='E':v[l[1]+1]=1
    elif l[0]=='Q':v[0]=2;v[1:]=-1;v[l[1]+1]=0
    else:v[0]=1;v[l[1]+1]=v[l[2]+1]=-1
    classes.append(v)
C=np.array(classes); inter=C@np.diag([1]+[-1]*6)@C.T
tri=[t for t in combinations(range(27),3) if all(inter[i,j]==1 for i,j in combinations(t,2))]
assert len(tri)==45
N=np.array([[int(j in t) for j in range(27)] for t in tri]);B=N@N.T-3*np.eye(45)
transport=[]
for mat,r,s,mu in [(A,2,-4,4),(B,3,-3,3)]:
    n=len(mat);assert np.all(mat.sum(0)==12)
    assert np.allclose(mat@mat,(12-mu)*np.eye(n)+(r+s)*mat+mu*np.ones((n,n)))
    for adj in [0,1]:
        b=next(i for i in range(1,n) if mat[0,i]==adj)
        for E in [0,5,8,9,11,12.000001]:
            for gamma in [.1,1,3]:
                H=(E+1e-10j)*np.eye(n)-mat.astype(complex);H[0,0]+=1j*gamma;H[b,b]+=1j*gamma
                G=np.linalg.inv(H);T=4*gamma**2*abs(G[0,b])**2
                d=np.array([1/n,(-s-(12-s)/n)/(r-s),1-1/n-(-s-(12-s)/n)/(r-s)])
                o=np.array([1/n,(adj-(12-s)/n)/(r-s),-1/n-(adj-(12-s)/n)/(r-s)])
                gp=np.sum((d+o)/(E-np.array([12,r,s])));gm=np.sum((d-o)/(E-np.array([12,r,s])))
                expected=gamma**2*(gp-gm)**2/((1+gamma**2*gp**2)*(1+gamma**2*gm**2))
                assert abs(T-expected)<1e-6
                transport.append(abs(T-expected))
rotor=[]
for r in [.0145947051,.05,.1,.25,.5,1,2,4]:
    es=[]
    for N in [3,9,27,81,161]:
        n=np.arange(N)-(N-1)//2;S=np.roll(np.eye(N),1,axis=0);E=[]
        for k in range(3):
            fs=np.array([(n+int(i<k)+(N-1)//2)%N-(N-1)//2 for i in range(4)])
            H=np.diag(r/2*(fs**2).sum(0)+1/r)-(S+S.T)/(2*r)
            E.append(eigh(H,subset_by_index=[0,0],eigvals_only=True)[0])
        es.append([N,E[0],E[1]-E[0],E[2]-E[0]])
    assert max(abs(np.array(es[-1][1:])-np.array(es[-2][1:])))<1e-8
    rotor.append([r,es])
x=1-np.sqrt(2);y=2**(-.25);z=.5;u=np.array([x,y,np.sqrt(1-x*x-y*y)]);v=np.array([y,z,-np.sqrt(1-y*y-z*z)]);U=np.array([u,v,np.cross(u,v)])
ns=[]
for n in range(3):
    src=[0]*n+[1];M=U[np.ix_(src,src)]
    amp=sum(np.prod(M[np.arange(len(src)),p]) for p in permutations(range(len(src))))/factorial(n)
    assert abs(amp-(-.5 if n==2 else .5))<1e-12;ns.append(float(amp))
heavy=[]
for g in [0,.1,.5,1,2,4,10]:
    D=g*np.array([[1,-1,0],[1,0,-1],[0,1,-1]]);K=np.eye(3)+D.T@D;J=np.vstack((np.eye(3),-D));H=np.hstack((D,np.eye(3)))
    assert np.max(abs(H@J))<1e-12 and np.max(abs(J.T@J-K))<1e-12
    ev,Q=eigh(K);R=(Q/np.sqrt(ev))@Q.T;M=np.ones((3,3))-np.eye(3);sv=np.linalg.svd(R@M@R,compute_uv=False)
    assert np.allclose(sv,[2,1/(1+3*g*g),1/(1+3*g*g)])
    heavy.append([g,ev.tolist(),sv.tolist(),np.linalg.svd(H,compute_uv=False).tolist()])
print(json.dumps(dict(transport_checks=len(transport),max_transport_error=max(transport),rotor=rotor,NS=ns,heavy=heavy),indent=2))
