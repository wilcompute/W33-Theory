import os,json
os.environ.update(OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
import cost,feedback,passage,species,geometry,curvature,tensor
from pathlib import Path
def test():
    F=feedback.test()
    b=F['rows'][1]['b']
    return dict(serial=cost.test(),feedback=F,passage=passage.test(),species=species.closed(),geometry=geometry.test(),curvature=curvature.test(),tensor=tensor.test(b))
if __name__=='__main__':
    R=test()
    Path(__file__).with_name('results.json').write_text(json.dumps(R,indent=2,allow_nan=False)+'\n')
    print('verified',R['feedback']['critical_votes'],R['species']['critical'],R['curvature']['cut'],R['tensor']['wave_gaps'])
