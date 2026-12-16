"""Search for an exact cyclic mode, including every marked graph as control."""
from toe_20261216_exchange import E,read,P
from itertools import combinations
from collections import Counter
import numpy as np,json
from sympy import Matrix
def run():
    out=[]
    for r in read('matching_law')['orbits']:
        m=r['deleted'];low={v for i in m for v in E[i]};V=sorted(set(range(80))-low)
        A=np.array([[int((min(i,j),max(i,j)) in E) for j in V] for i in V])
        Q=A@A@A@A-6*A@A+6*np.eye(74,dtype=int)
        hits=[]
        for i,j in combinations(sorted(low),2):
            if i//40!=j//40:continue
            def b(w):return np.array([int((min(w,v),max(w,v)) in E) for v in V])
            u=b(i)-b(j)
            if (Q@u).any():continue
            K=np.stack([np.linalg.matrix_power(A,k)@u for k in range(4)],axis=1)
            assert Matrix(K).rank()==4
            hits.append(dict(pair=[i,j],neutral=bool(not K.sum(0).any()),gram=(K.T@K).tolist(),vectors=K))
        Y=np.column_stack([h.pop('vectors') for h in hits]) if hits else np.zeros((74,1),int)
        out.append(dict(m=m,weight=r['orbit_size'],hits=hits,rank=Matrix(Y).rank()))
    print(Counter((len(r['hits']),r['rank']) for r in out),sum(r['weight'] for r in out if r['hits']))
    for r in out:
        if r['hits']:print(r['m'],r['rank'],[(t['pair'],t['neutral']) for t in r['hits']],r['hits'][0]['gram'])
    return out
if __name__=='__main__':
    (P/'toe_20261216_quartic_results.json').write_text(json.dumps(run(),separators=(',',':'))+'\n')
