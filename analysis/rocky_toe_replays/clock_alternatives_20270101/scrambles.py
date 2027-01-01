"""Fresh quadratures with fixed curvature weights. Call with argument 1."""
import trial as m
from trial import np,json,p,sys
assert sys.argv[1]=='1'
# Reuse the integration definitions without reoptimizing.
from vacuum import evaluate,paired
info=json.loads((p/'vacuum1.json').read_text())
rows=[]
for k in (299,371,408,521,602,718):
    v=evaluate([paired(11,j) for j in (k,k+1000)],info['alpha'],np.array(info['weights']),1)
    rows.append(v)
    print(k,v['J'],flush=True)
(p/'scrambles.json').write_text(json.dumps(rows,indent=1)+'\n')
