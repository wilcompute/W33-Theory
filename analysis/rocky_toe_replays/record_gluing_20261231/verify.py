import os,json
from pathlib import Path
os.environ.update(OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
import incidence,lift,flags,auto,arrow,transport,cover,pressure,lattice
def main():
    result={}
    for m in [incidence,lift,flags,auto,arrow,transport,cover,pressure,lattice]:
        result[m.__name__]=m.test()
        print(m.__name__,'passed',flush=True)
    Path(__file__).with_name('results.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':main()
