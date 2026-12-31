"""Quantized harmonic tangent comparator and diffusion from randomly oriented triangle loops."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'fibre_exchange_20261230'))
from fibre import np,solve,null_space,combinations
def basis(t):
    X,w,_=solve(t,np.zeros(720))
    i,j=w.E.T
    V=np.zeros((840,120,8))
    V[np.arange(120),np.arange(120)]=X
    V[np.arange(120,840),i]=X[j];V[np.arange(120,840),j]=X[i]
    vertical=null_space(V.reshape(840,960)).reshape(120,8,-1)
    G=X@X.T
    B=np.einsum('iak,ja->ijk',vertical,X)
    triangles=sorted(set(q for tetra in w.T for q in combinations(tetra,3)))
    L=[]
    for tri in triangles:
        for a,b,c in (tri,tri[1:]+tri[:1],tri[2:]+tri[:2]):
            L.append(-B[a,c]+B[c,a]+2*G[b,c]*B[a,b]-2*G[a,b]*B[c,b])
    mask=np.eye(120,dtype=bool)
    mask[i,j]=mask[j,i]=True
    A=B+B.transpose(1,0,2)
    pairs=np.where(np.triu((mask@mask)&~mask,1))
    probe=A[pairs]
    _,s,W=np.linalg.svd(probe,full_matrices=False)
    assert s[91]>1e-8 and s[92]<1e-8
    return X,mask,pairs,probe@W[:92].T,np.array(L)@W[:92].T
def sweep(t):
    X,m,(i,j),A,L=basis(t)
    K=A.T@A; D=L.T@L/len(L)
    f=np.sqrt(np.linalg.eigvalsh(K))
    ev=np.linalg.eigvalsh(D)
    return [t,f.min(),f.max(),ev.min(),ev.max(),np.trace(D),np.linalg.slogdet(K)[1]]

def trial(t):
    X,mask,(i,j),A,L=basis(t)
    K=A.T@A
    D=L.T@L/len(L)
    d,U=np.linalg.eigh(D)
    S=(U*np.sqrt(d))@U.T
    V=(U/np.sqrt(d))@U.T
    e,Y=np.linalg.eigh(S@K@S)
    om=np.sqrt(e)
    # q = S Y Q, p= S^{-1}Y P
    Xq=(S@Y/np.sqrt(2*om))
    Xp=(V@Y*np.sqrt(om/2))
    assert abs((Xq@Xq.T)@(Xp@Xp.T)-np.eye(92)/4).max()<1e-8
    # Random signed row kick, covariance D. Length of the kick is set to one for the reported coefficient.
    heating=.5*np.trace(K@D)
    assert abs(heating-.5*sum(om**2))<1e-16
    # local energy of each visible normal mode, half to each endpoint
    a=(A@S@Y/om)**2
    bins=np.zeros((120,92));np.add.at(bins,i,a/2);np.add.at(bins,j,a/2)
    assert np.allclose(bins.sum(0),1)
    sites=1/(bins*bins).sum(0)
    # Thermal entropy at the first gap and at one external reference temperature
    def entropy(T):
        b=om/T
        return float(np.sum(b/np.expm1(b)-np.log(-np.expm1(-b))))
    return dict(t=t,gap=om[0],highest=om[-1],effective_sites_min=sites.min(),
            effective_sites_max=sites.max(),purity_test=abs(Xq.T@Xp-.5*np.eye(92)).max(),
            zero_point=om.sum()/2,heating=heating,softest_mobility=d.min(),
            entropy_at_gap=entropy(om[0]),entropy_at_micro=entropy(1e-6))
if __name__=='__main__':print(json.dumps([trial(t) for t in (.1,.05,.025,.0125)],indent=2))
