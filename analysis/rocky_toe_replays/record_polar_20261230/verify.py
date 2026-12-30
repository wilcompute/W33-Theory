from pathlib import Path
import subprocess,sys,json,os
for name in ('records','anomaly','passage','swap','excess','spacetime'):
    out=subprocess.check_output([sys.executable,'-B',str(Path(__file__).with_name(name+'.py'))],
                                env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1'))
    json.loads(out)
    print(name,'OK',flush=True)
