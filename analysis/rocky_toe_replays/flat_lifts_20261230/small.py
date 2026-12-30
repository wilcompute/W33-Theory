"""Same contraction argument on the 24-cell, with integer enclosure of 1/sqrt(2)."""
from families import roots,np,json,search
from lift import Path,problem
from math import isqrt
def check():
    X=roots(4)
    E=np.argwhere(np.triu(np.isclose(X@X.T,.5),1))
    S=10**12;Q=10**6
    V=np.sign(X).astype(object)
    v=[[int(t)*isqrt(S*S//2) for t in row] for row in V]
    edges={(i,j) for i in range(24) for j in range(i+1,24) if sum(a*b for a,b in zip(v[i],v[j]))>S*S*4//10}
    assert len(edges)==96 and edges==set(map(tuple,E))
    d=json.loads(Path(__file__).with_name('small_witness.json').read_text())
    y,u=d['Y'],d['u']
    assert all(type(t)==int and abs(t)<S for row in y+u for t in row)
    D=np.zeros((96,144),dtype=np.int64)
    ss=0
    for e,(i,j) in enumerate(E.tolist()):
        num=0
        for a,b in ((i,j),(j,i)):
            for vec,off,width in ((v,0,4),(y,96,2)):
                for m in range(width):
                    r=vec[a][m]-2*vec[b][m]
                    num+=r*(2*u[a][m] if off==0 else y[a][m])
                    z=(r*Q+S)//(2*S)
                    assert 2*abs(2*S*z-r*Q)<=2*S
                    D[e,off+width*a+m]=z
        ss+=num*num
    assert ss*10**18 < (4*S*S)**2
    R=np.rint(np.linalg.pinv(D/Q)*Q).astype(np.int64)
    assert int(abs(R).max())*int(abs(D).max())*144+Q**2<2**63
    rr=sum(int(x)**2 for x in R.flat)
    ee=sum(int(x)**2 for x in (D@R-Q**2*np.eye(96,dtype=np.int64)).flat)
    assert rr<(100*Q)**2 and ee*10**4<Q**4
    return dict(seed_sq=ss,seed_denominator=4*S*S,inverse_sq=rr,scale=Q,product_error_sq=ee)
if __name__=='__main__':
    if not __debug__:raise ValueError('assertions required')
    print(json.dumps(check(),indent=2))
