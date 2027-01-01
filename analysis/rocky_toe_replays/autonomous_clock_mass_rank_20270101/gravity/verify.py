from pathlib import Path
import subprocess,sys,os
base=Path(__file__).resolve().parent
env=dict(os.environ,OPENBLAS_NUM_THREADS='1')
for script in ('clock_mass.py','schur_clock.py','subdivision.py','transported_clock.py'):
    subprocess.run([sys.executable,'-B',str(base/script)],cwd=base,env=env,check=True)
print('PASS all four clock/geometry verifiers')
