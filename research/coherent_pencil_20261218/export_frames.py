"""Export numerical frames from the same initialization as Pass 13005 pull."""
from pathlib import Path
import json,sys,os,contextlib
out=Path(__file__).resolve().parent
root=out.parents[1]
sys.path.insert(0,str(root/'analysis'))
os.chdir(root)
src=(root/'analysis/toe_pass13005_nuphase.py').read_text(encoding='utf8').split('for s in itertools.product')[0]
frames={}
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
    print(lab,F['shape'],list(F['U']),flush=True)
json.dump(frames,open(out/'flavor_frames.json','w'))
