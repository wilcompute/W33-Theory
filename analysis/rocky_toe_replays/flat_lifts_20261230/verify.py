from pathlib import Path
import os,sys,subprocess,json
for name in ('certificate','small','families','full','hopf','variational','routing','lapse'):
    out=json.loads(subprocess.check_output([sys.executable,'-B',str(Path(__file__).with_name(name+'.py'))],
                   env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')))
    if name=='families':assert [x['edges'] for x in out['graphs']]==[720,1200,96,6720,240]
    if name=='full':assert max(x['gap_max'] for x in out)<1e-9
    print(name,'OK',flush=True)
