"""Full native and selected marked matrices through degree eight at multiple cutoffs."""
from toe_20261216_eighth import graph,original,P,read
from itertools import combinations
import subprocess,tempfile,numpy as np,gzip,json,sys
def compute(m,K,exe):
    E=graph()[0];L=original(E);L=L[~np.any(L[:,m],axis=1)]
    N=[{a+b-i for j,(a,b) in enumerate(E) if i in (a,b) and j not in m} for i in range(80)]
    V=[i for i in range(80) if len(N[i])==4]
    S={frozenset([i]) for i in range(80)}
    for _ in range(3):S|={s|{a} for s in S for v in s for a in N[v]}
    cut=lambda s:sum(len(N[v]-s) for v in s)
    small=[s for s in S if cut(s)<=5]
    S|={a|b for a,b in combinations(small,2) if cut(a)+cut(b)<=8}
    S=sorted(sorted(s) for s in S if cut(s)<=8 and set(V)&s)
    assert max(map(len,S))<=4
    inp=[K,len(S),*np.ravel(E),*(L.T@L).ravel()]
    for s in S:inp.extend([len(s),*s])
    run=subprocess.run([exe],input=' '.join(map(str,inp)),stdout=subprocess.PIPE,text=True,check=True)
    A=np.fromstring(run.stdout,sep=' ').reshape(K,5,80,80).cumsum(0)[:,:,V,:][:,:,:,V]
    old=next(r for r in json.loads(gzip.decompress((P/'toe_20261216_eighth_results.json.gz').read_bytes()))['rows'] if r['marks']==m)
    assert old['vertices']==V
    B=np.zeros_like(A[0])
    for p,t in old['sparse_upper'].items():
        for i,j,z in t:B[int(p)-4,i,j]=B[int(p)-4,j,i]=z
    print(m,len(S),'unit differences',np.max(abs(A[0]-B),axis=(1,2)),flush=True)
    assert np.max(abs(A[0]-B))<1e-16
    Q=np.linalg.qr(np.vstack([np.eye(73),-np.ones(73)]))[0]
    for k,X in enumerate(A):
        print(k+1,[(float(y.min()),int(sum(y< -1e-15))) for y in np.linalg.eigvalsh(Q.T@X@Q)],flush=True)
    return V,A
if __name__=='__main__':
    tag=sys.argv[1];m=list(map(int,tag.split('_')))
    with tempfile.TemporaryDirectory() as t:
        exe=t+'/multi'
        subprocess.run(['g++','-std=c++17','-O3','-fopenmp',str(P/'toe_20261216_multi.cpp'),'-o',exe],check=True)
        V,A=compute(m,int(sys.argv[2]),exe)
        np.savez_compressed(P/('toe_20261216_multi_'+tag+'.npz'),V=V,A=A)
