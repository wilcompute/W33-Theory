"""Pilot score is locked independently of the held-out seeds."""
import argparse, json
import numpy as np
from compare import load,infer
def grouped(rows,s,a):
    return [r for r in rows if r['source']==s and r['bonus']==a]
def moments(q):
    m=infer(q)
    if m is None: return None
    v,c,t=m
    # Fixed primary loss: variance times CPU, summed over both late gaps.
    return v,c,t,np.diag(c)[-2:]*t
def report(q,s,a,stage):
    k=moments(q)
    print(stage,s,a,'nseed',len(q),'cycles',sum(x['cycles'] for x in q),
          'productive',sum(x['productive'] for x in q),end=' ')
    if k is None:print('undefined');return
    v,c,t,loss=k
    print('CPU',t,'last gaps',v[-1],'SE',np.sqrt(np.diag(c)[-2:]),'varCPU',loss,'sum',sum(loss))
    C=c[-2:,-2:]+c[-4:-2,-4:-2]-c[-2:,-4:-2]-c[-4:-2,-2:]
    print(' last minus preceding',v[-1]-v[-2],'SE',np.sqrt(np.diag(C)))
    if len(q)>=3:
        loo=[infer(q[:j]+q[j+1:]) for j in range(len(q))]
        if all(x is not None for x in loo):
            out=np.array([x[0][-1] for x in loo]);print(' seed jackknife SE',out.std(axis=0)*np.sqrt(len(q)-1))
    return k
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['pilot','exact','holdout'])
    p.add_argument('file');p.add_argument('--selection',default='selection.json')
    x=p.parse_args();d=load(x.file)
    if x.mode=='pilot':
        selected={}
        for s in ['straight','bend']:
            ranks=[]
            for a in [0,1,2]:
                out=report(grouped(d,s,a),s,a,'pilot')
                if a and out is not None:ranks.append((sum(out[-1]),a))
            assert ranks
            selected[s]=min(ranks)[1]
        with open(x.selection,'w') as f:json.dump(selected,f);f.write('\n')
        print('candidate holdout profile',selected)
    else:
        for s in ['straight','bend']:
            vals={}
            for a in sorted(set(q['bonus'] for q in d)):
                q=grouped(d,s,a)
                if q:vals[a]=report(q,s,a,x.mode)
            if x.mode=='holdout':
                a,b=vals.values()
                print(s,'variance precision per CPU ratios',a[-1]/b[-1],'joint score ratio',sum(a[-1])/sum(b[-1]))
