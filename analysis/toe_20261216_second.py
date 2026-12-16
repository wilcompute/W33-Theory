"""All harmonics for all 409 native distance-two entries, rational enclosures."""
from pathlib import Path
from toe_20261216_far import *
import math
def two(i,j,fn):
    X,Y=arms[i],arms[j];a=(X*X).sum(1);b=(Y*Y).sum(1);c=X@Y.T
    g=int(min((a[:,None]-abs(c))[1:15].min(),(b[None,:]-abs(c))[:,1:15].min()))
    assert g>=23
    t=np.ascontiguousarray([np.repeat(a,16),np.tile(b,16),2*c.ravel()],np.int64)
    K=10;z=np.empty((K*K,4),np.int64)
    fn(t,K,z)
    D=math.lcm(*range(1,K+1))**14
    weights=[D//(h*k)**7 for h in range(1,K+1) for k in range(1,K+1)]
    tail=F(8*40320*13,12*12*K**12*g**7)
    return [F(2*sum(w*(p[a]-p[b]) for w,p in zip(weights,z.tolist())),D*4**7*10**17)+s*tail for a,b,s in [(0,3,-1),(1,2,1)]]
def low(i,c,j,fn):
    def outward(v,T):return [L[:,e]*(1 if v<40 else -1) for w,e in A[v] if w not in T]
    T={i,c,j};U=outward(i,T)+outward(j,T)+outward(c,T)
    Z=np.array(U+[L[:,e] for w,e in A[c] if w in T])
    g=(((np.arange(1,512)[:,None]>>np.arange(9)&1)@Z)%2).sum(1)
    assert sum(g==0)==7 and min(g[g>0])>=46
    def paths(B,H,weights):
        B=np.array(B);X=np.array(H,dtype=np.int64);Y=np.empty((len(X),2),np.int64)
        fn(len(X),B@B.T,X,Y)
        lo=hi=0
        for (a,b),w in zip(Y.tolist(),weights):
            lo+=min(a*w,b*w);hi+=max(a*w,b*w)
        return lo/(4**7*10**17),hi/(4**7*10**17)
    H=6;K=96
    lo=hi=0
    vals=[(h,a) for h in range(1,H+1) for a in range(-K,K+1) if a and a!=h]
    weights=[F((-1)**h,h**10*a*a*(h-a)**2) for h,a in vals]
    for t in range(7):
        a,b=paths(U+[U[t]],[[h]*t+[s]+[h]*(6-t)+[h-s] for h,s in vals],weights)
        lo+=a;hi+=b
    tail=7*(F(10,27*H**9)+F(10,9)*F(2,3*K**3)*F(K,K-H)**2)
    R=24
    vals=[(h,k) for h in range(1,R+1) for k in range(-R,R+1) if k and k!=h]
    for v,w in [(i,j),(j,i)]:
        B=outward(v,T)+outward(c,T)+outward(w,T)+[next(L[:,e]*(1 if c<40 else -1) for u,e in A[c] if u==w)]
        a,b=paths(B,[[h]*4+[k]*3+[h-k] for h,k in vals],[F(2*(-1)**h,h**7*k**5*(h-k)**2) for h,k in vals])
        lo+=a;hi+=b
    tail+=2*(F(2,6*R**6)*F(5,2)+F(2,4*R**4)*F(7,3))
    tail*=F(40320,46**7)
    return lo-tail,hi+tail
def main(f,b):
    exact={tuple(r['vertices']):F(r['coefficient_times_zeta28']) for r in json.loads((P/'toe_20261216_eighth_exact_results.json').read_text())['rows']}
    z=sum(F(1,k**28) for k in range(1,10));D=10**35
    rows=[]
    for i,j in combinations(V,2):
        if not N[i]&N[j]:continue
        c,=N[i]&N[j]
        l,h=two(i,j,f)
        if c in V:
            r=exact[tuple(sorted([i,c,j]))];a,bound=r*z,r*(z+F(1,27*9**27))
        else:
            a,bound=low(i,c,j,b)
            # A second low leaf may attach to either regular endpoint.
            for leaf in (N[i]|N[j])-set(V)-{c}:
                T={i,j,c,leaf}
                U=np.array([L[:,e]*(1 if v<40 else -1) for v in T for w,e in A[v] if w not in T])
                assert len(U)==8
                G=U@U.T;dp=[F(1)]
                for s in range(1,256):
                    R=[k for k in range(8) if s>>k&1]
                    gap=int(G[np.ix_(R,R)].sum())
                    assert (gap==0)==(s==255)
                    dp.append(sum(dp[s^(1<<k)] for k in R)/(gap or 1))
                a+=2*dp[-1]*z;bound+=2*dp[-1]*(z+F(1,27*9**27))
        rows.append([i,j,c,math.floor(D*(l+a)),math.ceil(D*(h+bound))])
    print(Counter((c in V,'+' if l>0 else '-' if h<0 else '?') for i,j,c,l,h in rows))
    assert len(rows)==409
    X=np.load(P/'toe_20261216_multi_59_93_139.npz')['A'][-1,4]
    diff=max(abs(X[V.index(i),V.index(j)]-(l+h)/(2*D)) for i,j,c,l,h in rows)
    print('K4 midpoint discrepancy',diff)
    assert diff<2e-12
    return dict(denominator=D,intervals=rows)
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as d:
        # For g>=23 the same state bound follows from r! (4/23)^r < 1 at depths 1..7.
        src=Path(d)/'far.cpp'
        src.write_text((P/'toe_20261216_far.cpp').read_text().replace('d>=38','d>=23'))
        subprocess.run(['g++','-O3','-shared','-fPIC',str(src),str(P/'toe_20261216_second.cpp'),'-o',d+'/s.so'],check=True)
        lib=ctypes.CDLL(d+'/s.so')
        p=np.ctypeslib.ndpointer(dtype=np.int64,flags='C_CONTIGUOUS')
        lib.far_sum.argtypes=[p,ctypes.c_int,p];lib.calc.argtypes=[ctypes.c_int,p,p,p]
        lib.far_sum.restype=lib.calc.restype=None
        (P/'toe_20261216_second_results.json').write_text(json.dumps(main(lib.far_sum,lib.calc),separators=(',',':'))+'\n')
