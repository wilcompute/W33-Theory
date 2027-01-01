from pencil import *
from collections import Counter
def first(q):
    for N in range(1,19):
        rows=[]
        for v in it.product(range(q,N+1),repeat=3):
            if sum(v)!=N:continue
            w=tuple(2*N-3*x for x in v)
            if any(x%3 or x<3*q for x in w):continue
            w=tuple(x//3 for x in w)
            if w!=v:rows.append((v,w))
        if rows:return N,rows
I=np.eye(3,dtype=int)
L=sum((I-I[list(perm)] for perm in it.permutations(range(3)) if sum(i!=x for i,x in enumerate(perm))==2))
assert np.array_equal(L@L,3*L)
G=I-2*L/3
assert np.allclose(G@G,I)
# X is built from the partners of port zero, up to relabeling
Y=np.array([[1 if j==0 or j==i+1 else -1 for i in range(3)] for j in range(4)])
assert np.array_equal(X,Y) and np.array_equal(Y.T@Y,4*I)
out={}
for q in (0,1,2,3):
    N,rows=first(q)
    assert N==3*(q+1) and len(rows)==6
    for v,w in rows:
        assert sorted(v)==[q,q+1,q+2] and np.allclose(G@v,w)
    out[q]=dict(budget=N,states=rows)
# Exchange walk on all possible injection words, comparing amplitude and probability counts
out['word_histogram']={str(v):int(sum(tuple(u.count(j) for j in range(3))==v for u in it.product(range(3),repeat=6))) for v,w in first(1)[1]}
print(out[1])
(p/'law.json').write_text(json.dumps(out,indent=1)+'\n')
