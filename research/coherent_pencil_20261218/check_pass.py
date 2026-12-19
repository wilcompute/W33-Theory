"""Cross-check the archived outputs after running the experiments."""
import json
from pathlib import Path
def read(s):return json.loads(Path(__file__).with_name(s+'.json').read_text())
assert all(not x['split'] for x in read('sections')['tests'])
assert read('kernels')['39_support']['lift_order']==1536
assert [x['fixed'] for a in read('lift_classes').values() for x in a]==[233,191]
v=read('verified_lift')
assert v['edges']==96 and v['fixed']==191 and len(v['joint'])==4
assert all(v['joint'][str((i==j,i,j))]==384 for i in range(2) for j in range(2))
z=read('syndrome')
assert sorted(z['octads'].values())==[87]+[96]*7 and z['logical_order']==6
assert len(set(tuple(x[0]) for x in z['axis_labels'].values() if len(x)==1))==3
assert len(z['Z'])==3 and all(x.startswith('(2,') and y==4 for x,y in z['Z'].items())
assert len(read('frames27')['frames'])==27
assert sorted(x['size'] for x in read('triangles')['orbits'])==[360,2880]
assert read('selector')['remaining']==1
assert read('tensor_clock')['clock']['dirac_zeros']==1
assert max(x['trace'] for x in read('field'))<1e-10
assert min(x['checked_until'] for x in read('flavor_bound')['normal'])>.00397
assert read('cp_test')['gap']>38
print('Cross-checks passed')
