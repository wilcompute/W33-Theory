"""Replay the six experiments. Run with the repository's Python environment."""
import subprocess,os,sys
from pathlib import Path
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[name]='1'
here=Path(__file__).resolve().parent
for script in ('phase','winding','clock','gravity','independent','metric_mix'):
    subprocess.run([sys.executable,'-B',str(here/(script+'.py'))],cwd=here,check=True)
    print(script,'passed',flush=True)
