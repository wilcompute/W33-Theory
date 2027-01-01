from vacuum import *
from sectors import group,t
from itertools import product
# Projectors multiplied by 60
p1=np.ones((60,60),int)
p4=4*np.array([[np.trace(P@Q.T)-1 for _,Q in group] for _,P in group])
p5=5*np.array([[np.trace(abs(R)@abs(S).T)-1 for S,_ in group] for R,_ in group])
for P in (p1,p4,p5): assert np.array_equal(P@P,60*P)
D=np.diag([P[0,0] for _,P in group])
B=np.diag([int(P[:2,:2].sum()==2) for _,P in group])
L=np.array([[int(np.array_equal(P,t[0]@t[1]@Q)) for _,Q in group] for _,P in group])
def ranks(V):
    return [int(np.linalg.matrix_rank(P@V@Q)) for P,Q in [(p1,p4),(p4,p5),(p1,p5)]]
def odd(V):
    assert np.array_equal(V,V.conj().T)
    return int(np.trace(p1@V@p4@V@p5@V).imag)
out=dict(single=ranks(D),pair=ranks(B),invariant=ranks(L+L.T))
V=B+D+1j*(B@L-L.T@B)
out['odd']=[odd(B+D),odd(V),odd(V.conj())]
print(out)
# Native pi-flux carrier in the static link approximation
I=np.eye(2);Z=np.diag([1,-1]);X=I[::-1]
G=[np.kron(X,I),np.kron(Z,X),np.kron(Z,Z)]
rng=np.random.default_rng(23)
checks=[]
for i,d in enumerate(dims):
    k=rng.normal(size=3)
    K=2*sum(g*v for g,v in zip(G,np.cos(k)))
    Q=(np.eye(4*d)-step(i,*coins(1,0),np.zeros(3)))/2
    H=np.kron(K,np.kron(Z,np.eye(4*d)))+np.kron(np.eye(4),np.block([[0*Q,Q],[Q.T.conj(),0*Q]]))
    m=np.linalg.svd(Q,compute_uv=False)
    expect=np.sort(np.repeat(m*m+4*sum(np.cos(k)**2),8))
    err=float(max(abs(np.sort(np.linalg.eigvalsh(H)**2)-expect)))
    assert err<1e-12
    checks.append(err)
out["squared_errors"]=checks
(p/"bridge.json").write_text(json.dumps(out,indent=1)+'\n')
