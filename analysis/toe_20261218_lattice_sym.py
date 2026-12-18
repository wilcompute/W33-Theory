"""Colored graph automorphisms of the signed vacuum shell."""
from pathlib import Path
import igraph as ig,numpy as np,json
from collections import Counter
X=np.array([[1-2*int(t) for t in format(int(row['negative_bits'],16),'0720b')] for row in json.loads(Path(__file__).with_name('toe_20261218_icosa.json').read_text())['e8_lines']])
X=np.vstack([X,-X])
G=X@X.T//120
def graph(A):
    return ig.Graph(n=len(A),edges=list(zip(*np.where(np.triu(A,1)))))
out={}
for name,A,M in [('signed',G==2,G),('lines',abs(G[:120,:120])==2,abs(G[:120,:120])),('root_lines',G[:120,:120]==0,None)]:
    g=graph(A)
    gen=g.automorphism_group()
    order=g.count_automorphisms()
    ok=M is None or all(np.array_equal(M[np.ix_(p,p)],M) for p in gen)
    print(name,order,len(gen),ok,flush=True)
    out[name]=dict(order=order,preserves=ok,generators=gen)
Path(__file__).with_suffix('.json').write_text(json.dumps(out)+'\n')
