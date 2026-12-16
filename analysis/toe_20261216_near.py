"""Dedicated adjacent-sector replay, extending the harmonic cutoff separately."""
import numpy as np,tempfile,subprocess,sys,json
from toe_20261216_eighth import graph,P
from itertools import combinations
def run(K):
    E,M,adj,L=graph()
    V=[i for i in range(80) if len(adj[i])==4]
    N=[{i for i,j in a} for a in adj]
    S={frozenset([a,b]) for a,b in E if a in V and b in V}
    for _ in range(2):S|={s|{a} for s in S for v in s for a in N[v] if sum(len(N[w]-(s|{a})) for w in s|{a})<=8}
    S=sorted(sorted(s) for s in S)
    inp=[K,len(S),*np.ravel(E),*(L.T@L).ravel()]
    for s in S:inp.extend([len(s),*s])
    source=(P/'toe_20261216_multi.cpp').read_text().replace('MAXK=6','MAXK=28').replace('parts[97]','parts[401]').replace('parts[48','parts[200').replace('h.size()>=5','h.size()>=3').replace('if(j<n){','if(j<n){if(n==4 && j){f[v[j]]=f[v[0]];values(j+1);return;}').replace('-8*K/3','-K').replace('a<=8*K/3','a<=K').replace('p=4;p<=8;p++)for(auto &r','p=8;p<=8;p++)for(auto &r')
    assert 4<=K<=28
    with tempfile.TemporaryDirectory() as t:
        open(t+'/near.cpp','w').write(source)
        subprocess.run(['g++','-std=c++17','-fopenmp','-O3',t+'/near.cpp','-o',t+'/near'],check=True)
        raw=subprocess.run([t+'/near'],input=' '.join(map(str,inp)),stdout=subprocess.PIPE,text=True,check=True)
    A=np.fromstring(raw.stdout,sep=' ').reshape(K,80,80).cumsum(0)
    rows=[(e,A[:,i,j].tolist()) for e,(i,j) in enumerate(E) if i in V and j in V]
    X=np.load(P/'toe_20261216_multi_59_93_139.npz')['A'][:,4]
    delta=max(abs(y[k]-X[k,V.index(E[e][0]),V.index(E[e][1])]) for e,y in rows for k in range(4))
    assert delta<1e-19
    print(K,delta,min(t[-1] for e,t in rows),max(t[-1] for e,t in rows))
    return dict(K=K,rows=rows)
if __name__=='__main__':
    (P/'toe_20261216_near_results.json').write_text(json.dumps(run(int(sys.argv[1])),separators=(',',':'))+'\n')
