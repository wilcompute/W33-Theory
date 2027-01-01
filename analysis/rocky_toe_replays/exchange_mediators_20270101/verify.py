import subprocess,sys,os
from pathlib import Path
p=Path(__file__).resolve().parent
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='1'
for f in ('sectors','flavor','audit','links','induce','oblique','records','motif','branch'):
    subprocess.run([sys.executable,'-B',str(p/(f+'.py'))],cwd=p,check=True)
    print('PASS',f,flush=True)
