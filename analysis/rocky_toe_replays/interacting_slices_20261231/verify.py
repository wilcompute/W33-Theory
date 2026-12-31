import os,json
from pathlib import Path
os.environ.update(OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
import reconnect,cubic,sector,matter,order_gate,cotton_gate,foliation,scale,acoustic,families
if __name__=='__main__':
    out={}
    for module in (reconnect,cubic,sector,matter,order_gate,cotton_gate,foliation,scale,acoustic,families):
        out[module.__name__]=module.test()
        print(module.__name__,'passed',flush=True)
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
