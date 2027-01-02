from pathlib import Path
import subprocess,sys,os
base=Path(__file__).resolve().parent
env=dict(os.environ,OPENBLAS_NUM_THREADS='1')
for file in ('pachner.py','energy_transport.py','tensor_source.py'):
    subprocess.run([sys.executable,'-B',str(base/file)],cwd=base,env=env,check=True)
print("PASS all three incidence/energy/tensor verifiers")
