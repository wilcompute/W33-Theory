"""Certify a six-dimensional lift with integer A5 roots. Seed from one_dark_site."""
from pathlib import Path
import numpy as np,json
from itertools import permutations
import networkx as nx
def run():
    lines=json.loads(Path(__file__).with_name('toe_20261217_dark_tetra.json').read_text())['lines']
    x=np.array(json.loads(Path(__file__).with_name('toe_20261217_one_dark_site.json').read_text())['experiments'][3]['points'])
    s=x@np.linalg.eigh(x.T@x)[1][:,-1]
    o=np.where(abs(s)>.8)[0]
    u=np.where(abs(s)<.8)[0]
    assert len(o)==10 and all(len(set(o)&set(c))==1 for c in lines)
    y=x[u]
    H=np.rint((9*y@y.T-1)/4).astype(int)
    print(np.unique(H,return_counts=True),np.linalg.eigvalsh(H).round(4))
    I=np.eye(6,dtype=int)
    R=np.array([I[i]-I[j] for i,j in permutations(range(6),2)])
    def graph(h):
        G=nx.Graph()
        for i in range(30):
            for j in range(i):G.add_edge(i,j,value=int(h[i,j]))
        return G
    gm=nx.isomorphism.GraphMatcher(graph(H),graph(R@R.T),edge_match=lambda a,b:a==b)
    assert gm.is_isomorphic()
    Y=np.zeros((40,7),dtype=int)
    Y[o,0]=-3
    Y[u,0]=1
    Y[u,1:]=2*R[[gm.mapping[i] for i in range(30)]]
    assert np.array_equal(Y@Y.T,np.rint(9*x@x.T).astype(int)) or np.array_equal(H,(Y[u,1:]@Y[u,1:].T)//4)
    for c in lines:
        assert np.array_equal(Y[c]@Y[c].T,12*np.eye(4,dtype=int)-3)
    print('exact',o,flush=True)
    return dict(ovoid=o.tolist(),vectors_times_three=Y.tolist())
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2)+'\n')
