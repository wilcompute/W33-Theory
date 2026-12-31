"""Recompute the complete packet and save one deterministic report."""
import os,sys,subprocess,json
from pathlib import Path
os.environ.update(OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
folder=Path(__file__).resolve().parent
result={}
for name in ('growth','stress','conformal','winding','records','embedding','rate','quantum'):
    result[name]=json.loads(subprocess.check_output([sys.executable,str(folder/(name+'.py'))],cwd=folder))
    print(name,'passed',flush=True)
hist=result['growth']['histories']
assert len({v['1000']['tetra'] for v in hist.values()})==1
assert result['records']['bits']==hist['rotate']['1000']['ticks']==3698
assert result['growth']['diamonds']==504
assert abs(result['quantum']['matter'][-1]['conditional_phase']+.00042963033)<1e-9
assert abs(result['quantum']['tensor'][-1]['additive_linear_entropy'])<1e-10
assert 5.20e-6<result['quantum']['tensor'][-1]['shared_linear_entropy']<5.22e-6
(folder/'results.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
