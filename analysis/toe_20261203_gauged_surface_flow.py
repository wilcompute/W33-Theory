"""Exact gauge-reduced Z3 flat caging on triangulated oriented surfaces."""
import itertools, json
from collections import defaultdict, deque

def incidence(faces):
    edge_faces=defaultdict(list)
    for i,f in enumerate(faces):
        for a,b in zip(f,f[1:]+f[:1]):
            e=tuple(sorted((a,b))); edge_faces[e].append((i,1 if a<b else -1))
    assert all(len(v)==2 and v[0][1]==-v[1][1] for v in edge_faces.values())
    return list(edge_faces.values())

def bipartite(inc,n):
    adj=[[] for _ in range(n)]
    for ((i,_),(j,_)) in inc:adj[i].append(j);adj[j].append(i)
    color={0:1};q=deque([0]);good=True
    while q:
        i=q.popleft()
        for j in adj[i]:
            if j not in color:color[j]=-color[i];q.append(j)
            elif color[j]==color[i]:good=False
    assert len(color)==n
    return good,color

def check(faces,brute=False):
    inc=incidence(faces); n=len(faces); E=len(inc); V=len(set(itertools.chain.from_iterable(faces)))
    good,color=bipartite(inc,n)
    cert=dict(V=V,E=E,F=n,chi=V-E+n,dual_bipartite=good,physical_flat_dimension=3**(E-n+1),defect_free_states=2 if good else 0)
    if good:
        b=[color[i]*s%3 for ((i,s),_) in inc]
        assert all(b)
        sums=[0]*n
        for x,ls in zip(b,inc):
            for i,s in ls:sums[i]+=s*x
        assert not any(x%3 for x in sums)
        assert all(x!=(-x)%3 for x in b)
        cert['local_distinguishability']=True
    if brute:
        count=0; flat=0; best=E
        for b in itertools.product(range(3),repeat=E):
            sums=[0]*n
            for x,ls in zip(b,inc):
                for i,s in ls:sums[i]+=s*x
            if any(x%3 for x in sums):continue
            flat+=1; z=b.count(0);best=min(best,z);count+=z==0
        assert flat==cert['physical_flat_dimension'] and count==cert['defect_free_states']
        cert.update(brute_flat=flat,brute_defect_free=count,minimum_zero_edges=best)
    return cert

def torus(L,M):
    v=lambda i,j:(i%L)*M+j%M
    return [f for i in range(L) for j in range(M) for f in [(v(i,j),v(i+1,j),v(i+1,j+1)),(v(i,j),v(i+1,j+1),v(i,j+1))]]

def suspension(k):
    return [f for i in range(k) for f in [(k,i,(i+1)%k),(k+1,(i+1)%k,i)]]

def run():
    tetra=[(0,2,1),(0,1,3),(1,2,3),(2,0,3)]
    out={'tetrahedron':check(tetra,True),'triangular_bipyramid':check(suspension(3),True),'octahedron':check(suspension(4),True),'pentagonal_bipyramid':check(suspension(5)), 'torus_4x6':check(torus(4,6)), 'torus_5x5':check(torus(5,5))}
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
