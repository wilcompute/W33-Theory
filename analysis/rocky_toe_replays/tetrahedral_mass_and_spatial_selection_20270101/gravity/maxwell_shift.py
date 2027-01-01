"""Gauss-preserving discrete lapse brackets, actual cubical incidence; fixed metric shear obstruction."""
import numpy as np
from pathlib import Path
import json
from closure import mesh
from itertools import product,combinations
from scipy.sparse import coo_matrix,diags,bmat

def incidence(L):
    sites,pairs,D=mesh(L);ind={x:i for i,x in enumerate(sites)};V=len(sites)
    def plus(x,i):return ind[tuple((z+(k==i))%L for k,z in enumerate(x))]
    a=[];b=[];v=[];a3=[];b3=[];v3=[]
    for x,n in ind.items():
        for i in range(3):
            a.extend([3*n+i]*2);b.extend([n,plus(x,i)]);v.extend([-1,1])
            j,k=sorted(set(range(3))-{i})
            a3.extend([n]*2);b3.extend([3*n+pairs.index((j,k)),3*plus(x,i)+pairs.index((j,k))]);v3.extend([(-1)**(i+1),(-1)**i])
    d0=coo_matrix((v,(a,b)),shape=(3*V,V),dtype=np.int64).tocsr()
    d2=coo_matrix((v3,(a3,b3)),shape=(V,3*V),dtype=np.int64).tocsr()
    assert (D@d0).nnz==0 and (d2@D).nnz==0
    return sites,pairs,d0,D,d2
def check(L):
    sites,pairs,d0,D,d2=incidence(L);V=len(sites);E=3*V
    J=bmat([[None,D.T],[-D,None]],format='csr')
    rng=np.random.default_rng(48+L)
    max_entries=0
    for _ in range(10):
        n=rng.integers(1,10,2*E);m=rng.integers(1,10,2*E)
        Hn=diags(n,dtype=np.int64);Hm=diags(m,dtype=np.int64)
        Xn=J@Hn;Xm=J@Hm
        # Signed order: canonical vector field commutator matrix Xn Xm-Xm Xn.
        W=Hn@J@Hm-Hm@J@Hn
        assert (Xn@Xm-Xm@Xn-J@W).nnz==0
        assert (d0.T@Xn[:E,:]).nnz==0 and (d2@Xn[E:,:]).nnz==0
        assert (d0.T@(J@W)[:E,:]).nnz==0 and (d2@(J@W)[E:,:]).nnz==0
        P=diags(n[:E],dtype=np.int64)@D.T@diags(m[E:],dtype=np.int64)-diags(m[:E],dtype=np.int64)@D.T@diags(n[E:],dtype=np.int64)
        assert (W[:E,E:]-P).nnz==0
        assert P.nnz<=D.nnz
        max_entries=max(max_entries,P.nnz)
    return {'L':L,'cells':V,'constraints':2*V,'incidence_entries':D.nnz,'max_normal_bracket_poynting_entries':max_entries,'integer_bracket_and_constraint_checks':10}

# At fixed metric even continuum matter normal/tangent closure fails by stress.
# For b=Bx traceless symmetric shear, E,B transported as vector densities,
# variation of E^2/2 at fixed metric has local E^T B E.
def main():
    rows=[check(L) for L in [3,4,6,8]]
    B=np.diag([1,-1,0]);x=np.array([1,0,0]);assert x@B@x==1
    out={'meshes':rows,'fixed_metric_shear_stress_witness':int(x@B@x)}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',out)
if __name__=='__main__':main()
