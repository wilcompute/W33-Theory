from gauge import run
from pathlib import Path
import json
frozen=json.loads(Path(__file__).with_name('common_e6_flux_results.json').read_text())
rows=[run(5,q) for q in [1,-2,4]]
for a,b in zip(rows,frozen['blocks']):
 assert a['index']==b['index'] and abs(a['gap']-b['gap'])<1e-9 and abs(a['plaquette']-b['plaquette'])<1e-9
assert sum(m*r['index'] for m,r in zip([16,10,1],rows))==72
print(json.dumps(rows,indent=2))
