"""Nearest shift Lie envelope and a separate gauge-coordinate realization."""
import numpy as np,json
def closure(n):
    I=np.eye(n,dtype=int);D=np.roll(I,1,1)-np.roll(I,-1,1)
    # BFS in the bracket with one original generator. Modular rank is a lower bound.
    q=[np.outer(v,v)@D for v in I];basis={};depth=[0]*n;counts={}
    for i,M in enumerate(q):
        x=M.ravel()%1009
        for k,v in sorted(basis.items()):x=(x-x[k]*v)%1009
        if not x.any():continue
        k=int(x.nonzero()[0][0]);basis[k]=x*pow(int(x[k]),-1,1009)%1009
        counts[depth[i]]=counts.get(depth[i],0)+1
        for A in q[:n]:
            q.append((M@A-A@M)%1009);depth.append(depth[i]+1)
    k=1 if n%2 else 2
    assert len(basis)==n*(n+1)//2-k*(k+1)//2
    return dict(n=n,dimension=len(basis),new_by_depth=counts)
def cayley():
    # constraints p.E_i(q) with E_i=e_i+q cross e_i+q_i q
    I=np.eye(3,dtype=int)
    def E(q,i):return i+np.cross(q,i)+(q@i)*q
    def d(q,i,h):return np.cross(h,i)+(h@i)*q+(q@i)*h
    for q in np.ndindex(5,5,5):
        q=np.array(q)-2
        assert round(np.linalg.det([E(q,i) for i in I]))==(1+q@q)**2
        for i in I:
            for j in I:assert np.array_equal(d(q,j,E(q,i))-d(q,i,E(q,j)),2*E(q,np.cross(i,j)))
    return 125*9
if __name__=='__main__':print(json.dumps(dict(shift=[closure(n) for n in range(3,16)],frame_checks=cayley()),indent=2))
