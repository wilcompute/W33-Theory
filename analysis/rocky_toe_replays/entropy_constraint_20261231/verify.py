import os,json
from pathlib import Path
os.environ.update(OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
import front,entropy,closure,patch_stress,cotton,jets,clock
if __name__=='__main__':
    out={}
    for m in [entropy,closure,front,patch_stress,cotton,jets,clock]:
        out[m.__name__]=m.test()
        print(m.__name__,'passed',flush=True)
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
