"""Locality refers only to one generator exchange on the completion graph."""
from marked_peres import extensions,reduce_rows,words
import numpy as np
from pathlib import Path
import json

def check(rep):
    P=words(2)
    seed=np.vstack([np.ones(12,int),np.repeat(P,rep,axis=0).T])
    C=extensions(seed)
    flag=np.array([not ((words(6)@a%3!=0).sum(1)==3).any() for a in C])
    W=np.array([[len(reduce_rows(np.vstack([a,b])))==7 for a in C] for b in C],int)
    J=np.ones((80,80),int)
    I=np.eye(80,dtype=int)
    assert (W.sum(1)==13).all() and np.array_equal(W@W@W,9*W+52*(W@W==0))
    diag=np.arange(80)
    same=(W@W>0)
    assert np.array_equal(W@W,9*I+4*same)
    g=int(flag.sum())
    a,b=[int(x) for x in (W[flag][:,flag].sum(1)[0],W[~flag][:,flag].sum(1)[0])]
    assert np.array_equal(W@flag.astype(int),np.where(flag,a,b))
    A=W[flag][:,flag]
    O=(A==1)|((A@A)==2)
    def cliques(s,k):
        if k==1:return len(s)
        return sum(cliques([j for j in s if j>i and O[i,j]],k-1) for i in s)
    spec,counts=np.unique(np.rint(np.linalg.eigvalsh(A)).astype(int),return_counts=True)
    poly=np.eye(g,dtype=np.int64)
    for ev in spec:
        poly=poly@(A-ev*np.eye(g,dtype=int))
    assert not poly.any()
    # The first m power traces determine the m multiplicities by Vandermonde.
    power=np.eye(g,dtype=int)
    for k in range(len(spec)):
        assert int(np.trace(power))==sum(int(n)*int(ev)**k for ev,n in zip(spec,counts))
        power=power@A
    return dict(g=g,a=a,b=b,detuning=13-b-a,omega2=b*(13-a),
                four_cliques=cliques(range(g),4) if g==24 else None,
                spectrum=dict(zip(map(int,spec),map(int,counts))))

if __name__=='__main__':
    rows=json.loads(Path(__file__).with_name('unmark.json').read_text())
    print(json.dumps([check(r['cols']) for r in rows if r['golay']]))
