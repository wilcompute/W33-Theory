"""Two conjugate colour records evade single-layer vacuum symmetry obstruction."""
import numpy as np,itertools,math,json
from pathlib import Path
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import cg
def proof(n):
    # two layers on chosen n sites. Each occupied site has a colour pair.
    # H0 = J(sum all A and B swaps)+(n−1)m, mu per layer=−(n−1)/2, J=1.
    # intermediate sign⊗sign energy n m−m².
    def h(m):
        size=n**(2*m);ix=np.arange(size)
        # tuple digits a0,b0,a1,b1,...; use little-endian digits
        powr=n**np.arange(2*m)
        digits=(ix[:,None]//powr)%n
        rows=[ix];cols=[ix];values=[np.full(size,(n-1)*m,dtype=float)]
        for i,j in itertools.combinations(range(m),2):
            for layer in [0,1]:
                a=2*i+layer;b=2*j+layer
                y=ix+(digits[:,a]-digits[:,b])*(powr[b]-powr[a])
                rows.append(y);cols.append(ix);values.append(np.ones(size))
        return coo_matrix((np.concatenate(values),(np.concatenate(rows),np.concatenate(cols))),shape=(size,size)).tocsr()
    phi=np.zeros(n*n);phi[np.arange(n)*(n+1)]=1/np.sqrt(n)
    vec=np.ones(1);res=[]
    for m in range(1,n):
        vec=np.kron(phi,vec)
        H=h(m)
        v,info=cg(H,vec,rtol=1e-12,atol=1e-14,maxiter=3000)
        assert info==0
        res.append(float(np.linalg.norm(H@v-vec)));vec=v
    vec=np.kron(phi,vec)
    sing=np.zeros(n**(2*n));perms=list(itertools.permutations(range(n)))
    def sgn(p):return (-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
    for p in perms:
        for q in perms:
            idx=sum((p[i]+n*q[i])*n**(2*i) for i in range(n))
            sing[idx]=sgn(p)*sgn(q)/math.factorial(n)
    amp=float(abs(np.vdot(sing,vec))*math.factorial(n))
    exact=math.factorial(n)*n**(-n/2)/(math.factorial(n-1)**2)
    assert abs(amp-exact)<1e-11
    return dict(N=n,paths=math.factorial(n),exact=exact,computed=amp,residuals=res)
rows=[proof(n) for n in [2,3,4]]
# analytic N=6 coefficient, bright state with N+1 possible vacancy positions
for n in [6,28,276]:
    log_a=math.lgamma(n+1)-n/2*math.log(n)-2*math.lgamma(n)
    rows.append(dict(N=n,paths_digits=int(math.lgamma(n+1)/math.log(10))+1,single_hole_log10=log_a/math.log(10),bright_log10=(log_a+.5*math.log(n+1))/math.log(10)))
assert abs(10**rows[3]['single_hole_log10']-1/4320)<1e-15
Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps(rows,indent=2))
