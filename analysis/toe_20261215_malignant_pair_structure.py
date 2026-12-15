"""Classify earlier 333000 bad pairs by temporal location and observed history."""
import numpy as np,itertools as it,json
from collections import Counter
from toe_20261215_double_round_recovery import input_data,faults
def main():
 A,C=input_data();local=C[:16];H=np.tile(local,(2,1));records=[faults(A,h)[0] for h in local]*2
 dec=[]
 for b in range(4):
    q={(0,)*4:np.zeros(20,int)}
    for i in range(5*b,5*b+5):
        for x,z in it.product(range(3),repeat=2):
            if not(x or z):continue
            e=(-x*A[:,i]).copy();e[i]+=z;e%=3;s=tuple(local[4*b:4*b+4]@e%3);q[s]=e
    assert len(q)==41;dec.append(q)
 def correct(s):
    vals=[d.get(tuple(s[4*b:4*b+4])) for b,d in enumerate(dec)]
    return None if any(e is None for e in vals) else sum(vals)%3
 patterns=[]
 for k,r in enumerate(records):
    row=[]
    for (e,m),n in r.items():
        e=np.asarray(e);s=np.zeros(32,int);s[k]=m;s[k+1:]=H[k+1:]@e%3;row.append((e,s,n))
    patterns.append(row)
 bad=Counter();badByRecord=Counter();badByPair=Counter();representative=None
 for i,j in it.combinations(range(32),2):
    ei,si,wi=map(np.array,zip(*patterns[i]));ej,sj,wj=map(np.array,zip(*patterns[j]))
    S=(si[:,None,:]+sj[None,:,:])%3;ok=np.all(S[:,:,:16]==S[:,:,16:],axis=2)
    for a,b in zip(*np.nonzero(ok)):
        s=S[a,b,:16];z=correct(s)
        if z is None:continue
        e=(ei[a]+ej[b]-z)%3;c=correct(local@e%3)
        if c is not None and not np.any((e-c)%3):continue
        n=int(wi[a]*wj[b]);zero=not np.any(s)
        bad[(i//16,j//16,i%16//4==j%16//4,zero)]+=n;badByRecord[tuple(s)]+=n;badByPair[(i,j)]+=n
        if zero and representative is None:representative={'checks':[i,j],'e1':ei[a].tolist(),'e2':ej[b].tolist(),'syndrome1':si[a].tolist(),'syndrome2':sj[b].tolist(),'residual':e.tolist(),'multiplicity':n}
 assert sum(bad.values())==333000
 return {'total_bad':sum(bad.values()),'zero_history_bad':badByRecord[(0,)*16],'nonzero_history_bad':sum(bad.values())-badByRecord[(0,)*16],'distinct_bad_history_count':len(badByRecord),'bad_classes':[{'rounds':[a,b],'same_block':c,'zero_record':d,'count':n} for (a,b,c,d),n in sorted(bad.items())],'bad_check_pairs':len(badByPair),'largest_bad_check_pairs':[{'checks':list(k),'count':v} for k,v in badByPair.most_common(10)],'zero_record_witness':representative,'scope':'Prior two-round recovery exact same distinct-check Pauli pair model.'}
if __name__=='__main__':print(json.dumps(main(),indent=2))
