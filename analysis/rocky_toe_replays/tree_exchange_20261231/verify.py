import os,json
os.environ.update(OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
from pathlib import Path
import transport,trees,chart,flow,bracket,nucleation,hierarchy,cost_bound,walls
if __name__=='__main__':
    out={}
    for mod in (transport,trees,chart,flow,bracket,nucleation,hierarchy,cost_bound,walls):
        out[mod.__name__]=mod.test()
        print(mod.__name__,'passed',flush=True)
    assert all(x['consistent'] for x in out['hierarchy'])
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
