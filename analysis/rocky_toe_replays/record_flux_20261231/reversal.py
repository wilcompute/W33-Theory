"""Unknown orientation, with no flag: D and D inverse on a single spoke."""
from itertools import product

def test():
    rows = []
    for l in (4,5,6,7):
        n = l-1
        r_bound = 1+2*n
        def ratio(v):
            p = 1
            for j in v:
                p *= 1+j
            return p/(1+sum(v))
        assert max(map(ratio,product(range(3),repeat=n)))==3**n/r_bound
        b = 2 if n<=4 else 3
        reps = [v for v in product(range(3),repeat=b) if any(v) and next(x for x in v if x)==1]
        axes = [tuple(int(i==j) for i in range(b)) for j in range(b)]
        labels = (axes+[v for v in reps if v not in axes])[:n]
        syndromes = {tuple(k*x%3 for x in v) for v in labels for k in (0,1,2)}
        assert len(syndromes)==r_bound and 3**(b-1)<r_bound<=3**b
        rows.append([l,r_bound,n-2,n-b])
    return rows
if __name__=='__main__':
    print(test())
