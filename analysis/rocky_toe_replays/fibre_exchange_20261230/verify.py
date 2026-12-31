from pathlib import Path
import json,os,subprocess,sys
for mod in ('stars','fibre','loop','action','exchange','orbit'):
    out=json.loads(subprocess.check_output([sys.executable,'-B',str(Path(__file__).with_name(mod+'.py'))],env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')))
    if mod=='orbit':assert out['archive']['n']>=10
    print(mod,'OK',flush=True)
