"""Magnetic stiffness via ground-state weighted electrical network."""
import json
import numpy as np

def test(n, edges, potential):
    V=np.diag(np.array(potential,dtype=float))
    N=len(edges)
    B=np.zeros((N,n))
    def H(theta):
        mat=V.astype(complex)
        for i,j,t,a in edges:
            mat[i,j]-=t*np.exp(1j*theta*a)
            mat[j,i]-=t*np.exp(-1j*theta*a)
        return mat
    lam,U=np.linalg.eigh(H(0))
    p=np.abs(U[:,0])
    c=np.array([t*p[i]*p[j] for i,j,t,_ in edges])
    a=np.array([a for _,_,_,a in edges],dtype=float)
    for k,(i,j,*_) in enumerate(edges): B[k,j]=1; B[k,i]=-1
    Q=B[:,1:]
    x=np.linalg.solve(Q.T@(c[:,None]*Q),-Q.T@(c*a))
    w=a+Q@x
    q=2*np.dot(c,w*w)
    # Independent dual solution in a basis of cycle currents.
    U0,_,_=np.linalg.svd(B,full_matrices=True)
    C=U0[:,n-1:].T
    phase=C@a
    dual=2*phase@np.linalg.solve((C/c)@C.T,phase) if len(phase) else 0.0
    assert abs(dual-q)<1e-12
    h=0.001
    fd=(np.linalg.eigvalsh(H(h))[0]+np.linalg.eigvalsh(H(-h))[0]-2*lam[0])/h**2
    assert abs(fd-q)<2e-7
    # Independent spectral perturbation formula.
    d1=np.zeros((n,n),complex); d2=np.zeros((n,n))
    for i,j,t,a in edges:
        d1[i,j]-=1j*t*a; d1[j,i]+=1j*t*a
        d2[i,j]+=t*a*a; d2[j,i]+=t*a*a
    perturb=p@d2@p-2*np.sum(abs(U[:,1:].conj().T@d1@p)**2/(lam[1:]-lam[0]))
    assert abs(perturb-q)<1e-12
    return dict(hessian=q,finite_difference=fd,spectral=perturb, dual_cycle=dual, series=2/np.sum(1/c))

out={}
for n in (3,6,12):
    out[f'ring{n}']=test(n,[(i,(i+1)%n,1,int(i==0)) for i in range(n)],[0]*n)
    assert abs(out[f'ring{n}']['hessian']-2/n**2)<1e-12
out['tree']=test(5,[(i,i+1,1,.1+i) for i in range(4)],[0]*5)
assert abs(out['tree']['hessian'])<1e-12
for l in range(3,7):
    n=2*l+1
    w=[(i,i+1,.3,0) for i in range(n-1)]+[(i,i+l,.2,1) for i in range(n-l)]
    out[f'configuration_cycle{l}']=test(n,w,list(reversed(range(l+1)))+list(range(1,l+1)))
print(json.dumps(out,indent=2))
