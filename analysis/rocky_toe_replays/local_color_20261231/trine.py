"""Private routing and optimal recovery after erasing the central link."""
from bridge import *

def test():
    I=s.eye(2)
    traceless=lambda M:M-I*M.trace()/2
    rows=[];triads={}; allm=[]
    for a,b in combinations(range(1,6),2):
        t=(0,a,b)
        E=sectors(t)
        H=18*traceless(E[3])
        if not H.norm():continue
        assert H**2==I and all(18*traceless(M)==k*H for M,k in zip(E,[1,-1,-1,1]))
        n=(H[0,0],H[0,1])
        triads.setdefault(n,[]).append(t)
        F=(1+sum(s.sqrt(M.det()) for M in E))/2
        rows.append(dict(cut=t,z=str(n[0]),x=str(n[1]),opt=str(F),value=float(F)))
        allm.append(E)
    assert len(triads)==3 and all(len(v)==3 for v in triads.values())
    for x,y in combinations(triads,2):assert s.Matrix(x).dot(s.Matrix(y))==-s.Rational(1,2)
    for k in range(4):assert traceless(sum((e[k] for e in allm),s.zeros(2)))==s.zeros(2)
    H=[18*traceless(e[3]) for e in allm[:3]]
    assert sum(H,s.zeros(2))==s.zeros(2)
    comm=H[0]*H[1]-H[1]*H[0]
    assert comm**2==-3*I
    return dict(rows=rows,private_triples=list(product(*triads.values())),
                largest_commutator_squared_norm=3)
if __name__=='__main__':print(json.dumps(test(),indent=2))
