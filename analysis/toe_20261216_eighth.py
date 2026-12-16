"""Unit-harmonic polarized response through degree eight on all regular charges."""
import json,ctypes,subprocess,tempfile
from pathlib import Path
import numpy as np
from toe_20261215_all_matching_signs import graph,read,original
P=Path(__file__).parent
def potentials(E,m):
    G=[{a+b-i for j,(a,b) in enumerate(E) if i in (a,b) and j not in m} for i in range(80)]
    low={v for i in m for v in E[i]}
    shores={frozenset([i]) for i in range(80)}
    for _ in range(3):
        shores|={t|{b} for t in shores for i in t for b in G[i]}
    def cut(t):return sum(len(G[i]-t) for i in t)
    small=[t for t in shores if cut(t)<=5]
    candidates=[{i:1 for i in t} for t in shores if cut(t)<=8]
    for t in small:
        for u in small:
            if cut(t)+cut(u)>8:continue
            for s in [1,-1]:
                candidates.append({i:int(i in t)+s*int(i in u) for i in t|u})
    out=set()
    for q in candidates:
        if not any(x and v not in low for v,x in q.items()):continue
        a=tuple(sorted((i,x) for i,x in q.items() if x))
        if a[0][1]<0:a=tuple((i,-x) for i,x in a)
        out.add(a)
    return sorted(out),sorted(set(range(80))-low)
def compute(E,L0,m,fn):
    L=L0[~np.any(L0[:,m],axis=1)]
    G=np.ascontiguousarray(L.T@L,dtype=np.int32)
    kept=np.array([i+1 for i in range(160) if i not in m],np.int32)
    pot,V=potentials(E,m)
    A=np.zeros((9,74,74));hist=[0]*9
    for a in pot:
        q=dict(a);word=[]
        for j in kept:
            v,w=E[j-1];k=q.get(v,0)-q.get(w,0)
            word.extend([int(j if k>0 else -j)]*abs(k))
        n=len(word)
        assert 4<=n<=8
        hist[n]+=1
        out=np.zeros(9)
        fn(G,np.array(word,np.int32),n,kept,out)
        z=np.array([q.get(v,0) for v in V])
        A+=out[:,None,None]*np.outer(z,z)
    Q=np.linalg.qr(np.vstack([np.eye(73),-np.ones(73)]))[0]
    spec={}
    for n in range(4,9):
        y=np.linalg.eigvalsh(Q.T@A[n]@Q)
        spec[n]=[float(y[0]),float(y[-1]),int(sum(y< -1e-10*max(abs(y))))]
    if m==[59,93,139]:
        ds=[]
        for r in read('sixth_continuum_K1')['edges']:
            a,b=E[r['edge']]
            if a in V and b in V:
                i=V.index(a);j=V.index(b)
                ds.append(abs(A[6,i,i]+A[6,j,j]-2*A[6,i,j]-r['dimensionless']))
        print('sixth validation',max(ds),flush=True)
        assert len(ds)==139 and max(ds)<1e-16
    print(m,hist,spec,flush=True)
    return dict(marks=m,vertices=V,words_by_net_size=hist,spectral_extremes_and_negative_counts=spec,
                sparse_upper={n:[[int(i),int(j),float(A[n,i,j])] for i,j in zip(*np.nonzero(np.triu(A[n])))] for n in range(4,9)})
if __name__=='__main__':
    E,_,_,_=graph()
    L=original(E)
    with tempfile.TemporaryDirectory() as t:
        lib=Path(t)/'e.so'
        subprocess.run(['g++','-O3','-fPIC','-shared',str(P/'toe_20261216_eighth.cpp'),'-o',str(lib)],check=True)
        fn=ctypes.CDLL(str(lib)).sumwords
        p=np.ctypeslib.ndpointer(dtype=np.int32,flags='C_CONTIGUOUS')
        fn.argtypes=[p,p,ctypes.c_int,p,np.ctypeslib.ndpointer(dtype=np.float64)]
        fn.restype=None
        from concurrent.futures import ThreadPoolExecutor
        marks=[r['deleted'] for r in read('matching_law')['orbits']]
        with ThreadPoolExecutor(max_workers=3) as pool:
            rows=list(pool.map(lambda m:compute(E,L,m,fn),marks))
    (P/'toe_20261216_eighth_results.json').write_text(json.dumps(dict(cutoff=1,rows=rows),separators=(',',':'))+'\n')
