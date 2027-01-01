from feedback import *
from scipy.stats import binom
def walk(n,c):
    p=(1+c)/2
    A=np.eye(2*n-1)-np.diag([p]*(2*n-2),1)-np.diag([1-p]*(2*n-2),-1)
    B=np.ones((len(A),2));B[:,0]=0;B[-1,0]=p
    r,t=np.linalg.solve(A,B)[n-1]
    b=np.tanh(n*np.arctanh(c))
    assert abs(2*r-1-b)<1e-11 and abs(t-(n*b/c if c else n*n))<1e-7
    return t
def memory(n,m):
    k=np.arange(m+1);b=2*k/m-1
    f=np.array([np.sign(x)*update(abs(x),n) for x in b])
    # Fit-free maximum-likelihood orientation branch given last signed excess.
    T=binom.pmf(k[None,:],m,(1+f[:,None])/2)
    assert np.allclose(T,T[::-1,::-1]) and np.allclose(T.sum(1),1)
    # Lump magnitudes so long-lived signs do not spoil conditioning
    r=m//2
    L=T[r:,r:].copy()
    L[:,1:]+=T[r:,:r][:,::-1]
    pi=np.linalg.solve(np.eye(r+1)-L.T+np.ones((r+1,r+1)),np.ones(r+1))
    assert np.min(pi)>-1e-10 and np.allclose(pi@L,pi)
    lo,hi=branches(n)
    times=[]
    for init,select in [(0,b[r:]<=lo),(hi,b[r:]>lo)]:
        sub=L[select][:,select]
        t=np.linalg.solve(np.eye(len(sub))-sub,np.ones(len(sub)))
        times.append(t[np.argmin(abs(b[r:][select]-init))])
    return [m,float(pi[b[r:]>lo].sum()),*times]
def test():
    a=branches(32)[1];r=profile(a,32)
    t=walk(32,r['contrast'])
    assert abs(walk(32,0)-1024)<1e-7
    return dict(votes=t,attempts=t/r['raw_pair_probability'],speedup=r['mean_heralded_votes']/t,
      memory={str(n):[memory(n,m) for m in [8,16,32,48,64]] for n in [32,36,48]})
if __name__=='__main__':print(test())
