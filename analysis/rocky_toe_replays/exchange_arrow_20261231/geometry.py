from feedback import *
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'interacting_slices_20261231'))
from matter import edges,branches as costs

def kernel(h):
    a=np.array([[1,1,1,1],[1,-1,-1,1],[-1,1,-1,1],[-1,-1,1,1],[0,0,0,0]],float)
    l=np.repeat(costs(),2)
    assert all(n==(8 if 4 in e else 6) for e,n in zip(edges,l[::2]))
    X=np.array([d*(a[i]-a[j]) for i,j in edges for d in (1,-1)])
    def prob(z):return np.exp(-(.5*np.log(2)+z)*l+h*X[:,-1])/2
    z=brentq(lambda z:prob(z).sum()-1,-.1,abs(h)+.1,xtol=1e-15)
    p=prob(z);mu=p@l;v=p@X/mu
    R=X-l[:,None]*v
    G=(R.T*p)@R/mu
    KL=p@np.log(p/p.reshape(-1,2)[:,::-1].flatten())/mu
    assert np.isclose(KL,2*h*v[-1])
    assert np.allclose(G,np.diag(G.diagonal())) and np.allclose(G.diagonal()[:3],G[0,0])
    return z,v[-1],G[0,0],G[-1,-1],KL,p[l==8].sum()
def row(h):
    z,v,s,t,kl,r=kernel(h)
    e=1e-4
    l=np.array(kernel(h-e));u=np.array(kernel(h+e))
    assert abs((u[0]-l[0])/2/e-v)<1e-8 and abs((u[1]-l[1])/2/e-t)<1e-8
    assert np.allclose(kernel(-h),[z,-v,s,t,kl,r])
    slip=None if h==0 else -np.log(u[2]/l[2])/np.log(u[3]/l[3])
    return [h,np.tanh(h),r,v,s,t,kl,slip]
def test():
    out=[row(0)]
    for n in (32,33,34,36,48):
        out.append(row(np.arctanh(branches(n)[1])))
    return out
if __name__=='__main__':print(test())
