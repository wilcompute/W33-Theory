"""Diagonal row-clock obstruction under exact elementary incidence-changing canonical transports."""
from subdivision import mesh,split,eq
import numpy as np
from scipy.sparse import diags
from pathlib import Path
import json
class DSU:
    def __init__(self,n):self.p=list(range(n))
    def find(self,a):
        while a!=self.p[a]:
            self.p[a]=self.p[self.p[a]];a=self.p[a]
        return a
    def join(self,a,b):self.p[self.find(a)]=self.find(b)
def check(L):
    _,_,_,_,D,_=mesh(L);F,E=D.shape
    dsu=DSU(E+F);limited=DSU(E+F);rng=np.random.default_rng(315)
    maxoff=0;identities=0;maxoffnorm=0
    # For each local geometry flip, both auxiliary halves share one clock.
    for f in range(F):
        for j in [0,1,2,3]:
            T,Ti,Jp,Wp,Dp,d0p,d2p,c=split(L,f,j)
            # T acts E'=E+c*a, B'_f=B_f-b, with same auxiliary rate
            # for a,b. Equality N' T=T N for diagonal N,N' requires
            # all input rates feeding one output coordinate equal.
            # Thus f and both old edges supported by c have one rate.
            for e in c.indices:
                dsu.join(int(e),E+f)
                if j<2:limited.join(int(e),E+f)
            oldE=rng.integers(1,10,E);oldB=rng.integers(1,10,F);aux=int(rng.integers(1,10))
            clock=diags(np.concatenate((oldE,[aux],oldB,[aux])),dtype=np.int64)
            new=T@clock@Ti
            assert eq(new@T,T@clock) and eq(Wp@new,new.T@Wp)
            off=new-diags(new.diagonal(),dtype=np.int64)
            maxoff=max(maxoff,off.nnz);maxoffnorm=max(maxoffnorm,int(max(abs(off.data),default=0)))
            identities+=1
    comps={}
    for i in range(E+F):comps[dsu.find(i)]=comps.get(dsu.find(i),0)+1
    assert len(comps)==1
    return {'L':L,'old_diagonal_clock_coordinates':E+F,'local_move_clock_compatibility_components':sorted(comps.values()),
            'remaining_independent_diagonal_rate_count':len(comps),'restricted_triangle_choice_rate_count':len({limited.find(i) for i in range(E+F)}),'exact_corported_clock_intertwining_and_Hodge_adjoint_checks':identities,
            'max_transported_clock_offdiagonal_entries':maxoff,'max_offdiagonal_element':maxoffnorm}
def main():
    out={'cases':[check(3),check(4)]}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out)
if __name__=='__main__':main()
