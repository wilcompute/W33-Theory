"""Physical mode convention is a column in the orthonormal trace basis."""
from transition_net import *
def unitary(ix,J):
    w=np.sqrt(np.r_[1,1,1,np.full(24,2)])
    A=(point(ix)@J.reshape(27,-1)).reshape(27,27)
    B=A.T*w[:,None]/w
    assert np.allclose(B,B.T)
    I=np.eye(27);H=B-2*I
    u=B/3-I+1j*B@(6*I-B)/9
    ev,V=np.linalg.eigh(H)
    assert np.allclose(u,(V*np.exp(.5j*np.pi*ev))@V.T)
    assert np.allclose(u@u@u@u,I)
    return u,H
def mesh(U):
    M=U.copy();steps=[];last=np.zeros(27,dtype=int)
    for block in components(abs(U)>1e-10):
        for j,i in enumerate(block):
            for k in block[j+1:]:
                a,b=M[i,i],M[k,i]
                if abs(b)<1e-10:continue
                c,d=np.array([a,b])/np.hypot(abs(a),abs(b))
                R=np.array([[c.conjugate(),d.conjugate()],[-d,c]])
                M[[i,k]]=R@M[[i,k]]
                layer=int(max(last[i],last[k])+1);last[i]=last[k]=layer
                steps.append((layer,int(i),int(k),R.conj().T))
    phases=np.angle(M.diagonal())
    assert np.allclose(M,np.diag(np.exp(1j*phases)))
    return phases,sorted(steps,reverse=True,key=lambda a:a[0])
def replay(U,phases,steps,rng,sigma,eta):
    M=np.diag(np.exp(1j*phases))
    for l,i,k,R in steps:
        M[[i,k]]=np.sqrt(eta)*np.exp(1j*rng.normal(0,sigma,(2,1)))*(R@M[[i,k]])
    s=np.linalg.norm(M)**2/27
    return s,abs(np.trace(U.conj().T@M))**2/(729*s),np.linalg.svd(M,compute_uv=False)[-1]**2
def paulis(U):
    digits=np.array(list(itertools.product(range(3),repeat=3)));w=np.exp(2j*np.pi/3)
    ok=[]
    for x in digits:
        p=(digits+x)%3@[9,3,1]
        for z in digits:
            B=(U[:,p]*w**(digits@z))@U.conj().T
            a=abs(B).argmax(0);q=(digits[a]-digits)%3
            if not np.all(q==q[0]):continue
            v=B[a,np.arange(27)]
            if min(abs(v))<1-1e-8:continue
            if max(abs(w**(digits@digits.T)@v.conj()))>27-1e-8:ok.append([x.tolist(),z.tolist()])
    return ok
def run():
    J,_=product();counts=Counter();examples=[];rng=np.random.default_rng(773)
    for i,j in itertools.product(left,right):
        U,H=unitary([i,j],J);p,s=mesh(U)
        assert np.allclose(replay(U,p,s,rng,0,1),1)
        counts[str((len(s),s[0][0]))]+=1
        if (i,j) not in [(0,4),(0,12)]:continue
        trials=np.array([replay(U,p,s,rng,.01,.999) for _ in range(500)])
        examples.append(dict(ix=[i,j],depth=s[0][0],count=len(s),mean=trials.mean(0).tolist(),
            byproducts=paulis(U),phases=p.tolist(),couplers=[[l,a,b,R.real.tolist(),R.imag.tolist()] for l,a,b,R in s]))
    return dict(count_depth=counts,examples=examples)
if __name__=='__main__':print(json.dumps(run(),indent=2))
