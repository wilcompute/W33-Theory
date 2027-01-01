"""Quantum clock-mediated energy-density interaction for MOVING fermionic carriers."""
import numpy as np
from pathlib import Path
from itertools import combinations
from scipy.linalg import eigh
import json
from clockforce import sector,graph,ccoef

def matter(n,k,m,t):
    S=[sum(1<<i for i in s) for s in combinations(range(n),k)]
    ix={s:i for i,s in enumerate(S)};d=len(S);hs=np.zeros((n,d,d))
    for ii,s in enumerate(S):
        for x in range(n):
            if (s>>x)&1:hs[x,ii,ii]+=m
            y=(x+1)%n
            if ((s>>x)^(s>>y))&1:
                j=ix[s^(1<<x)^(1<<y)]
                lo,hi=sorted((x,y))
                sign=(-1)**((s&(((1<<hi)-1)^((1<<(lo+1))-1))).bit_count())
                hs[x,j,ii]-=t*sign/2;hs[y,j,ii]-=t*sign/2
    assert np.max(abs(hs-hs.transpose(0,2,1)))==0
    return hs

def run(n,kclock,km,m,t):
    edges=[(x,(x+1)%n,1.)for x in range(n)]
    Hc,Z=sector(n,kclock,edges);Hc=Hc.toarray();nc=len(Z)
    hs=matter(n,km,m,t);d=hs.shape[-1];p=kclock/n;c=ccoef(n,kclock)
    G=np.linalg.pinv(graph(n,edges),hermitian=True)
    K=np.zeros((d,d))
    for x in range(n):
      for y in range(n):K-=c*G[x,y]*(hs[x]@hs[y])
    assert np.max(abs(K-K.T))<1e-13
    full=np.kron(Hc,np.eye(d));V=np.zeros_like(full)
    for x in range(n):V+=np.kron(np.diag(Z[:,x]),hs[x])
    # Independent dense resolution of the full Feshbach term at zero.
    P=np.kron(np.ones((nc,1))/np.sqrt(nc),np.eye(d))
    R=np.kron(np.linalg.pinv(Hc,hermitian=True),np.eye(d))
    derived=-P.T@V@R@V@P
    residual=float(np.max(abs(K-derived)));assert residual<1e-12
    assert np.max(abs(P.T@V@P-p*hs.sum(0)))<1e-12
    com=max(np.max(abs(a@b-b@a))for a in hs for b in hs);assert com>1e-4
    rows=[]
    for e in (.04,.02,.01,.005):
        actual=eigh(full+e*V,eigvals_only=True,subset_by_index=[0,d-1])
        H1=e*p*hs.sum(0);H2=H1+e*e*K
        a=np.linalg.eigvalsh(H1);b=np.linalg.eigvalsh(H2)
        r1=float(np.max(abs(actual-a)));r2=float(np.max(abs(actual-b)))
        rows.append(dict(epsilon=e,first_error=r1,second_error=r2,improvement=r1/r2,scaled_second_error=r2/e**3))
        assert r2<r1
    for a,b in zip(rows,rows[1:]):assert (a['second_error']/b['second_error'])>6
    # Static energy-density ambiguity: shifting a local operator across a neighboring boundary leaves H_m but changes induced finite-scale force.
    shift=hs.copy();delta=.3*hs[0]
    shift[0]+=delta;shift[1]-=delta
    assert np.max(abs(shift.sum(0)-hs.sum(0)))<1e-14
    K2=np.zeros_like(K)
    for x in range(n):
        for y in range(n):K2-=c*G[x,y]*(shift[x]@shift[y])
    ambiguity=float(np.linalg.norm(K2-K));assert ambiguity>1e-5
    return dict(n=n,clock_budget=kclock,matter_particles=km,full_dimension=nc*d,noncommuting_density=com,exact_effective_operator_residual=residual,finite_density_ambiguity=ambiguity,controls=rows)
def main():
    # Same primitive hopping for one- and two-fermion sectors.
    ans=[run(n,kc,km,m=.2,t=.7) for n,kc,km in ((4,2,1),(4,2,2),(6,3,1),(6,3,2))]
    Path(__file__).with_suffix('.json').write_text(json.dumps(ans,indent=2)+'\n')
    print('PASS clock-mediated operator, moving CAR, energy-density divergence counterexample')
if __name__=='__main__':main()
