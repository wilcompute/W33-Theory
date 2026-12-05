"""Numerical audit of the exact phase identity and full-regulator upper bound."""
import json,itertools,math
import numpy as np

def run(L,K):
    coords=list(itertools.product(range(L),repeat=3))
    index={x:j for j,x in enumerate(coords)}
    V=len(coords); W=3*V
    def inc(x,j):
        y=list(x); y[j]=(y[j]+1)%L
        return tuple(y)
    def link(x,j):return 3*index[x]+j
    d=np.zeros((W,W),int)
    for x in coords:
        for a in range(3):
            i=(a+1)%3; j=(a+2)%3
            for y,k,s in [(x,i,1),(inc(x,i),j,1),(inc(x,j),i,-1),(x,j,-1)]:
                d[link(x,a),link(y,k)]+=s
    dplus=np.linalg.pinv(d.astype(float),rcond=1e-11)
    delta=2*math.pi/K
    def cut(i):
        return np.array([int(x[i]==0 and j==i) for x in coords for j in range(3)])
    def wil(i):
        return np.array([int(all(x[k]==0 for k in range(3) if k!=i) and j==i)
                         for x in coords for j in range(3)])
    def f(A):return (d@A+K//2)%K-K//2
    def phase(A):return np.exp(1j*delta*np.array([wil(i)@(A-dplus@f(A)) for i in range(3)]))
    def gate(U):
        return np.exp(1j*delta*np.array([U[i::3].sum()/L**2 for i in range(3)]))
    def test(U,A):
        return np.max(abs(phase((A+U)%K)-gate(U)*phase(A)))
    rng=np.random.default_rng(871)
    A=np.zeros(W,int)
    largest=0.;count=0
    for _ in range(500):
        U=np.zeros(W,int);U[rng.integers(W)]=rng.choice((-1,1))
        B=(A+U)%K
        if np.any(abs(f(B))*6>=K):continue
        largest=max(largest,float(test(U,A)));count+=1
        A=B
    for i in range(3):largest=max(largest,float(test(cut(i),A)))
    for _ in range(20):
        u=rng.integers(K,size=V)
        gauge=np.array([u[index[inc(x,j)]]-u[index[x]] for x in coords for j in range(3)])
        largest=max(largest,float(test(gauge,A)),float(max(abs(gate(gauge)-1))))
    assert largest<1e-12 and count>0
    return dict(L=L,K=K,admitted_moves=count,max_phase_error=largest)

if __name__=='__main__':
    vals=[run(L,K) for L in (3,4) for K in (9,18,36)]
    ceiling=[dict(delta_over_g=r, stiffness_upper=math.sqrt(8/(8+r**4)))
             for r in (.5,1,1.09,1.5,2,4)]
    print(json.dumps(dict(phase_checks=vals,coarse_bound=ceiling),indent=2))
