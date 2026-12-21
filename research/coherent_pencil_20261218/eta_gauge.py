"""Z3 quantum double, magnetic holes at primitive order-four plaquette centers."""
import numpy as np
import json
from eta_flags import D
from marked_peres import reduce_rows
from logical_lift import kernel,data

rank=lambda a:len(reduce_rows(a))

def lattice(n):
    cells=[(i,j) for i in range(n) for j in range(n)]
    holes=[(x*n//4,y*n//4) for x,y in D]
    def e(x,y,k):
        return 2*((x%n)*n+y%n)+k
    star=np.zeros((n*n,2*n*n),int)
    face=star.copy()
    for i,(x,y) in enumerate(cells):
        star[i,[e(x,y,0),e(x,y,1),e(x-1,y,0),e(x,y-1,1)]]=[1,1,-1,-1]
        face[i,[e(x,y,0),e(x+1,y,1),e(x,y+1,0),e(x,y,1)]]=[1,1,-1,-1]
    assert not (star@face.T%3).any()
    H=np.zeros((2,2*n*n),int)
    for j in range(n):
        H[0,e(j,0,0)]=H[1,e(0,j,1)]=1
    assert not (star@H.T%3).any()
    defects=face[[cells.index(v) for v in holes]]
    bulk=face[[i for i,c in enumerate(cells) if c not in holes]]
    k=[2*n*n-rank(star)-rank(np.vstack([bulk,H[:i]])) for i in range(3)]
    assert k==[13,12,11]
    # Dual strings solve all commutators, including a unit closing charge at site 11.
    z=np.vstack([bulk,H,defects[:11]])
    assert rank(z)==len(z)
    aug=reduce_rows(np.column_stack([z,np.eye(len(z),dtype=int)]))
    piv=(aug[:,:2*n*n]!=0).argmax(1)
    dual=np.zeros((2*n*n,13),int)
    dual[piv]=aug[:,2*n*n:][:,-13:]
    assert np.array_equal(z@dual%3,np.eye(len(z),dtype=int)[:,-13:])
    assert (defects[-1]@dual%3==[0,0]+[2]*11).all()
    # With one period fixed take output coordinates (q_0,...,q_10,h).
    encode=np.eye(12,dtype=int)
    encode[-1]=1
    assert rank(encode)==12
    target=np.eye(12,dtype=int)
    target[-1,:11]=2
    target[-1,-1]=0
    assert np.array_equal((defects@dual[:,[*range(2,13),1]]@encode)%3,target)
    assert np.array_equal(H[1]@dual[:,[*range(2,13),1]]@encode%3,np.ones(12,int))
    S,B,Q=data()
    assert not (S.sum(1)%3).any() and not (B.sum(1)%3).any()
    assert rank(np.vstack([S,np.ones(12,dtype=int)]))==3
    # Linear combinations representing the six logical coordinates.
    L=np.vstack([S,B])
    assert rank(L[:,:11])==9 and rank(L)==9
    return dict(n=n,links=2*n*n,star=rank(star),bulk=rank(bulk),logical=k,
                weights_of_dual_strings=(dual!=0).sum(0).tolist(),holes=holes)

if __name__=="__main__":
    print(json.dumps([lattice(n) for n in (8,12)]))

