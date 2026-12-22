"""A unit-amplitude degree-three compiler can manufacture tiny gaps absent from source."""
import numpy as np,math,json
from pathlib import Path
ns={'__file__':__file__}
exec(Path(__file__).with_name('witt_degree3.py').read_text().split('summary=[];')[0],ns)
bounded,lift=ns['bounded'],ns['lift']
out=[]
for a in [2,4,8,16,32,64,128,256]:
    rows,cc,cols,acc,root=bounded(np.array([[a]],dtype=int))
    M=np.zeros((len(rows),len(cc)))
    for i,r in enumerate(rows):
        for j,v in r.items():M[i,j]=v
    sv=np.linalg.svd(M,compute_uv=False);x=np.cos(2*math.pi*(np.arange(a)+.5)/a);y=np.zeros(len(cc));y[:a]=x
    for new,prev,j,s in acc:y[new]=(y[prev] if prev is not None else 0)+s*y[j]
    quotient=float(np.linalg.norm(M@y)/np.linalg.norm(y))
    bound=4*math.sin(math.pi/a)**2
    assert sv[-1]<=quotient+1e-8 and quotient<=bound+1e-8
    out.append({'coefficient':a,'source_gap':a,'graph_nodes':sum(M.shape),'compiled_gap':float(sv[-1]),'analytical_bound':bound,'trial':quotient,'gap_scaled_a2':float(sv[-1]*a*a)})
print(json.dumps(out,indent=2))
