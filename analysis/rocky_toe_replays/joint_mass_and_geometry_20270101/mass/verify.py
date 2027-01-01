"""Run all standalone signed exchange investigations."""
from pathlib import Path
import subprocess,sys,os,json
p=Path(__file__).resolve().parent
for x in ('flux','spatial','native_dirac'):
    subprocess.run([sys.executable,'-B',str(p/(x+'.py'))],check=True,
                   env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1'))
    json.loads((p/(x+'.json')).read_text())
print('PASS all three signed collision / FCC mass entrypoints')
