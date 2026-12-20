"""Construct and check a full multiplication isomorphism into the 24-coordinate action."""
from tomo_transport import mul,close,order
import itertools,json
from collections import Counter
def run():
    with open('octa_action.json') as f:data=json.load(f)
    with open('octa.json') as f:octa=next(x for x in json.load(f) if x['order']==192)
    W=close([tuple(i-1 for i in g) for g in data['generators']])
    G=close(list(map(tuple,octa['generators'])))
    assert len(G)==len(W)==192
    def signature(H):
        return {a:(order(a),sum(mul(a,b)==mul(b,a) for b in H)) for a in H}
    S,T=signature(W),signature(G)
    assert Counter(S.values())==Counter(T.values())
    def extend(A,B):
        e=tuple(range(12));D={e:tuple(range(24))}
        todo=[e]
        for x in todo:
            for a,b in zip(A,B):
                y=mul(a,x);z=mul(b,D[x])
                if y in D:
                    if D[y]!=z:return
                else:
                    if S[y]!=T[z]:return
                    D[y]=z;todo.append(y)
        return D
    def search(A,B,D):
        if len(D)==192:return A,B,D
        left=sorted(W-set(D))
        a=min(left,key=lambda x:sum(S[x]==T[t] for t in G))
        for b in sorted(G):
            if S[a]!=T[b] or any(S[mul(a,x)]!=T[mul(b,y)] for x,y in zip(A,B)):continue
            M=extend(A+[a],B+[b])
            if M:
                hit=search(A+[a],B+[b],M)
                if hit:return hit
    A,B,D=search([],[],extend([],[]))
    assert set(D)==W and set(D.values())==G
    assert all(D[mul(x,y)]==mul(D[x],D[y]) for x in W for y in W)
    # Pull back the action on the six support sets.
    masks=octa['supports']
    def image(g,m):return sum(1<<g[i] for i in range(24) if (m>>i)&1)
    action={w:tuple(masks.index(image(g,m)) for m in masks) for w,g in D.items()}
    assert len(set(action.values()))==48
    kernel=[w for w in W if action[w]==tuple(range(6))]
    return dict(products=len(W)**2,wall_generators=A,golay_generators=B,support_images=[action[a] for a in A],kernel=sorted(kernel))
if __name__=='__main__':print(json.dumps(run(),indent=2))