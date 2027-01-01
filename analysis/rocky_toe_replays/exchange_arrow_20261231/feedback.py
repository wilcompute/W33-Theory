from law import *
from scipy.optimize import brentq,minimize_scalar
def contrast(b):
    h=vac[0];v=vac[3]
    a,c=np.sqrt([(19+b*b+16*b)/(323+b*b),(19+b*b-16*b)/(323+b*b)])
    def D(x):
        F=np.stack([x,Z@x,Z.conj().T@x],1)
        return (F*[1,a,c])@F.conj().T
    A=D(h);B1=D(v)
    H=1j*(A@B1-B1@A)
    return abs(np.trace(H@H@H).real/np.trace(H@H).real)
def gain(b):return np.arctanh(b)/np.arctanh(contrast(b))
def update(b,n):return np.tanh(n*np.arctanh(contrast(b)))
def branches(n):
    star=minimize_scalar(gain,bounds=(.01,.999),method='bounded',options={'xatol':1e-12})
    if n<star.fun:return []
    return [brentq(lambda x:gain(x)-n,a,z) for a,z in [(1e-3,star.x),(star.x,1-1e-12)]]
def profile(b,n):
    G=study(b)
    p,T=G['p'],G['T']
    flows=T*p
    ok=flows>0
    entropy=(flows[ok]*np.log(flows[ok]/flows.T[ok])).sum()
    assert np.allclose(p, np.array([323+b*b,19+b*b+16*b,19+b*b-16*b])/(361+3*b*b))
    D=G['D']; C=G['C'];L=G['L']
    H=1j*(D[:,None]@D[None,:]-D[None,:]@D[:,None])
    assert abs(np.linalg.eigvalsh(H)).max()<1
    assert np.allclose(np.trace(H@H@H,axis1=-2,axis2=-1),3*L)
    # A heralded order test followed by a Yukawa test on fresh systems.
    score=G['score'];conflict=G['conflict']
    prob=score/166*conflict/36
    m=np.isclose(prob,prob.max(),atol=1e-13,rtol=1e-10)
    assert np.array_equal(m,G['opt']) and m.sum()==72
    mask=m&(L[None,:,:]>0)
    assert mask.sum()==36 and np.all(G['J'][mask]>0) and np.all(G['J'][m&~mask]<0)
    c=contrast(b)
    y=np.sqrt(p/p[0]);delta=(y[0]-y[1])*(y[0]-y[2])*(y[1]-y[2]);var=sum((y-y.mean())**2)
    assert np.isclose(C.max(),var**2) and np.isclose(c,(delta/var)**2/np.sqrt(3))
    assert np.allclose(abs((3*L[None,:,:]*m/C.max())[m]),c)
    a,j,k=np.argwhere(mask)[0]
    ratios=(G['S'][a]/G['S'][a,:,:1])
    slopes=(update(b+1e-6,n)-update(b-1e-6,n))/2e-6
    accept=((1+c)/2)**n+((1-c)/2)**n
    return dict(n=n,b=b,contrast=c,consensus=accept,mean_heralded_votes=n/accept,
        raw_pair_probability=C.max()/12,feedback_slope=slopes,clock_p=p.tolist(),
        clock_KL=entropy,clock_flow=float(flows[2,1]-flows[1,2]),J_abs=float(G['J'][mask].mean()),
        mass_ratios=ratios[[j,k]].tolist(),positive=36,negative=36,
        U_D_swap_reverses=bool(np.allclose(G['J'],-G['J'].swapaxes(1,2))))
def test():
    v=minimize_scalar(gain,bounds=(.01,.99999),method='bounded')
    grid=np.linspace(.002,.999,800)
    f=np.array([gain(b) for b in grid])
    assert 31<v.fun<32 and np.count_nonzero(np.diff(np.sign(np.diff(f))))==1
    rows=[profile(b,n) for n in (32,36,48) for b in branches(n)]
    for b in [.02,.1,.2,.5,.8,.99]:
        profile(b,1)
    return dict(critical_votes=v.fun,critical_bias=v.x,rows=rows)
if __name__=='__main__':print(test()['rows'][:2])
