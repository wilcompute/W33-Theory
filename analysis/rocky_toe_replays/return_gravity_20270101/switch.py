from shared import *
def sample(S,truncate=False,flat=False,unit=False):
    (A,B),M,D=blocks(5,S)
    if truncate:
        # rebuild the physical mask in the same deterministic order
        keep=[]
        for cells in it.product(list(it.combinations(range(4),2)),repeat=5):
            d=np.bincount(np.ravel(cells),minlength=4)-5*np.array([1,0,1,0])
            for start in range(-S,S+1,2):
                e=start+2*np.cumsum(d)
                if abs(e).max()<=S:keep.append(min(e)>=0)
        A,B=[T[keep,:][:,keep] for T in (A,B)]
        M,D=M[keep],D[keep]
    if unit:
        for T in [A,B]: T.data=np.sign(T.data)
    field=0 if flat else 1.5/(49*((S+1)/2)**2)*D
    def compare(a,b,full):
        g=gaps(a,b)
        rows=list(it.product(*(q[::4] for q in g))) if full else [[np.mean(q) for q in g]]
        val=[]
        for i,j in it.combinations(range(3),2):
            v=3*a*b
            T=.5*(v[i]*A+v[j]*B)
            for m in rows:
                H=T+diags(M@m+field)
                if len(D)<100:E=np.linalg.eigvalsh(H.toarray())[0]
                else:E=eigsh(H,k=1,which='SA',v0=np.random.default_rng(19).normal(size=len(D)),return_eigenvectors=False,tol=1.e-10)[0]
                val.append(E)
        return float(np.mean(val))
    return compare
if __name__=='__main__':
    out={}
    for args in [(1,),(2,True),(2,True,True,True),(2,False,True,True),(2,)]:
        f=sample(*args)
        d=f(*coins(.5,0),True)-f(n,n,True)
        out[str(args)]=d
        print(args,d,flush=True)
    assert abs(out['(1,)']-out['(2, True, True, True)'])<1.e-10
    f=sample(1)
    out['line']=[f(*coins(t,0),True) for t in np.arange(21)/20]
    print(out['line'])
    (p/'switch.json').write_text(json.dumps(out,indent=1)+'\n')
