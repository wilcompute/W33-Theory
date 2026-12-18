"""Simple Wilson loops, binary observability and sign frustration."""
from toe_20261218_spin_cover import M,edges,np,json,Path
from collections import Counter
L={}
for i,j,p in edges:
    if i<j:
        L[i,j]=M[tuple(p)]
        L[j,i]=L[i,j].conj().T
index={e:k for k,e in enumerate(sorted(e for e in L if e[0]<e[1]))}
def loops(path,n):
    i=path[-1]
    if len(path)==n:
        if path[1]<i and (i,path[0]) in L:yield path
        return
    for j in range(path[0]+1,27):
        if (i,j) in L and j not in path:yield from loops(path+[j],n)
def insert(B,x,y,certificate):
    while x:
        k=x.bit_length()
        if k not in B:
            B[k]=x,y,certificate
            return
        a,b,c=B[k]
        x^=a
        y^=b
        certificate^=c
    if y:return certificate
out={}
total={}
from itertools import combinations
from toe_20261218_spin_cover import mul
perm={(i,j):tuple(p) for i,j,p in edges}
# Tr(spin)^2 = 1 + Tr(vector) + Tr(exterior^2 vector).
def char(p):
    return sum({p[a],p[b]}=={a,b} for a,b in combinations(range(5),2))-sum(i==j for i,j in enumerate(p))
def square(p):
    v=char(p)
    return 1+v+(v*v-char(mul(p,p)))//2
quads={}
for n in [3,4,5]:
    B={};raw={};hist=Counter();witness=None
    for start in range(27):
        for path in loops([start],n):
            x=0
            U=np.eye(4)
            q=tuple(range(5))
            for i,j in zip(path,path[1:]+path[:1]):
                x^=1<<index[min(i,j),max(i,j)]
                U=L[i,j]@U
                q=mul(perm[i,j],q)
            t=np.trace(U)
            assert abs(t*t-square(q))<1e-8
            t=round(float(t.real),7) or 0
            hist[t]+=1
            if n==4:quads.setdefault(tuple(sorted(path)),[]).append(t)
            insert(raw,x,0,set())
            if t:
                w=insert(B,x,int(t<0),{tuple(path)})
                if w and (not witness or len(w)<len(witness)):witness=sorted(w)
                insert(total,x,0,set())
    out[n]=dict(histogram=dict(hist),all_rank=len(raw),visible=len(B),cumulative=len(total),frustrated=witness)
    print(n,hist,len(raw),len(B),len(total),len(witness or []),flush=True)
stat=Counter()
for group in quads.values():
    if len(group)==3:
        stat[str(tuple(sorted(map(abs,group)))),int(np.sign(np.prod(group)))]+=1
print(stat)
assert stat=={('(1.0, 1.0, 1.0)', -1):1080}
out['tetrahedra']={str(k):v for k,v in stat.items()}
assert [out[i]['visible'] for i in (3,4,5)]==[0,189,190]
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
