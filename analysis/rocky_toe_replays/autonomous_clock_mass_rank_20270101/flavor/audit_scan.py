"""Replay entire finite modular census by deterministic shards, compare parsed certificate rows."""
from pathlib import Path
import os,sys,subprocess,json
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
ROOT=Path(__file__).resolve().parent
def key(x):
    return (x['prime'],x['support'],x['seed'],tuple(x.get('coeff',[])))
def run(mode,prime,i,shards):
    proc=subprocess.run([sys.executable,'scan_cli.py',mode,'--prime',str(prime),'--shard',str(i),'--shards',str(shards)],cwd=ROOT,env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONUTF8='1'),capture_output=True,encoding='utf-8',check=True)
    return [json.loads(line)for line in proc.stdout.splitlines()if line.strip()]
def main():
    out={}
    for mode,primes in [('full',[101]),('family',[7,101,1009]),('tune',[7,11])]:
        expected=json.loads((ROOT/(mode+'_scan.json')).read_text());refs={key(x):x for x in expected}
        tasks=[(mode,p,i,4)for p in primes for i in range(4)]
        with ThreadPoolExecutor(max_workers=4) as pool:
            rows=sum(list(pool.map(lambda args:run(*args),tasks)),[])
        d={key(x):x for x in rows}
        assert refs.keys()==d.keys(),(mode,len(refs),len(d),list(refs.keys()-d.keys())[:3],list(d.keys()-refs.keys())[:3])
        mismatch=[i for i in refs if d[i]!=refs[i]]
        assert not mismatch,(mode,len(mismatch),mismatch[:5])
        counts=Counter()
        for x in rows:
            r=x.get('rr') or {}
            if 'rank'in r:
                if mode=='full':assert x['source']['dim']==0
                counts[str(r['rank'])+','+str(r['Ud_rank'])]+=1
            else:counts['unavailable']+=1
        out[mode]=dict(cases=len(rows),joint_counts=dict(sorted(counts.items())))
        print('PASS',mode,out[mode],flush=True,file=sys.stderr)
    assert out['full']['joint_counts'].get('0,0',0)==0
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
