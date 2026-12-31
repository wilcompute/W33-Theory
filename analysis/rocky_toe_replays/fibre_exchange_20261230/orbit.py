"""Replay 13155 in isolated scratch with a step and projection control."""
from pathlib import Path
import sys,json,tempfile,subprocess,os
import numpy as np
root=Path(__file__).resolve().parents[3]
def rerun(seed=11,fine=.5,repeats=2):
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)
        (p/'data').mkdir()
        (p/'analysis').mkdir()
        src=(root/'analysis/toe_pass13155_near.py').read_text()
        assert src.count('for _ in range(2):')==1
        src=src.replace('FINE = 0.5','FINE = '+str(fine)).replace('for _ in range(2):',f'for _ in range({repeats}):')
        if repeats==-1:
            patch="""    from scipy.sparse.linalg import lsmr
    C_all = sp.hstack((D,P,sp.csr_matrix(U)),format='csr')
    for col in range(F1.shape[1]):
        bcol=F1[:,col]
        F1[:,col]=bcol-C_all@lsmr(C_all,bcol,atol=1e-13,btol=1e-13,maxiter=10000)[0]
"""
            src=src.replace("for _ in range(-1):","for _ in range(2):").replace('    out["left_over"]',patch+'    out["left_over"]')
        (p/'analysis/run.py').write_text(src)
        env=dict(os.environ,PYTHONPATH=str(root/'analysis'),OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
        subprocess.run([sys.executable,'-B','run.py','800',str(seed),'9','1.2','45','.9'],cwd=p/'analysis',
                       env=env,check=True,stdout=subprocess.DEVNULL)
        name=f'toe_pass13155_near_800_{seed}_9.0_1.2_0.9.json'
        d=json.loads((p/'data'/name).read_text())
        return dict(seed=seed,fine=fine,repeats=repeats,leak=d['left_over'],
                    times=[d[k]['time'] for k in ('texts','texts_clean','smooth','smooth_springs')])
def audit():
    rows=[]
    for f in sorted((root/'data').glob('toe_pass13155_near_*_9.0_1.2_0.9.json')):
        d=json.loads(f.read_text())
        rows.append([d[k]['time']/d['smooth']['time'] for k in ['texts','texts_clean']]+[d['left_over'],d['softness'][0]/d['softness'][1]])
    a=np.array(rows)
    return dict(n=len(rows),mean=a.mean(0).tolist(),std=a.std(0).tolist(),max_leak=a[:,2].max())
if __name__=='__main__':
    print(json.dumps(dict(archive=audit(),runs=[rerun(11,.5,k) for k in [-1,20]] if '--deep' in sys.argv else []),indent=2))
