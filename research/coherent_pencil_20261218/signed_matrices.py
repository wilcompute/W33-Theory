"""Induce signed permutation representations from the 64-element central extension."""
import json,numpy as np,itertools
from pathlib import Path
T=np.array(json.load(open(Path(__file__).with_name('cover_table.json'))))
def generate(H,g):
    h=set(H);q=list(H)
    for x in q:
        for k in (*H,g):
            y=int(T[x,k])
            if y==32:return
            if y not in h:q.append(y);h.add(y)
    return tuple(sorted(h))
def induced(K):
    reps=[];loc={}
    for x in range(64):
        if x in loc:continue
        for y in T[x,list(K)]:
            loc[y]=(len(reps),1)
            loc[y^32]=(len(reps),-1)
        reps.append(x)
    M=np.zeros((64,len(reps),len(reps)),int)
    for a in range(64):
        for j,x in enumerate(reps):
            i,b=loc[T[a,x]]
            M[a,i,j]=b
    assert np.array_equal(M[:,None]@M[None,:],M[T])
    return M
def pauli_test(M):
    d=len(M[0])
    J=np.array([[0,-1],[1,0]])
    P=[np.eye(2,dtype=int),np.diag([1,-1]),J,J@np.diag([1,-1])]
    if d==4:P=[np.kron(x,y) for x in P for y in P]
    def key(A):return tuple((A*A.flat[np.flatnonzero(A)[0]]).ravel())
    keys=set(map(key,P))
    return [len(set(map(key,M))),sum(key(a) in keys for a in M[:32]),sum(all(key(a@p@a.T) in keys for p in P) for a in M[:32])]
def run():
    q=[(0,)];seen=set(q);out={}
    for H in q:
        if len(H)>=8:
            M=induced(H);tr=np.trace(M,axis1=1,axis2=2)
            if tr@tr==64 and tuple(tr) not in out:
                out[tuple(tr)]=dict(K=H,dim=len(M[0]),checks=pauli_test(M),matrices=M[:32].tolist())
        if len(H)<16:
            for x in range(1,64):
                if x in H or x^32 in H:continue
                B=generate(H,x)
                if B and B not in seen:seen.add(B);q.append(B)
    return list(out.values())
if __name__=='__main__':print(json.dumps(run()))
