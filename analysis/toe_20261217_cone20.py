import numpy as np
from scipy.linalg import null_space
from itertools import combinations
lines=[[0,12,22,29],[0,13,21,30],[0,15,25,32],[0,16,24,33],[1,12,20,27],[1,13,19,28],[1,17,25,38],[1,18,33,35],[2,10,22,28],[2,11,21,27],[2,16,26,38],[2,18,32,36],[3,10,20,30],[3,11,19,29],[3,15,26,35],[3,17,24,36],[4,15,23,27],[4,16,19,31],[4,17,22,34],[4,18,30,37],[5,10,25,31],[5,13,26,34],[5,14,24,27],[5,18,29,39],[6,10,23,33],[6,12,26,37],[6,14,19,32],[6,17,21,39],[7,11,25,37],[7,13,23,36],[7,14,22,35],[7,16,20,39],[8,11,33,34],[8,12,31,36],[8,14,30,38],[8,15,28,39],[9,20,32,34],[9,21,31,35],[9,23,29,38],[9,24,28,37]]
B=np.array([[int(i in c) for i in range(40)] for c in lines])
def extend(o,R):
    if len(o)==10:yield o
    for i in R:
        yield from extend(o+[i],[j for j in R if j>i and not adj[i,j]])
adj=B.T@B
O=list(extend([],list(range(40))))
N=null_space(B)
def gram(o):
    v=N.T@np.array([-3 if i in o else 1 for i in range(40)])
    D=null_space(N[o])
    return (np.outer(v,v)+48*D@D.T)/24
X=np.array(list(map(gram,O)))
if __name__=="__main__":
    M=sum(np.kron(x,x) for x in X)/36
    print(np.unique(np.linalg.eigvalsh(M).round(5),return_counts=True))
def group():
    A=np.array([[len(set(a)&set(b))==4 for b in O] for a in O])
    refs=[]
    for i in range(36):
        v=A[:,A[i]]
        r=[]
        for j in range(36):
            same=np.where((v==v[j]).all(1))[0]
            r.append(same.sum()-j if len(same)==2 else j)
        refs.append(r)
    rows={bytes(range(36))}
    for r in refs:
        tab=bytes(r)+bytes(range(36,256))
        todo=list(rows)
        while todo:
            h=todo.pop()
            for b in refs[:refs.index(r)+1]:
                q=h.translate(bytes(b)+bytes(range(36,256)))
                if q not in rows:rows.add(q);todo.append(q)
        if len(rows)==51840:break
    return np.frombuffer(b"".join(sorted(rows)),dtype=np.uint8).reshape(-1,36)
def molien(g):
    c=np.ones((len(g),7),dtype=np.int64)
    t=[]
    Y=np.rint((X-np.eye(15)).reshape(36,-1)@(X-np.eye(15)).reshape(36,-1).T).astype(int)
    h=g
    for j in range(1,7):
        t.append(Y[h,np.arange(36)].sum(1)//54)
        c[:,j]=sum(t[i-1]*c[:,j-i] for i in range(1,j+1))//j
        h=g[np.arange(len(g))[:,None],h]
    return c.sum(0)//len(g)
if __name__=='__main__':
    g=group()
    print(g.shape,molien(g))
