from pathlib import Path
import json,os,sys,subprocess
p=Path(__file__).resolve().parent
for name in ('light_vacuum','trion','gaussian_sign','ratio_controls'):
    subprocess.run([sys.executable,'-B',str(p/(name+'.py'))],check=True,env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1'))
    json.loads((p/(name+'.json')).read_text())
print('PASS all four shared-phase light-probe entrypoints')
