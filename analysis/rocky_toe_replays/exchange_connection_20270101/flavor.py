"""Common left Q frame. Relative singular values and CKM moduli under trial metrics."""
import json,numpy as np
from pathlib import Path
from fractions import Fraction
p=Path(__file__).resolve().parent
data={(r['n'],r['measure'],r['t']):r for r in json.loads((p/'metric4.json').read_text())}
tabs=json.loads((p/'rational.json').read_text())['tables']
out=[]
for n in (7,9,10):
    for m in (0,1):
        for key in ('raw','train','held'):
            def half(t):
                A=np.array(data[n,m,t][key],complex).real # conjugation-symmetrized ensemble
                w,v=np.linalg.eigh(A)
                assert min(w)>0
                return (v/np.sqrt(w))@v.T
            row=dict(n=n,measure=m,method=key)
            L={}
            for name,i,j in [('up',0,3),('down',0,1),('lepton',4,2),('neutrino',4,4)]:
                Y=np.array([[float(Fraction(a)) for a in b] for b in tabs[name]])
                U,s,_=np.linalg.svd(half(i).T@Y@half(j))
                L[name]=U[:,::-1]
                row[name]=(s[::-1]/s[0]).tolist()
            row['V']=abs(L['up'].T@L['down']).tolist()
            out.append(row)
            if key=='held':print(n,m,row['up'],row['down'],row['V'][0])
(p/'flavor.json').write_text(json.dumps(out,indent=1)+'\n')
