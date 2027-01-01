"""Rank-five up sector with hypothetical single mirror mass."""
import numpy as np,json
from pathlib import Path
p=Path(__file__).resolve().parent
Y=np.array(json.loads((p.parent/'causal_holonomy_20270101/matter/up.json').read_text())['matrices'][0],float)
data={(r['n'],r['measure'],r['t']):r for r in json.loads((p/'metric5.json').read_text())}
def half(A):
    w,v=np.linalg.eigh(np.array(A,complex))
    assert min(w)>0
    return (v/np.sqrt(w))@v.conj().T
out=[]
for n in [7,9,10]:
    for m in [0,1]:
        for key in ['raw','train','held']:
            a,b=[half(data[n,m,i][key]) for i in (3,0)]
            T=a.T@Y@b
            sig=np.linalg.norm(T,2)
            keep=[]
            for row in b:
                N=np.linalg.svd(row[None,:])[2][1:].conj().T
                f=np.linalg.norm(T@N,2)/sig
                assert abs(f*f+abs(row@b[0].conj())**2/np.linalg.norm(row)**2/np.linalg.norm(b[0])**2-1)<1.e-10
                keep.append(float(f))
            out.append(dict(n=n,measure=m,method=key,proxy=sig,retained=keep))
            if key=='held':print(n,m,sig,keep)
(p/'normalize.json').write_text(json.dumps(out,indent=1)+'\n')
