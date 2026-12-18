"""Export numerical chart map to avoid repeating the exact pencil calculation."""
from toe_20261211_tianyau_exact_cyclotomic_yoneda import pts,xpol,mons,jetbasis,K
from pathlib import Path
import numpy as np,json,sympy as sp
def read(f):return json.loads(Path(__file__).with_name('toe_'+f+'.json').read_text())
def dump(a):
    x=np.vectorize(lambda v:complex(K.to_sympy(v).evalf()))(np.asarray(a,dtype=object))
    return np.stack([x.real,x.imag],axis=-1).tolist()
def field(rows):return np.array([[K.from_sympy(sp.sympify(x)) for x in r] for r in rows],dtype=object)
jet=field(read('20261217_arrow_pair')['lift'])
p=field(read('20261217_jet_primitive')['syzygies'])
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(pts=dump(pts),P=dump(xpol),cubics=mons(3),jetbasis=jetbasis(3),jet=dump(jet),p=dump(p),mon12=mons(12)),default=int)+'\n')
