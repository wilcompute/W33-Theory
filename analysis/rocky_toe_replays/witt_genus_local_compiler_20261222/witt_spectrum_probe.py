"""Probe whether Hodge spectrum is integral (do not infer from the lowest gaps)."""
import numpy as np,json
from pathlib import Path
ns={}
exec(Path(__file__).with_name('witt_genus_hamiltonian.py').read_text().split('P=1000003;')[0],ns)
out=[]
for w in range(2,39):
    by,dim,cols=ns['matrices'](w,'witt')
    M=[np.zeros((dim[k-1],dim[k])) if k else np.zeros((0,dim[k])) for k in range(len(dim))]
    for k in range(1,len(dim)):
        for j,c in enumerate(cols[k]):
            for i,v in c.items():M[k][i,j]=v
    allvals=[]
    for k,d in enumerate(dim):
        if not d:continue
        L=M[k].T@M[k]
        if k+1<len(dim):L+=M[k+1]@M[k+1].T
        allvals+=list(np.linalg.eigvalsh(L))
    nonint=[x for x in allvals if abs(x-round(x))>1e-7]
    out.append({'weight':w,'multiplicity':len(allvals),'noninteger':len(nonint),'example':float(nonint[0]) if nonint else None})
print(json.dumps(out,indent=2))
