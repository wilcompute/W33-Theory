"""Export numerical frames from the same initialization as Pass 13005 pull."""
from pathlib import Path
import json,sys,os,contextlib
out=Path(__file__).resolve().parent
root=out.parents[1]
sys.path.insert(0,str(root/'analysis'))
os.chdir(root)
src=(root/'analysis/toe_pass13005_nuphase.py').read_text(encoding='utf8').split('for s in itertools.product')[0]
frames={};rows=json.load(open(out/'interior.json'))
for lab in ['3','12','12pair']:
    sys.argv=['x',lab,'400']
    z={'__file__':str(root/'analysis/toe_pass13005_nuphase.py')}
    with contextlib.redirect_stdout(sys.stderr):exec(src,z)
    import numpy as np,itertools
    W=z['W']
    enc=lambda x:np.stack([x.real,x.imag],axis=-1).tolist()
    F=frames[lab]=dict(shape=z['shp'].tolist(),angle=float(z['tn']),W=enc(W),T=z['T'].tolist(),E=z['E'].tolist(),U={})
    for s in itertools.product((1,-1),(1,-1),(1,)):
        c=z['Lp'].sizes(W,np.array(s))
        if c is None:continue
        e,U=np.linalg.eigh((W*c)@W.conj().T)
        F['U'][str(s)]=enc(U[:,np.argsort(-abs(e))])
    for row in rows[lab]:
        p=row['p'];n=np.array([1,np.exp(p[0]+1j*p[2]),np.exp(p[1]+1j*p[3])])
        o,d,s,b=z['obs'](np.array(F['U'][row['sign']])@[1,1j],n)
        assert abs(row['delta']-d)<1e-6 and abs(s-row['total'])<1e-6
        assert np.allclose((o-z['T'])/z['E'],row['pulls'])
    print(lab,F['shape'],list(F['U']),flush=True)
