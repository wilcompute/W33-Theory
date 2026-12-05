from collections import Counter
from itertools import product
import json

edges = [(m, 7+(m+t)%7) for m in range(7) for t in (0,6,4)]
links = [[] for _ in range(14)]
for j,(u,v) in enumerate(edges):
    links[u].append((v,j,1))
    links[v].append((u,j,-1))
root=7
ell=[0]*21
for j,s in [(3,1),(5,-1),(7,-1),(8,1),(18,-1),(19,1)]:
    ell[j]=s
ell=tuple(ell)
pivot=0

def rooted_characters(length, omit_pivot=False):
    a=[0]*21
    out=Counter()
    def visit(u,n):
        if n==0:
            if u==root: out[tuple(i%3 for i in a)] += 1
            return
        for v,j,s in links[u]:
            if omit_pivot and j==pivot: continue
            a[j]+=s
            visit(v,n-1)
            a[j]-=s
    visit(root,length)
    return out

def faces(mask):
    turn=[]
    for v,js in enumerate(links):
        js=sorted(j for _,j,_ in js)
        js=sorted(js,key=lambda j:j%3)
        k=1-2*(mask>>v&1)
        turn.append({j:js[(i+k)%3] for i,j in enumerate(js)})
    seen=set()
    result=[]
    for j in range(21):
        if j in seen: continue
        a=[0]*21
        while j not in seen:
            seen.add(j)
            q=turn[edges[j][1]][j]
            a[j]+=1; a[q]-=1
            j=turn[edges[q][0]][q]
        result.append(a)
    return result

def ckey(v):
    return tuple(i%3 for i in v)

def coset_representatives(fs):
    row_space=sorted({ckey(map(sum,zip(*(tuple(c*x for x in r) for c,r in zip(cs,fs))))) for cs in product(range(3),repeat=len(fs)-1)})
    return lambda v:min(ckey(map(sum,zip(v,r))) for r in row_space)

def summarize(omit):
    zero=(0,)*21
    neg=ckey(-x for x in ell)
    target=ckey(ell)
    rep=coset_representatives(faces(2))
    res={}
    for k in range(0,11,2):
        c=rooted_characters(k,omit)
        assert c==Counter({ckey(-i for i in w):n for w,n in c.items()})
        q=Counter()
        for w,n in c.items(): q[rep(w)] += n
        assert rep(target)!=rep(zero) and rep(target)!=rep(neg)
        res[k]={'characters':len(c),'target':c[target],'target_inverse':c[neg],
                'other_nonzero':len(c)-1-int(target in c)-int(neg in c),
                'source_code_characters':len(q),'restricted_target':q[rep(target)],
                'restricted_other_nonzero':len(q)-1-int(rep(target) in q)-int(rep(neg) in q)}
    return res

result={'all_edges':summarize(False),'without_pivot':summarize(True)}

def dart_chain(mask,root,pivot):
    def head(j,s): return edges[j][s==1]
    def departing(v,j):
        return (j,1 if edges[j][0]==v else -1)
    adj={}
    def stitch(a,b,j,s):
        adj.setdefault(a,[]).append((b,j,s))
        adj.setdefault(b,[]).append((a,j,-s))
    for v,js in enumerate(links):
        js=sorted((j for _,j,_ in js),key=lambda j:j%3)
        k=1-2*(mask>>v&1)
        for i,j in enumerate(js):
            out,ss=departing(v,js[(i+k)%3])
            arrival=departing(v,j)
            a=('out',j) if v==root else (j,-arrival[1])
            b=('in',out) if head(out,ss)==root else (out,ss)
            stitch(a,b,out,ss)
    start=('out',pivot)
    a=start
    prev=None
    walk=[]
    while a[0]!='in':
        nxt=[(b,j,s) for b,j,s in adj[a] if b!=prev]
        assert len(nxt)==1
        b,j,s=nxt[0]
        walk.append((j,s))
        prev,a=a,b
        assert len(walk)<=42
    assert len(adj[a])==1
    return a,walk

assert all(len(dart_chain(2,root,j)[1])>0 for _,j,_ in links[root])
terminal,walk=dart_chain(2,root,pivot)
assert terminal==('in',4)
assert len(walk)==8
assert tuple(sum(s for j,s in walk if j==i) for i in range(21))==ell
assert not any(j==pivot for j,s in walk)
reverse_terminal,reverse=dart_chain(130,root,pivot)
assert reverse!=walk # retaining the source turn bit at the root matters

def gauge_tree():
    parents=list(range(14))
    def find(v):
        while parents[v]!=v: v=parents[v]
        return v
    chords=[]
    for j,(v,w) in enumerate(edges):
        a,b=find(v),find(w)
        if a==b: chords.append(j)
        else: parents[a]=b
    return chords
chords=gauge_tree()
code_words=moved=0
def dot(a,b): return sum(x*y for x,y in zip(a,b))%3
for a in product(range(3),repeat=len(chords)):
    x=[0]*21
    for j,t in zip(chords,a): x[j]=t
    if any(dot(f,x) for f in faces(2)): continue
    for q in range(3): # any component of neutral carrier-reference pair
        carrier=(q+sum(s*x[j] for j,s in walk))%3
        y=x.copy()
        y[pivot]=(x[pivot]+carrier-q)%3
        assert not any(dot(f,y) for f in faces(130))
        assert (carrier-sum(s*y[j] for j,s in walk))%3==q
        assert (y[pivot]-dot(ell,y))%3==x[pivot]
    code_words+=1
    moved+=x!=y
assert (code_words,moved)==(81,54)
assert result['all_edges'][8]['restricted_other_nonzero']==26
assert result['without_pivot'][8]['restricted_other_nonzero']==20
result['local_rotor']={'terminal':terminal,'read_walk':walk,'history_hops':2*len(walk)+1,'source_code_words':code_words,'moved_words':moved}
if __name__=="__main__": print(json.dumps(result,indent=2))
