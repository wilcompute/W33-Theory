"""Collective finite qutrit gauge links: exact sparse plaquette matching."""
import itertools, json, math
import numpy as np
from scipy.sparse import csr_matrix, eye, kron
from scipy.sparse.linalg import eigsh

def dicke(n,m):
    """Max spin n, magnetic m; each qutrit is symmetrized two spin halves."""
    out={}
    for x in itertools.product(range(-1,2),repeat=n):
        if sum(x)==m:
            out[x]=math.sqrt(2**x.count(0)/math.comb(2*n,n+m))
    assert abs(sum(a*a for a in out.values())-1)<1e-12
    return out
def apply_match(n,m):
    p=dicke(n,m)
    out={}
    # Orient the four cycle consistently, so all physical e=m.
    for r in itertools.product(p,repeat=4):
        v=math.prod(p[x] for x in r)/n
        for a in range(n):
            if all(x[a]<1 for x in r):
                y=tuple(x[:a]+(x[a]+1,)+x[a+1:] for x in r)
                assert all(sum(z)==m+1 for z in y)
                out[y]=out.get(y,0)+v
    pp=dicke(n,m+1)
    amp=sum(v*math.prod(pp[x] for x in y) for y,v in out.items())
    return amp,sum(v*v for v in out.values()),len(out)
def coeff(n,m):
    # A=S^+/sqrt(2); B=<bar(A)^dagger bar(A)>; R=<D^dagger D>.
    B=(n-m)*(n+m+1)/(2*n*n)
    A=1-(n+m)*(n+m-1)/(2*n*(2*n-1))
    R=A-B
    if n==1:return B*B,0.
    leak=sum(math.comb(4,k)*B**(4-k)*R**k*(1+(-1)**k/(n-1)**(k-1))/n for k in range(2,5))
    return B*B,leak

def parent_gap(n):
    # physical spin-1 path, H=sum(1-S_i.S_j).
    z=csr_matrix(np.diag([-1.,0,1]))
    up=csr_matrix((np.sqrt(2)*np.ones(2),([1,2],[0,1])),shape=(3,3))
    local=eye(9)-kron(z,z)-(kron(up,up.T)+kron(up.T,up))/2
    H=csr_matrix((3**n,3**n))
    for j in range(n-1): H+=kron(kron(eye(3**j),local),eye(3**(n-j-2)))
    vals=np.linalg.eigvalsh(H.toarray())
    zeros=np.count_nonzero(abs(vals)<1e-9); assert zeros==2*n+1
    gap=float(vals[zeros]); bound=min(1.,2*(1-math.cos(math.pi/n)))
    assert gap>=bound-1e-9
    return dict(n=n,dimension=3**n,zero_count=int(zeros),gap=gap,aldous_lower=bound)
def main():
    brute=[]
    for n in [1,2,3,4]:
        for m in range(-n,n):
            amp,norm,count=apply_match(n,m)
            a,leak=coeff(n,m)
            assert abs(a-amp)<1e-11 and abs(norm-amp*amp-leak)<1e-10
            scale=4*n*n/(n+1)**2
            target=(1-m*(m+1)/(n*(n+1)))**2
            assert abs(scale*amp-target)<1e-11
            brute.append(dict(n=n,m=m,amplitude=amp,leak_sq=leak,output_count=count))
    scaling=[]
    for n in [2,3,4,8,16,32,64,128,256,512,1024]:
        scale=4*n*n/(n+1)**2
        worst=max(coeff(n,m)[1] for m in range(-n,n+1))
        bound=(11+6/(n-1)-4/(n-1)**2+1/(n-1)**3)/n
        assert worst<=bound+1e-12
        scaling.append(dict(n=n,matching_terms=n,dense_terms=n**4,worst_scaled_leak=scale*math.sqrt(worst),universal_bound=scale*math.sqrt(bound),cost_ratio=n**3))
    gaps=[parent_gap(n) for n in range(2,7)]
    print(json.dumps(dict(brute_count=len(brute),brute=brute,scaling=scaling,parent_gaps=gaps),indent=2))
if __name__=="__main__":main()
