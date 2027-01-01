"""Gate a nine-state return on emission into the unbroken gauge generators."""
from law import *
from gauge import generators
from scipy.linalg import null_space
def test(b):
    t=list(generators())
    H=np.zeros((2,3,3),complex);H[0,0,0]=H[1,0,1]=1
    zero=np.zeros_like(H)
    G=np.stack([zero]*8+[x@H for x in t]+[-H@x for x in t]).reshape(24,-1)
    N=null_space(np.vstack([G.real.T,G.imag.T]))
    assert N.shape==(24,12)
    out={}
    for (left,right),states in [((0,1),{'Q':(0,1),'exotic':(0,0)}),((2,0),{'uc':(2,0),'dc':(0,0)}),((1,2),{'L':(1,2),'ec':(0,2),'N':(0,0)})]:
        for name,(i,j) in states.items():
            A=np.zeros((3,3),complex);A[i,j]=1
            V=np.zeros((24,3,3),complex)
            for k,x in enumerate(t):
                V[8*left+k]=x@A
                V[8*right+k]=-A@x
            assert np.isclose(np.linalg.norm(V)**2,8/3)
            f=np.linalg.norm(N.T@V.reshape(24,-1))**2/(8/3)
            a=f/9
            P=np.roll(np.eye(3),1,axis=0)
            p=np.linalg.solve(np.eye(3)-a*((1+b)*P+(1-b)*P.T)/2,[(1-a),0,0])
            out[name]=[float(f),*np.sqrt(p[1:]/p[0]).tolist()]
    return out
if __name__=='__main__':print(test(.8))
def variants(b):
    f=test(b)
    def matrices(name):
        a,c=f[name][1:]
        return np.array([(V*d)@V.conj().T for d in [[1,a,c],[1,c,a]] for h in vac for V in [np.stack([h,Z@h,Z.conj().T@h],axis=1)]])
    Q,A,B1=map(matrices,['Q','uc','dc'])
    def comm(M,N):return M[:,None]@N[None,:]-N[None,:]@M[:,None]
    def norm(m):return (abs(m)**2).sum((-2,-1))
    K=comm(A,B1)
    cost=norm(comm(Q,A))[:,:,None]+norm(comm(Q,B1))[:,None,:]+norm(K)[None,:,:]
    def mass(M):
        t=(Q[:,None,None].transpose(0,1,2,4,3)@np.array([Y(h) for h in np.eye(3)])@M[None,:,None]).reshape(12,12,3,9)
        ev,H=np.linalg.eigh(t.conj()@t.swapaxes(-1,-2))
        U,S,_=np.linalg.svd((H[...,-1,None]*t).sum(2).reshape(12,12,3,3))
        return ev[...,-1],U,S
    a,U,s=mass(A);d,V,t=mass(B1)
    score=cost*(a[:,:,None]+d[:,None,:])
    m=np.isclose(score,score.max(),atol=1e-12,rtol=1e-10)
    i,j,k=np.where(m)
    W=U[i,j].conj().swapaxes(-1,-2)@V[i,k]
    J=(W[:,0,0]*W[:,1,1]*W[:,0,1].conj()*W[:,1,0].conj()).imag
    L=np.linalg.det(K[j,k]).imag
    c=3*L/np.maximum(1e-12,norm(K[j,k]))
    return dict(count=int(m.sum()),J_abs=float(abs(J).max()),contrast=float(abs(c).max()),same_sign=bool(np.all(J*c>0)),ratios=[(v/v[0]).tolist() for v in (s[i[0],j[0]],t[i[0],k[0]])])
def closed():
    from scipy.optimize import minimize_scalar,brentq
    def gain(x):return np.arctanh(x)/np.arctanh(variants(x)['contrast'])
    star=minimize_scalar(gain,bounds=(.1,.9999),method='bounded')
    n=int(np.ceil(star.fun))
    results=[]
    for lo,hi in [(.1,star.x),(star.x,.9999)]:
        b=brentq(lambda x:gain(x)-n,lo,hi)
        f=lambda x:np.tanh(n*np.arctanh(variants(x)['contrast']))
        info=variants(b)
        assert info['same_sign'] and abs(f(b)-b)<1e-8
        results.append(dict(b=b,n=n,slope=(f(b+1e-6)-f(b-1e-6))/2e-6,**info))
    return dict(critical=star.fun,states=results,channels=test(b))
