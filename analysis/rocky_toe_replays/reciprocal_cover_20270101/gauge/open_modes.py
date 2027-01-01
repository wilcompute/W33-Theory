"""Open-box Hodge projection and explicit integer filling certificates."""
from pathlib import Path
from itertools import product
from collections import defaultdict
import math,json
import numpy as np
from heavy_matter import complex_box
HERE=Path(__file__).resolve().parent

def shift(x,a,s):
    y=list(x);y[a]+=s;return tuple(y)

def add(dict_,key,v):
    dict_[key]+=v
    if not dict_[key]:del dict_[key]

def current(w,D=4):
    x=(0,)*D;c=defaultdict(int)
    for a,s in w:
        y=shift(x,a,s);add(c,(x if s==1 else y,a),s);x=y
    return dict(c),x

def face_boundary(f):
    c=defaultdict(int)
    for (x,a,b),m in f.items():
        for e,sg in (((x,a),1),((shift(x,a,1),b),1),((shift(x,b,1),a),-1),((x,b),-1)):
            add(c,e,sg*m)
    return dict(c)

def fill(word,D=4):
    w=list(word);F=defaultdict(int);swaps=0
    # Bubble-sort axes while preserving order of same-axis signed moves.
    for i in range(len(w)):
        x=(0,)*D
        for j in range(len(w)-1):
            a,s=w[j];b,t=w[j+1]
            if a>b:
                y=x
                if s==-1:y=shift(y,a,-1)
                if t==-1:y=shift(y,b,-1)
                add(F,(y,b,a),-s*t)
                w[j],w[j+1]=w[j+1],w[j];swaps+=1
            x=shift(x,w[j][0],w[j][1])
    assert not current(w,D)[0] # sorted closed axis blocks backtrack
    assert face_boundary(F)==current(word,D)[0]
    area=sum(abs(v) for v in F.values())
    assert area<=swaps<=len(word)*(len(word)-1)//2
    return int(area),int(swaps)

def enumerate_closed(n,D=4):
    x=[0]*D;word=[]
    def rec(k):
        if k==n:
            if not any(x):yield tuple(word)
            return
        for a in range(D):
            for s in (-1,1):
                x[a]+=s
                if sum(abs(z)for z in x)<=n-k-1:
                    word.append((a,s));yield from rec(k+1);word.pop()
                x[a]-=s
    yield from rec(0)

def fillings():
    rows=[]
    for n in (2,4,6):
        count=mx=sw=nonzero=0
        for w in enumerate_closed(n):
            a,b=fill(w);count+=1;mx=max(mx,a);sw=max(sw,b);nonzero+=a>0
        rows.append(dict(length=n,count=count,nonzero_filling=nonzero,max_area=mx,max_swaps=sw,theorem_bound=n*(n-1)//2))
    # deterministic long balanced random words
    rng=np.random.default_rng(35)
    for n in (8,12,24,40):
        mx=sw=0
        for k in range(40):
            a=rng.integers(0,4,n//2);sg=rng.choice([-1,1],n//2)
            word=list(zip(a,sg))+list(zip(a,-sg))
            rng.shuffle(word)
            v,b=fill(word);mx=max(mx,v);sw=max(sw,b)
        rows.append(dict(length=n,sampled_words=40,max_area=mx,max_swaps=sw,theorem_bound=n*(n-1)//2))
    return rows

def fmode(L,m=1):
    i=np.arange(L)
    f=np.ones(L)/math.sqrt(L) if m==0 else math.sqrt(2/L)*np.cos(math.pi*m*(i+.5)/L)
    lam=4*math.sin(math.pi*m/(2*L))**2
    return f,lam

def test_modes(L,T):
    S=complex_box((L,L,L));vs,vi,es,ps,d0,d1=S[:6]
    B=complex_box((L,L,L,T));P=B[-2];pp={p:i for i,p in enumerate(ps)}
    f,lam=fmode(L);g=np.diff(f)/math.sqrt(lam)
    s=math.sqrt(3*lam)
    pols=[np.array([1,-1,0])/math.sqrt(2),np.array([1,1,-2])/math.sqrt(6)]
    bs=[]
    for v in pols:
        E=np.array([v[a]*g[x[a]]*math.prod(f[x[b]] for b in range(3) if b!=a) for x,a in es])
        assert abs(E@E-1)<1e-12
        assert np.linalg.norm(d0.T@E)<1e-12
        assert np.linalg.norm(d1.T@d1@E-s*s*E)<1e-11
        bs.append(d1@E/s)
    assert np.max(abs(np.array(bs)@np.array(bs).T-np.eye(2)))<1e-12
    rows=[]
    for m in range(T):
        eta,o2=fmode(T,m)
        fs=np.array([[b[pp[(x[:3],a,c)]]*eta[x[3]] if a<3 and c<3 else 0 for x,a,c in B[3]] for b in bs])
        assert np.max(abs(fs@fs.T-np.eye(2)))<1e-12
        proj=fs@P@P.T@fs.T
        pred=s*s/(s*s+o2)
        err=float(np.max(abs(proj-pred*np.eye(2))))
        assert err<1e-11
        rows.append(dict(spatial_nodes=L,time_nodes=T,temporal_mode=m,s=s,o2=o2,predicted=pred,projected=proj.tolist(),residual=err))
    return rows

def main():
    out=dict(fillings=fillings(),projection_tests=[r for L,T in ((2,3),(2,5),(3,3)) for r in test_modes(L,T)])
    (HERE/'open_modes.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('PASS',out['fillings'],'projector max',max(r['residual'] for r in out['projection_tests']))
if __name__=='__main__': main()
