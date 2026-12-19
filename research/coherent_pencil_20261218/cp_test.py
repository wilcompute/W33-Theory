"""Eliminate both lists of mass weights using the generalized spectrum."""
from inverse import mixing,PAIRS,pencil
import itertools,json,numpy as np

def invariant(A,B):
    lam,W=np.linalg.eig(np.linalg.solve(B.T,A.T).T)
    if max(abs(lam.imag)/abs(lam))>1.e-7:return None
    G=W.conj().T@W
    r=abs((G[0,1]*G[1,2]*G[2,0]).imag)/abs(np.linalg.det(W))**2
    vd=np.prod([abs(lam[i]-lam[j]) for i,j in itertools.combinations(range(3),2)])
    q=abs(np.linalg.det(A@B-B@A))/(2*abs(np.linalg.det(B))**2*vd)
    assert abs(r/q-1)<1e-7
    return float(q)
out=[]
for i,p in enumerate(PAIRS):
    q=invariant(*pencil(mixing(),p))
    if q is not None:out.append([i,q])
def ratio(G):
    return abs((G[0,1]*G[1,2]*G[2,0]).imag)/abs(np.linalg.det(G))

def filter_test(G):
    err=[]
    for i,t in enumerate([.153,3.1,.49]):
        Gp=G+(t*t-1)*np.outer(G[:,i],G[i,:])/G[i,i]
        err.append(abs(ratio(Gp)-t*t*ratio(G)))
        G=Gp
    return max(err)

def equi(a,phase):
    b=a*np.exp(1j*phase)
    return np.array([[1,a,b.conjugate()],[a,1,a],[b,a,1]])

controls={}
for name,G in [('hesse',equi(.5,np.pi/3)),('witting',equi(1/np.sqrt(3),np.pi/6))]:
    controls[name]=[ratio(G),filter_test(G)]
    assert abs(ratio(G)-1/np.sqrt(12))<1.e-10 and controls[name][1]<1.e-9
d=json.load(open('result.json'))['example']
Z=np.array(d['spinors'])
Z=Z[...,0]+1j*Z[...,1]
G=(Z.conj().T@Z)**2
assert abs(ratio(G)/d["t"]**2-dict(out)[d['branch']])<1e-6
res=[]
for i,q in out:
    A,B=pencil(mixing(),PAIRS[i])
    _,W=np.linalg.eig(np.linalg.solve(B.T,A.T).T)
    F=W.conj().T@W
    t2=1/(q*np.sqrt(12))
    for j in range(3):
        H=F+(t2-1)*np.outer(F[:,j],F[j,:])
        norm=np.sqrt(np.real(np.diag(H)))
        H=H/np.outer(norm,norm)
        assert abs(ratio(H)-1/np.sqrt(12))<1e-7
        for a in [.5,1/np.sqrt(3)]:
            res.append([max(abs(abs(H[np.triu_indices(3,1)])-a)),i,j,a,np.sqrt(t2)])
print(json.dumps(dict(ratios=out,controls=controls,continuous=ratio(G),
    minimum=min(dict(out).values()),gap=min(dict(out).values())*np.sqrt(12),
    best_by_target=[min(x for x in res if x[3]==a) for a in [.5,1/np.sqrt(3)]]),indent=2))
