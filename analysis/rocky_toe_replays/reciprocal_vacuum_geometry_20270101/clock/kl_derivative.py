"""Exact first-order obstruction to uniform parity-field quantum correction."""
from symmetry_parent import *
from fractions import Fraction
if __name__=='__main__':
    C,signs,codes=construct()
    rows=json.loads(Path(__file__).with_name('symmetry_parent.json').read_text())['cases']
    out=[]
    for U,row in zip(codes,rows):
        R={c for c in C if all(q.dot(s,q.coeff_vector(c))==0 for s in U)}
        W={0,*U};N={x for x in range(65536)if q.synd(x)in W};LO=N-R
        Z=[(1<<i)|(1<<(8+i))for i in range(8)]
        B=[x for x in LO if q.effweight(x)==4 and q.cellweight(x)==3]
        assert B
        cert=[]
        for x in B:
            i=next(i for i,z in enumerate(Z)if x&z==z)
            E=x^Z[i];assert q.effweight(E)==2 and q.cellweight(E)==2 and not(E&Z[i])
            # Only one insertion can reach a normalizer, by absence of any
            # two-parity-product in physical normalizer outside stabilizers.
            assert [j for j,z in enumerate(Z)if E^z in N]==[i]
            n=sum(q.dot(Z[i],c)for c in row['check_masks']);assert n>0
            cert.append(dict(logical=x,error_product=E,site=i,syndrome_cost=n,
                        leading_KL_operator_norm_coefficient=str(Fraction(2,n))))
        coeff=max(Fraction(c['leading_KL_operator_norm_coefficient'])for c in cert)
        out.append(dict(omission=U,weight4_three_cell_logicals=len(B),certified_max_witness_coefficient=str(coeff),witness=next(c for c in cert if Fraction(c['leading_KL_operator_norm_coefficient'])==coeff)))
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(codes=len(out),cases=out),indent=2)+'\n')
