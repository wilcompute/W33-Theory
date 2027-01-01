import os,json
from pathlib import Path
os.environ.update(OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
import reverse,vacuum,census,cert,scale_free,gauge,boundary,waves
def test():
    out=dict(reciprocal=reverse.test(),vacuum=vacuum.test(),gauge=gauge.test(),majorana=scale_free.test(),
             geometry=[cert.cert(3.**(-k)) for k in (1,2,3)],census=census.census(),
             boundary=boundary.test(),waves=waves.test())
    assert out['census']['stationary_pairs'][1]==0
    return out
if __name__=='__main__':
    out=test()
    Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2,default=float)+'\n')
    print(out['majorana'],out['geometry'][0],out['waves'][-1])
