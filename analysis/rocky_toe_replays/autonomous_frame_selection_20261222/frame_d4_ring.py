"""D4 local ring moves, exact complementary blocks and induced K3 x K3."""
from pathlib import Path
import collections,itertools,json,numpy as np
ns={'__file__':__file__}
exec(Path(__file__).with_name('frame_selection_graph.py').read_text().split('# verify original graph')[0],ns)
F,adj,orth=ns['F'],ns['adj'],ns['orth'];idx={x:i for i,x in enumerate(F)}
allmask=(1<<120)-1
def orth_to(mask):
    b=allmask
    while mask:
        l=mask&-mask;mask^=l;b&=orth[l.bit_length()-1]
    return b
block_edges=collections.defaultdict(list)
for i,neighbors in enumerate(adj):
    for j in neighbors:
        if i<j:
            x=F[i]&F[j];C=orth_to(x);assert C.bit_count()==12
            assert (F[i]^x)&~C==0 and (F[j]^x)&~C==0
            block_edges[C].append((i,j))
assert len(block_edges)==3150 and set(map(len,block_edges.values()))=={9}
pairs=0;cells=0
for C,E in block_edges.items():
    D=orth_to(C);assert D.bit_count()==12 and orth_to(D)==C and D in block_edges
    if C>D:continue
    pairs+=1
    vertices=sorted(set(x for e in E+block_edges[D] for x in e));assert len(vertices)==9
    X=[F[i]&C for i in vertices];Y=[F[i]&D for i in vertices]
    assert len(set(X))==len(set(Y))==3 and len(set(zip(X,Y)))==9
    for a,b in itertools.combinations(range(9),2):
        assert (vertices[b] in adj[vertices[a]])==((X[a]==X[b])^(Y[a]==Y[b]))
        cells+=1
assert pairs==1575
assert all(len(set(adj[i])&set(adj[j]))==1 for i in range(len(F)) for j in adj[i] if i<j)
print(json.dumps({'D4_blocks':len(block_edges),'triangles':9450,'edge_triangle_multiplicity':1,'complement_pairs':pairs,'edges_per_block':9,'local_4_frame_choices':3,'local_pair_states':9,'induced_rook_graph_checks':cells,'ring_restriction_graph_edges':sum(map(len,block_edges.values())),'rook_spectrum':{4:1,1:4,-2:4}},indent=2))
