import numpy as np
from itertools import product
from scipy.linalg import expm
import json
def run(N,cyclic):
    E=[(0,1),(1,2),(2,3),(3,0)];m=N//2;D=np.zeros((4,4),int)
    for j,(a,b) in enumerate(E):D[a,j]=-1;D[b,j]=1
    def g(s,f):return D@f-np.eye(4,dtype=int)[s]+np.eye(4,dtype=int)[0]
    def ok(s,f):return not np.any(g(s,f)%N if cyclic else g(s,f))
    states=[(s,f) for s in range(4) for f in product(range(-m,m+1),repeat=4) if ok(s,f)]
    ix={x:i for i,x in enumerate(states)};n=len(states)
    def target(s,f):
        f=tuple((a+m)%N-m for a in f) if cyclic else tuple(f)
        return ix.get((s,f))
    hops=[];checks=0
    for e,(a,b) in enumerate(E):
        H=np.zeros((n,n))
        for i,(s,f) in enumerate(states):
            if s!=a:continue
            q=list(f);q[e]+=1;j=target(b,q)
            if j is not None:H[j,i]=H[i,j]=1;checks+=1
        hops.append(H)
    P=np.zeros((n,n))
    for i,(s,f) in enumerate(states):
        j=target(s,[x+1 for x in f])
        if j is not None:P[j,i]=1;checks+=1
    B=P+P.T; electric=np.diag([sum(x*x for x in f)/2 for _,f in states]);out=[]
    for r in [.05,.2,1,4]:
        dt=.05;T=2;Gs=[expm(-1j*dt*r*electric/2),expm(1j*dt*B/(4*r)),*[expm(-1j*dt*h/2) for h in hops]];seq=Gs+Gs[::-1];U=np.eye(n,dtype=complex)
        for M in seq:U=M@U
        H=r*electric-B/(2*r)+sum(hops); exact=expm(-1j*T*H)
        z=np.zeros(n,complex);z[ix[(0,(0,0,0,0))]]=1;w=np.linalg.matrix_power(U,40)@z;w0=exact@z
        prob=[float(sum(abs(w[i])**2 for i,(p,f) in enumerate(states) if p==a)) for a in range(4)]
        err=float(np.linalg.norm(U.conj().T@U-np.eye(n)));assert err<1e-10
        out.append(dict(r=r,p=prob,trotter_state_fidelity=float(abs(np.vdot(w,w0))**2),unitarity=err))
    return dict(N=N,cyclic=cyclic,dimension=n,gaussTransitions=checks,rows=out)
if __name__=='__main__':print(json.dumps([run(N,c) for N in [3,5,9] for c in [True,False]],indent=2))
