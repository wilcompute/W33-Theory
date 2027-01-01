"""Apply the published 13192 job and cuts unchanged to an omitted phase."""
from pathlib import Path
import os,sys,json
from concurrent.futures import ProcessPoolExecutor
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
here=Path(__file__).resolve().parent
os.chdir(here.parents[1])
sys.path.insert(0,os.getcwd())
import toe_pass13192_own as own
if __name__=='__main__':
    jobs=[(1/20,f,2/5) for f in (.07,.1,.14,.18,.24,.32)]
    with ProcessPoolExecutor(3) as pool:
        data=list(pool.map(own.job,jobs))
    for z in data:
        rows=[r for r in z['rows'] if .025<r['neutrino']<.1]
        print(z['f'],z['forces'],z['light'],min(rows,key=lambda r:r['miss'],default=None))
    (here/'probe.json').write_text(json.dumps(data,indent=2)+'\n')
