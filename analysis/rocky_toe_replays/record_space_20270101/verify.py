from pathlib import Path
import os,sys,subprocess
here=Path(__file__).resolve().parent
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='1'
for name in ['metric3','vacuum','reconstruct','cone','pulse','orientation','heat','direct','curves','phase_control','shapes','tilt','selection']:
    subprocess.run([sys.executable,'-B',str(here/(name+'.py'))],check=True,cwd=here)
    print('PASS',name,flush=True)
