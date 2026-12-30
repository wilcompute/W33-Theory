"""Certify the augmented map by integer inequalities. Run without -O."""
from lift import np,json,Path,setup
from itertools import product,permutations
from math import isqrt
def verify():
    if not __debug__:raise ValueError("assertions required")
    X,w,A,blocks=setup()
    i,j=w.E.T
    d=json.loads(Path(__file__).with_name('witness.json').read_text())
    y=d['Y'];u=np.array(d['u'],dtype=object).reshape(120,4).tolist()
    S=10**12; Q=10**6
    g=(S+isqrt(5*S*S))//4
    v=[[int(a==b)*s*S for a in range(4)] for b in range(4) for s in (1,-1)]
    v.extend([[s*(S//2) for s in p] for p in product((1,-1),repeat=4)])
    for p in permutations(range(4)):
        if sum(p[a]>p[b] for a in range(4) for b in range(a+1,4))%2:continue
        for a,b,c in product((1,-1),repeat=3):
            z=[a*g,b*(S//2),c*(g-S//2),0]
            v.append([z[t] for t in p])
    assert all(type(t)==int and abs(t)<S//5 for row in y+u for t in row)
    edges={(a,b) for a in range(120) for b in range(a+1,120)
           if sum(x*z for x,z in zip(v[a],v[b]))>8*S*S//10}
    assert len(edges)==720 and edges==set(zip(i,j))
    # Floating point proposes R. All tests of R use integer operations.
    J,_=blocks(np.array(y)/S)
    R=np.rint(Q*np.linalg.pinv(np.c_[A,J])).astype(np.int64)
    D=np.zeros((720,960),dtype=np.int64)
    ss=0
    for e,(a,b) in enumerate(zip(i.tolist(),j.tolist())):
        num=0
        for k,l in [(a,b),(b,a)]:
            for m in range(4):
                p=g*v[k][m]-S*v[l][m]
                r=g*y[k][m]-S*y[l][m]
                num+=2*p*u[k][m]+r*y[k][m]
                for offset,t in [(0,p),(480,r)]:
                    z=(Q*t+S*S//2)//(S*S)
                    assert abs(S*S*z-Q*t)*2<=S*S
                    D[e,offset+4*k+m]=z
        ss+=num**2
    assert ss*10**20 < (2*S**3)**2
    assert int(abs(R).max())*int(abs(D).max())*960+Q**2<2**63
    err=D@R-Q**2*np.eye(720,dtype=np.int64)
    rr=sum(int(x)**2 for x in R.flat)
    res=sum(int(x)**2 for x in err.flat)
    assert rr<(1000*Q)**2 and res*10**4<Q**4
    return dict(seed_sq=ss,seed_denominator=2*S**3,scale=Q,inverse_sq=rr,
                product_error_sq=res,inverse_bound=1250,radius=5e-6,target_radius=1e-9)
if __name__=='__main__':print(json.dumps(verify(),indent=2))
