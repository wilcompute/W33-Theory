"""Regenerate all outputs with --full or check the committed certificates."""
import json,subprocess,sys
from pathlib import Path
from collections import Counter
import numpy as np
from sympy import Matrix,Rational
p=Path(__file__).resolve().parent
if '--full' in sys.argv:
    for f in 'exchange kinetic rational stability quartic metric4 flavor lines metric5 normalize'.split():
        subprocess.run([sys.executable,'-B',f+'.py'],cwd=p,check=True)
def read(k):return json.loads((p/(k+'.json')).read_text())
r=read('rational')
assert r['rank13']==1 and len(r['tables'])==4
for Y in r['tables'].values():assert Matrix(Y).applyfunc(Rational).det()!=0
assert read('stability')['syzygy_rank']==20
q=read('quartic')
assert [q[k]['rank'] for k in ('QQQL','uude','other_QQQL')]==[0,0,2]
assert all(a['tests']==9 and not a['ambiguity'] for a in q.values())
assert Counter(tuple(z) for *_,v in read('lines') for z in v)=={(0,0):25,(1,1):45,(1,2):5}
for f in ('derivative','derivative4'):assert max(read(f))<1e-6
for f in ('metric4','metric5'):
    rows=read(f)
    assert len(rows)==30
    for a in rows:
        assert np.linalg.eigvalsh(np.array(a['held'],complex)).min()>0
for row in read('normalize'):assert row['retained'][0]<1e-10
for row in read('flavor'):assert np.allclose((np.array(row['V'])**2).sum(0),1)
for row in read('kinetic'):
    assert abs(row['dense'][0]-row['dense'][1])<1e-7
    assert np.isclose(row['target'],row['rows'][-1][-1],rtol=.007,atol=.0002)
e=read('exchange')
assert e['factor_error']<1e-12
assert all(np.isclose(x['visibility']**2+x['distinguishability']**2,1) for x in e['records'])
print('All exchange, kinetic, ring, stability, quartic, line and metric checks passed.')
