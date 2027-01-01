import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'exchange_arrow_20261231'))
from species import test as emission
from vacuum import *
from scipy.optimize import minimize_scalar,brentq
frac={k:v[0] if v[0]>1e-12 else 0 for k,v in emission(.5).items()}
def profile(a,b):
    t=a*(1+b)/2;u=a*(1-b)/2
    return np.sqrt([1,(t+u*u)/(1-t*u),(u+t*t)/(1-t*u)])
def spread(y):return np.prod(abs(y-np.roll(y,1)))/sum((y-y.mean())**2)
def scan(k):
    def matrices(name):
        y=profile((frac[name]/9)**k,b)
        return np.array([(V*z)@V.conj().T for z in (y,y[[0,2,1]]) for h in vac for V in [np.stack([h,Z@h,Z.conj().T@h],axis=1)]])
    def gain(x):
        c=np.prod([spread(profile((frac[g]/9)**k,x)) for g in ['uc','dc']])/np.sqrt(3)
        return np.arctanh(x)/np.arctanh(c)
    opt=minimize_scalar(gain,bounds=(.05,.999999),method='bounded')
    n=int(np.ceil(opt.fun))
    b=brentq(lambda x:gain(x)-n,opt.x,.999999999)
    def mass(P,R):
        t=(P[:,None,None].transpose(0,1,2,4,3)@np.array([Y(h) for h in np.eye(3)])@R[None,:,None]).reshape(12,12,3,9)
        ev,H=np.linalg.eigh(t.conj()@t.swapaxes(-1,-2))
        U,S,_=np.linalg.svd((H[...,-1,None]*t).sum(2).reshape(12,12,3,3))
        return ev[...,-1],U,S
    Q,A,D,L,E=map(matrices,['Q','uc','dc','L','ec'])
    def cost(P,R):
        return np.linalg.norm(P[:,None]@R[None,:]-R[None,:]@P[:,None],axis=(-2,-1))**2
    u,U,s=mass(Q,A);d,V,t=mass(Q,D)
    C=cost(Q,A)[:,:,None]+cost(Q,D)[:,None,:]+cost(A,D)[None,:,:]
    score=C*(u[:,:,None]+d[:,None,:])
    i,j,l=np.where(np.isclose(score,score.max(),atol=0,rtol=1.e-11))
    W=(U[i,j].conj().swapaxes(-1,-2)@V[i,l])[:,::-1,::-1]
    J=(W[:,0,0]*W[:,1,1]*W[:,0,1].conj()*W[:,1,0].conj()).imag
    K=A[j]@D[l]-D[l]@A[j]
    c=3*np.linalg.det(K).imag/np.maximum(1e-20,cost(A,D)[j,l])
    e,_,v=mass(L,E)
    e=e*cost(L,E)
    V0=v[np.isclose(e,e.max(),atol=0,rtol=1e-11)]
    ratios=[M[:,::-1]/M[:,0,None] for M in [s[i,j],t[i,l],V0]]
    return dict(level=k,threshold=opt.fun,first=n,b=b,consistent=bool(np.allclose(np.tanh(n*np.arctanh(abs(c))),b)),winners=len(i),
       minmax=[[a.min(0).tolist(),a.max(0).tolist()] for a in ratios],J=float(abs(J).max()),CKM=abs(W[0]).tolist())
def test():
    return [scan(i) for i in range(1,4)]
if __name__=='__main__':
    for x in test():print(x['level'],x['first'],x['consistent'],x['winners'],x['b'],x['J'],[v[0][:2] for v in x['minmax']])
