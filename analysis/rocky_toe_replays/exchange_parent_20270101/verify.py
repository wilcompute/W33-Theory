"""Run in this directory. Numerical checks, not a substitute for the proofs."""
import os
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[name]='1'
from pathlib import Path
import json
import orbit,order,parent,match,tower,reversible,signs,turns,bridge,descent,refine,matter

if __name__=='__main__':
    result={}
    for m in [parent,match,tower,reversible,signs,turns,bridge,descent,refine,matter]:
        result[m.__name__]=m.test()
        print(m.__name__,'passed',flush=True)
    result['obstruction']=tower.obstruction()
    result['parity']=matter.parity()
    result["order"]=order.test(result["descent"])
    result["orbit"]=orbit.test(result["descent"])
    Path(__file__).with_name('results.json').write_text(json.dumps(result,indent=2)+'\n')
    print('All 14 checks passed')
