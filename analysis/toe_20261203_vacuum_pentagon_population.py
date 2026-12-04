"""Matched population pilot, spin2/J1/lambda64."""
import json,math,itertools as it
from pathlib import Path
import numpy as np
from toe_20261203_adaptive_monad_photon import kernel,run_mc
from toe_20261203_wilson_flip_sum_dynamics import lattice
ROOT=Path(__file__).resolve().parents[1]
def run():
    out=[]
    for L,M,ng,rs in [(4,256,180,(0,1,2)),(6,64,120,(0,2,3))]:
        es,c,G=lattice(L);K=kernel(L,'fourier',.22);P=np.zeros((len(es),K.shape[0]))
        for j,p in enumerate(es):P[j,p]=[1,1,-1,-1]
        kv=P@K;selfs=.5*np.sum(P*kv,axis=1);rows=[]
        for r in rs:
            runs=[]
            for seed in (101,202,303):
                E,C,ess,u,x=run_mc(es,c,K,kv,selfs,L,seed,M,ng,r)
                q=np.zeros(L**3,int)
                if r:q[0]=1;q[r*L*L]=-1
                assert np.all(x@G.T==q) and np.all(x[:,0::3].sum(axis=1)==r)
                runs.append(dict(energy=float(E),corr=C.tolist(),ess=float(ess),unique=float(u)))
            row=dict(r=r,runs=runs)
            if r:
                diff=np.array([z['energy'] for z in runs])-np.array([z['energy'] for z in rows[0]['runs']])
                row.update(delta=float(diff.mean()),seed_se=float(diff.std(ddof=1)/math.sqrt(len(diff))))
            rows.append(row);print(L,M,r,row.get('delta'),row.get('seed_se'),flush=True)
            out1=out+[dict(L=L,M=M,ng=ng,rows=rows)]
            (ROOT/'data/toe_20261203_vacuum_pentagon_population.json').write_text(json.dumps(out1,indent=2)+'\n')
        out.append(dict(L=L,M=M,ng=ng,rows=rows))
    return out
if __name__=='__main__':run()
