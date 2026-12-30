"""Integer residual certificate for unrestricted quadratic edge targets modulo placements and size."""
from contest import np,json
from dual import model
def setup():
    X,w,*_=model(120,1)
    i,j=w.E.T
    A=np.zeros((720,120,4))
    A[np.arange(720),i]=X[i]-X[j]
    A[np.arange(720),j]=X[j]-X[i]
    return X,i,j,A.reshape(720,480)
def blocks(i,j,Y):
    J=np.zeros((720,120,3))
    J[np.arange(720),i]=Y[i]-Y[j]
    J[np.arange(720),j]=Y[j]-Y[i]
    J=J.reshape(720,360)
    return J,.5*J@Y.ravel()
def find():
    X,i,j,A=setup()
    L,s,V=np.linalg.svd(A,full_matrices=True)
    B=L[:,470:]
    Y=np.random.default_rng(17).normal(size=(120,3))
    Y/=np.linalg.norm(Y)
    for k in range(40):
        J,f=blocks(i,j,Y)
        M=B.T@J
        if np.linalg.norm(B.T@f)<1e-12:break
        Y-=(M.T@np.linalg.solve(M@M.T,B.T@f)).reshape(Y.shape)
        Y/=np.linalg.norm(Y)
    u=-np.linalg.lstsq(A,f,rcond=1e-10)[0]
    return dict(u=np.rint(u*10**10).astype(int).tolist(),Y=np.rint(Y*10**10).astype(int).tolist())
def check(data):
    X,i,j,A=setup()
    u=np.array(data['u'],dtype=np.int64);Y=np.array(data['Y'],dtype=np.int64)
    J,_=blocks(i,j,Y/1e10)
    H=np.c_[A,J]
    Q=10**6
    R=np.rint(np.linalg.pinv(H)*Q).astype(np.int64)
    D=np.rint(H*Q).astype(np.int64)
    assert int(abs(R).max())*int(abs(D).max())*840+Q**2<2**63
    err=D@R-Q**2*np.eye(720,dtype=np.int64)
    # Independent integer enclosure of 600-cell coordinates in the same order.
    from math import isqrt
    from itertools import product,permutations
    S=10**10
    v=[[int(a==b)*s*S for a in range(4)] for b in range(4) for s in (1,-1)]
    v.extend([[s*(S//2) for s in p] for p in product((1,-1),repeat=4)])
    g=(S+isqrt(5*S*S))//4
    for p in permutations(range(4)):
        if sum(p[a]>p[b] for a in range(4) for b in range(a+1,4))%2:continue
        for a,b,c in product((1,-1),repeat=3):
            z=[a*g,b*(S//2),c*(g-S//2),0]
            v.append([z[t] for t in p])
    # Truncation below 1/S per coordinate. Adjacent dot product exceeds .8.
    edges={(a,b) for a in range(120) for b in range(a+1,120)
           if sum(x*y for x,y in zip(v[a],v[b]))>8*S*S//10}
    assert len(edges)==720 and edges==set(zip(i,j))
    ys=Y.tolist();us=u.reshape(120,4).tolist()
    assert max(abs(int(x)) for x in u)<S//5
    squares=0
    for e,(a,b) in enumerate(zip(i,j)):
        a,b=int(a),int(b)
        dx=[x-y for x,y in zip(v[a],v[b])]
        dy=[x-y for x,y in zip(ys[a],ys[b])]
        du=[x-y for x,y in zip(us[a],us[b])]
        numerator=2*sum(x*y for x,y in zip(dx,du))+sum(y*y for y in dy)
        squares+=numerator*numerator
        row=[0]*840
        for base,stride,dif in [(0,4,dx),(480,3,dy)]:
            for k,val in enumerate(dif):
                row[base+stride*a+k]=val
                row[base+stride*b+k]=-val
        assert all(abs(int(t)*(S//Q)-z)<=6000 for t,z in zip(D[e],row))
    # Each exact residual differs by at most 3.2/S. Total norm < 1.1e-8.
    assert squares*10**18 < 4*S**4
    rr=sum(int(x)**2 for x in R.flat)
    ee=sum(int(x)**2 for x in err.flat)
    assert rr < (460*Q)**2 and ee*10**6 < Q**4
    return dict(R_squared=rr,residual_squared=ee,scale=Q,seed_squared=squares,seed_scale=2*S*S,
                right_inverse_bound=500,contraction_bound=.54,guaranteed_target_radius=1e-8)
if __name__=='__main__':
    from pathlib import Path
    print(json.dumps(check(json.loads(Path(__file__).with_name('witness.json').read_text())),indent=2))
