"""Four-dimensional factorized determinant weight tests, equal group index per copy."""
import itertools,json
import numpy as np
def run():
    # counts real scalars, Dirac fermions, massless vectors with FP ghosts
    W=np.array([[1,8,-22],[1,2,-4],[1,-4,2]])
    pools={}
    for y in (1,-3,2):
        hits=[]
        for m in itertools.product(range(25),range(9),range(5)):
            beta,curv,vac=map(int,W@m)
            if beta==curv==y:hits.append(m)
        pools[y]=hits
    assert pools[-3]==[]
    # A conformal scalar has zero curvature coefficient.
    A=np.array([[1,1,8,-22],[1,0,2,-4],[1,1,-4,2]])
    families={}
    for y in (1,-3,2):
        ok=[]
        for m in itertools.product(range(26),range(32),range(10),range(6)):
            beta,curv,vac=map(int,A@m)
            if beta==curv==y:ok.append([sum(m),list(m),vac])
        families[y]=sorted(ok)[0]
    doubled=np.array([[0,0,3,1],[0,30,1,2],[0,0,6,2]])
    M=doubled@A.T
    assert np.array_equal(M,np.outer([2,-6,4],[1,1,-5]))
    return dict(doubled=doubled.tolist(),moments=M.tolist(),minimal=pools,formal_conformal=families)
if __name__=='__main__':print(json.dumps(run(),indent=2))