"""A finite static history with a successor selected by measured current and exchange-count time."""
import numpy as np,json
from bonds import signed
def run(reverse):
    # A ring of bonds with a common conserved current plus counterpropagating channels.
    n=8
    gap=np.linspace(.2,.9,n)
    p=np.stack([(.6+gap)/2,(.6-gap)/2],1)*reverse
    J=signed(p).sum(-1)
    # Remove one edge to obtain an open history, anchor at one endpoint.
    order=[0 if J[0]>0 else n-1]
    while len(order)<n:
        i=order[-1]
        nxt=[j for j in (i-1,i+1) if 0<=j<n and (j-i)*J[min(i,j)]>0]
        assert len(nxt)==1
        order.append(nxt[0])
    I=np.eye(4)
    X=np.array([[0,1],[1,0]])
    Z=np.diag([1.,-1.])
    psi=np.kron([1,1],[1,1j])/2
    H=np.zeros((4*n,4*n),complex)
    state=np.zeros(4*n,complex)
    ent=[]
    section=lambda i:slice(4*i,4*i+4)
    for i,j in zip(order,order[1:]):
        state[section(i)]=psi
        a,b=signed(p[min(i,j)])
        A=a*np.kron(X,X)+b*np.kron(Z,np.eye(2))
        w,V=np.linalg.eigh(A)
        U=(V*np.exp(-1j*w))@V.T
        H[section(i),section(i)]+=I
        H[section(j),section(j)]+=I
        H[section(j),section(i)]-=U
        H[section(i),section(j)]-=U.conj().T
        psi=U@psi
        ent.append(float(4*abs(np.linalg.det(psi.reshape(2,2)))**2))
    state[section(order[-1])]=psi
    residual=np.linalg.norm(H@state/np.sqrt(n))
    assert residual<1e-12 and max(ent)>.01 and min(np.linalg.eigvalsh(H))>-1e-12
    return dict(order=order,residual=residual,records=ent)
if __name__=='__main__':print(json.dumps([run(s) for s in (1,-1)],indent=2))
