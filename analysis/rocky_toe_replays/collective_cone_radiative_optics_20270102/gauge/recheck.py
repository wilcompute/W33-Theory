import json, pathlib, numpy as np
from native_binary import run
a=json.loads(pathlib.Path('native_binary.json').read_text())
for ref in a:
 b=run(ref['L'])
 for key in ref:
  if key!='transverse': assert np.isclose(b[key],ref[key],rtol=2e-6,atol=2e-8),(key,b[key],ref[key])
 for t,u in zip(ref['transverse'],b['transverse']):
  for k in t:
   if k=='low_poles': continue
   assert np.isclose(t[k],u[k],rtol=2e-6,atol=2e-8),(ref['L'],k,t[k],u[k])
  for name,select in [('lowest',lambda x:x[0]),('dominant',lambda x:max(x,key=lambda a:a[2]))]:
   x,y=select(t['low_poles']),select(u['low_poles'])
   assert np.allclose(x,y,rtol=2e-6,atol=2e-8),(ref['L'],name,x,y)
  print('L',ref['L'],'PASS moments, lowest and dominant probe poles',u['low_poles'][0],flush=True)
 print('L',ref['L'],'PASS all invariant counts',flush=True)

