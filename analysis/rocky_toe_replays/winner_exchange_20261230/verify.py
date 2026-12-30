import sys,os,json,subprocess
from pathlib import Path
for name in ('certificate','finite','minimal','rank','gain','clocks','equivalence','tensor','wires','contest'):
    s=subprocess.check_output([sys.executable,'-B',str(Path(__file__).with_name(name+'.py'))],
                             env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    json.loads(s)
    print(name,'OK',flush=True)
