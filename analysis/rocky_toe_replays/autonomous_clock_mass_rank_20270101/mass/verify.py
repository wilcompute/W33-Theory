"""Standalone signed-flux and autonomous spin-vacuum replay."""
from pathlib import Path
import subprocess,sys,os,json
p=Path(__file__).resolve().parent
for x in ('spin_lift','joint_vacuum','reciprocal','fcc_green'):
    subprocess.run([sys.executable,'-B',str(p/(x+'.py'))],check=True,
                   env=dict(os.environ,OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1'))
    json.loads((p/(x+'.json')).read_text())
print('PASS all four native spin / joint flux / reciprocal / FCC entrypoints')
