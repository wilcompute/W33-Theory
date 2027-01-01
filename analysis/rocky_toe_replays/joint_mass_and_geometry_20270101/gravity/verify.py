"""Run all gravity comparators from this directory."""
from pathlib import Path
import subprocess,sys,os
base=Path(__file__).resolve().parent
env=dict(os.environ,OPENBLAS_NUM_THREADS='1')
for script in ('dynamic_metric.py','correlated_lapses.py','local_metric.py','two_hodge.py'):
    subprocess.run([sys.executable,str(base/script)],cwd=base,env=env,check=True)
print('PASS all 4 dynamical metric verifiers')
