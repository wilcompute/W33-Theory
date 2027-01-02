"""Sharp finite-support frustration-free half-filling selector obstruction."""
import itertools,math,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np

def weight(n,k,m,j):
    if not(0<=j<=m and 0<=k-j<=n-m):return F(0)
    return F(math.comb(m,j)*math.comb(n-m,k-j),math.comb(n,k))

def select(n,k,m):
    return weight(n,k,m,0)+weight(n,k,m,m)

def hamiltonian(n):
    N=2**n;H=np.zeros((N,N));m=n//2+1;mask=(1<<m)-1
    for x in range(N):
        for i in range(n-1):
            j=i+1
            if ((x>>i)&1)!=((x>>j)&1):
                H[x,x]+=1;H[x^(1<<i)^(1<<j),x]-=1
        if (x&mask)==0 or (x&mask)==mask:H[x,x]+=1
    e=np.linalg.eigvalsh(H);assert np.sum(abs(e)<1e-9)==1
    k=n//2;inds=[x for x in range(N)if x.bit_count()==k];v=np.zeros(N);v[inds]=1/np.sqrt(len(inds))
    assert np.max(abs(H@v))<1e-10
    return dict(n=n,dimension=N,selector_support=m,ground_rank=1,finite_gap=float(e[1]),dicke_residual=float(np.max(abs(H@v))))
def main():
    cases=[];approx=[]
    for n in range(2,130,2):
        k=n//2
        for m in range(1,k+1):
            W=[weight(n,k,m,j)for j in range(m+1)];assert all(w>0 for w in W)and sum(W)==1
        m=k+1;vals=[select(n,k1,m)for k1 in range(n+1)];assert vals[k]==0 and all(v>0 for i,v in enumerate(vals)if i!=k)
        # previous support cannot distinguish half from all-polarized by any positive frustration-free projector.
        cases.append(dict(n=n,minimal_support=m,nearby_sector_selector_expectation=str(vals[k-1]),min_polarized_local_support_weight=str(weight(n,k,k,0))))
        for l in (1,2,4,8,16):
            if l<=k:
                q=weight(n,k,l,0);assert q==weight(n,k,l,l)and q>0
                approx.append(dict(n=n,support=l,polarized_energy_multiplier=str(1/q)))
    ed=[hamiltonian(n)for n in (2,4,6,8,10)]
    out=dict(exact_support_cases=cases,approximate_positive_energy_bounds=approx,full_parent_exact=ed,scope='Positive frustration-free local Hamiltonian, exact half-filled Dicke target; non-frustration-free or correlated targets not excluded.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS minimal half-filling selector support',len(cases),len(ed))
if __name__=='__main__':main()
