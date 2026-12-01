"""Apply measured native real-space Cartan flux indices to the signed chiral mass kernel."""
from pathlib import Path
R=Path(__file__).resolve().parent.parent
f=R/'analysis'/'toe_20261201_native_full4d_flux.py'
exec(compile(f.read_text().split('rows=[]\nfor args')[0],str(f),'exec'))
old=json.loads((R/'data'/'toe_20261201_native_full4d_flux.json').read_text())
table={(r['q'],r['p']):r for r in old if r['shape']==[3,3,3,3] and r['m']==1.5}
for q,p in itertools.product([-1,0,1],repeat=2):
    if (q,p) not in table:table[q,p]=run4((3,3,3,3),q,p,1.5)
    assert table[q,p]['index']==-q*p
# Use prior signed mass-kernel weight census, not a hard-coded Standard Model list.
# Snapshot from data/toe_20261201_signed_E6_chiral_mass_kernel.json on master.
weights=[[1,0,0,-2],[-1,1,0,-2],[0,-1,0,-2],[0,0,1,3],[0,0,-1,3],[0,0,0,0],[0,0,0,0],[0,-1,0,4],[-1,1,0,4],[1,0,0,4],[-1,0,-1,-1],[1,-1,-1,-1],[0,1,-1,-1],[-1,0,1,-1],[1,-1,1,-1],[0,1,1,-1],[0,0,0,-6]]
assert len(weights)==17
rows=[]
for a,b in itertools.combinations_with_replacement(range(3),2):
    ind=[table[w[a],w[b]]['index'] for w in weights]
    anomalies=[sum(w[k]*j for w,j in zip(weights,ind)) for k in range(4)]
    assert anomalies==[0]*4
    rows.append(dict(plane_generators=[a,b],index_sum=sum(ind),absolute_index_sum=sum(map(abs,ind)),weighted_index_sums=anomalies,component_indices=ind))
out=dict(table=[table[k] for k in sorted(table)],weights=weights,rows=rows,scope='Background-level direct sum of native U1 overlap blocks for three non-hypercharge Cartan generators of signed surviving Weyl weights. Hypercharge used as insertion, not large-charge flux. No dynamical gauge measure or mirror decoupling.')
print(json.dumps(rows),flush=True)
(R/'data'/'toe_20261201_native_cartan_anomaly_index.json').write_text(json.dumps(out,indent=2)+'\n')
