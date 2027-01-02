from cell import *
R=S[0,1]@S[1,2]
L=R-R.T
Pi=identity(N)+2*(L@L)/3
def parity(y):return (Pi@(Pi@y).T).T
def lift(y):return sum((r if i==3 else 1)*(y.reshape((3,)*12).swapaxes(i,i+6).reshape(N,N)-y/3) for i in range(4))
def guard(y):
    return .5*(lift(y)+parity(lift(parity(y))))
def charge(y):return L@y+(L@y.T).T
def test(ratio):
    global r
    r=ratio
    assert np.allclose((Pi@Pi).toarray(),np.eye(N)) and np.allclose(Pi@B,-B)
    rng=np.random.default_rng(27)
    v=rng.normal(size=(N,N))
    err=float(np.max(abs(charge(guard(v))-guard(charge(v)))))
    assert err<1e-11
    F=np.array([guard(np.outer(u,v)).ravel() for u,v in it.product(B.T,repeat=2)])
    G=F@F.T
    coeff=[float(np.trace(G@np.kron(q,q)).real/4) for q in [np.eye(2),X,Y,Z]]
    expected=[(64*r*r+6*r+117)/72,3*(1+r)/8,-9/8,3*(1+r)/8]
    assert np.allclose(G,sum(v*np.kron(q,q) for v,q in zip(expected,[np.eye(2),X,Y,Z])))
    return dict(error=err,gram=G.round(12).tolist(),coeff=coeff)
if __name__=='__main__':
    out={i:test(i) for i in (0,1,2,3)}
    print([v["coeff"] for v in out.values()])
    (p/'protect.json').write_text(json.dumps(out,indent=1)+'\n')
