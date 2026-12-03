"""Reproduce regenerative flux benchmark or recompute summaries."""
import argparse
import concurrent.futures
import json
import math
import pathlib
import random
import statistics
import subprocess
from collections import defaultdict

HERE=pathlib.Path(__file__).parent
STEPS=400_000
SEEDS=(117,709,337,1501,4519,2191,611,203)
METHODS=("single","anchor16","anchor64")
SIZES=(2,4,5)

def data(job,sampler):
    L,method,seed=job
    r=json.loads(subprocess.check_output(["node",str(HERE/"regen_flux.js"),sampler,str(L),str(STEPS),str(seed),method]))
    rows=r['cycles']
    assert r['seedIndex']==seed
    assert sum(row[0] for row in rows)==r['last']-r['hit']
    for a,*counts in rows:
        assert a >= 1 and sum(counts) < a # Last state is at the root.
    sums=[sum(x[j] for x in rows) for j in range(4)]
    gram=[[sum(x[i]*x[j] for x in rows) for j in range(4)] for i in range(4)]
    reward=[x for x in rows if sum(x[1:])]
    return {**{k:r[k] for k in ('L','method','nmax','steps','lambda','roundtrips','hit','last')},'seed':seed,
            'cycles':len(rows),'productive':len(reward),'longest':max((x[0] for x in rows),default=0),
            'sum':sums,'gram':gram,'top':sorted(reward, key=lambda x:sum(x[1:]),reverse=True)[:10],
            'cpu':sum(r['burnCPU'].values())*1e-6,'previous':r['ans'][-1]['logR']}

def measure(ds):
    N=sum(d['cycles'] for d in ds)
    R=[sum(d['sum'][j] for d in ds) for j in range(4)]
    productive=sum(d['productive'] for d in ds)
    sec=sum(d['cpu'] for d in ds)
    n=ds[0]['nmax']; l=ds[0]['lambda']
    out=[]
    for w in (1,2):
        j=w+1
        if not (R[1] and R[j] and N>1):
            out.append(None)
            continue
        # a_i = r_i,w / sum(r_w) - r_i,0 / sum(r_0), mean exactly zero.
        S=[[sum(d['gram'][a][b] for d in ds) for b in range(4)] for a in range(4)]
        ss=S[j][j]/R[j]**2 + S[1][1]/R[1]**2 - 2*S[1][j]/(R[j]*R[1])
        se=math.sqrt(max(0,ss)*N/(N-1))
        point=math.log(R[j]/R[1])+n*math.log(l[w]/l[0])
        seeds=[math.log(d['sum'][j]/d['sum'][1])+n*math.log(l[w]/l[0])
               for d in ds if d['sum'][j] and d['sum'][1]]
        seedSE=statistics.stdev(seeds)/math.sqrt(len(seeds)) if len(seeds)==len(ds)>1 else float('nan')
        cost=se**2*sec
        out.append((point,se,seedSE,cost))
    return N,productive,sec,sum(d['roundtrips'] for d in ds),sum(d['longest'] for d in ds)/R[0],out

def ratio_interval(rows, baseline, w, seed=20261203):
    # Seed-level paired bootstrap, not a coverage theorem; preserve the
    # timing and full-cycle moment records within each independent history.
    aa={d['seed']:d for d in rows}; bb={d['seed']:d for d in baseline}
    ids=sorted(aa.keys()&bb.keys())
    if len(ids)<5:
        return None
    rng=random.Random(seed)
    out=[]
    for _ in range(4096):
        ks=rng.choices(ids,k=len(ids))
        r=measure([aa[k] for k in ks])[-1][w]
        b=measure([bb[k] for k in ks])[-1][w]
        if r and b and r[-1]>0:
            out.append(b[-1]/r[-1])
    out.sort()
    if len(out)<4000:
        return None
    return (out[math.floor(.025*len(out))],out[math.floor(.975*len(out))])

def summary(ds):
    groups=defaultdict(list)
    for d in ds: groups[(d['L'],d['method'])].append(d)
    for (L,method), rows in sorted(groups.items()):
        N,P,T,C,Q,out=measure(rows)
        base=measure(groups[(L,'single')])[-1] if (L,'single') in groups else [None,None]
        print(f"L{L} {method:8}: {N:5d} cycles ({P:5d} productive); {T:7.3f} CPU-s; {C/T:7.2f} tours/s; max-per-seed length share {Q:.3f}")
        for w,(record,ref) in enumerate(zip(out,base),1):
            if record is None: print(' w',w,'insufficient endpoint rewards');continue
            m,se,between,cost=record
            ci=ratio_interval(rows,groups[(L,'single')],w-1) if method!='single' and (L,'single') in groups else None
            print(f" w{w} logR={m:+.6f} SE={se:.4g} seedSE={between:.4g} Var*CPU={cost:.5g}"
                  + (f" factor={ref[-1]/cost:.3g}" if ref and cost else "")
                  + (f" bootstrap=[{ci[0]:.3g},{ci[1]:.3g}]" if ci else ""))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--run',metavar='SAMPLER')
    p.add_argument('--workers',type=int,default=2)
    p.add_argument('--sizes',nargs='+',type=int,default=SIZES)
    p.add_argument('--records',default=str(HERE/'regen_runs.jsonl'))
    a=p.parse_args()
    if a.run:
        jobs=[(L,m,s) for L in a.sizes for s in SEEDS for m in METHODS]
        with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool, open(a.records,'w') as f:
            for d in pool.map(lambda x:data(x,a.run),jobs):
                f.write(json.dumps(d)+'\n');f.flush()
    summary([json.loads(line) for line in open(a.records)])
