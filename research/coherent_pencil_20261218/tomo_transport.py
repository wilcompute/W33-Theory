"""Test the printed generators in analysis/toe_20261218_tomo.py against wall color actions."""
import json,itertools
from collections import Counter
def mul(a,b):return tuple(a[i] for i in b)
def close(gs):
    Q=[tuple(range(len(gs[0])))];S=set(Q)
    for x in Q:
        for g in gs:
            y=mul(x,g)
            if y not in S:Q.append(y);S.add(y)
    return S
def swap(s):
    x=list(range(12))
    for i,j in s:x[i-1],x[j-1]=j-1,i-1
    return tuple(x)
R=list(map(swap,[[(5,10),(6,9),(7,12),(8,11)],[(1,6),(2,5),(3,8),(4,7)],[(5,9),(6,10),(7,11),(8,12)],[(5,8),(6,7),(9,12),(10,11)]]))
T=close(R)
def order(x):
    a=x;k=1
    while a!=tuple(range(len(x))):a=mul(a,x);k+=1
    return k
def center(G):return [x for x in G if all(mul(x,y)==mul(y,x) for y in G)]
def profile(G):return [len(G),len(center(G)),dict(sorted(Counter(map(order,G)).items()))]

def identify(H,action=False):
    ident=tuple(range(12))
    def fixed(a):return sum(i==v for i,v in enumerate(a))
    def extend(images):
        seen={ident:ident}
        queue=[ident]
        for x in queue:
            for r,h in zip(R,images):
                y,z=mul(r,x),mul(h,seen[x])
                if y in seen:
                    if seen[y]!=z:return None
                else:
                    if order(y)!=order(z) or (action and fixed(y)!=fixed(z)):return None
                    seen[y]=z;queue.append(y)
        return seen
    def search(images):
        if len(images)==4:
            M=extend(images)
            assert set(M)==T and set(M.values())==H
            if action:
                for i in range(12):
                    p={a[0]:b[i] for a,b in M.items()}
                    if len(p)==len(set(p.values()))==12:
                        t=tuple(p[j] for j in range(12))
                        if all(mul(t,a)==mul(b,t) for a,b in M.items()):
                            return dict(images=images,conjugator=t)
                return None
            return dict(images=images)
        r=R[len(images)]
        for h in sorted(H):
            if order(h)!=2 or (action and fixed(r)!=fixed(h)):continue
            if any(order(mul(r,s))!=order(mul(h,z)) for s,z in zip(R,images)):continue
            if extend(images+[h]) is not None:
                result=search(images+[h])
                if result:return result
    return search([])

def run():
    with open('octa_action.json') as stream:data=json.load(stream)
    G=close([tuple(i-1 for i in g) for g in data['generators']])
    sq=close(list({mul(x,x) for x in G}))
    halves={frozenset(sq|{mul(x,y) for y in sq}) for x in G-sq}
    assert all(len(H)==96 for H in halves)
    rows=[]
    for H in sorted(halves,key=sorted):
        rows.append(dict(profile=profile(H),orbit=len({h[0] for h in H}),preserves=all(h[0] in data['first_component'] for h in H)))
        if profile(H)==profile(T):
            rows[-1]['abstract']=identify(H)
            if rows[-1]['orbit']==12:rows[-1]['action']=identify(H,True)
    return dict(tomotope=profile(T),halves=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))