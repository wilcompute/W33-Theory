"""Operator scaling on actual extension pencils, distinct from matter HYM."""
from pathlib import Path
import json
import numpy as np
from toe_20261211_tianyau_exact_cyclotomic_yoneda import pencils,K

def run():
    def metrics(T):
        return [np.moveaxis(T,i,0).reshape(n,-1)@np.moveaxis(T,i,0).reshape(n,-1).conj().T for i,n in enumerate(T.shape)]
    def convert(x):return complex(K.to_sympy(x).evalf(20))
    result={}
    for key,V in pencils.items():
        W=np.vectorize(convert)(V)
        W/=np.linalg.norm(W)
        row={}
        for reduced in (False,True):
            T=W.copy()
            L=[]
            for i,G in enumerate(metrics(W)):
                w,U=np.linalg.eigh(G)
                F=U[:,w>1e-11].conj().T if reduced else np.eye(len(w))
                L.append(F)
                T=np.moveaxis(np.tensordot(F,T,axes=(1,i)),0,i)
            logs=[]
            for step in range(1001):
                G=metrics(T)
                err=sum(np.linalg.norm(g-np.eye(len(g))/len(g))**2 for g in G)
                if step in [0,1,10,100,1000] or err<1e-18:
                    logs.append([step,err,[float(np.linalg.cond(a)) for a in L]])
                if err<1e-18 or min(np.linalg.eigvalsh(g).min() for g in G)<1e-14:break
                i=step%3
                w,U=np.linalg.eigh(G[i])
                F=(U/np.sqrt(w*len(w)))@U.conj().T
                L[i]=F@L[i]
                T=np.moveaxis(np.tensordot(F,T,axes=(1,i)),0,i)
            row[str(reduced)]=dict(shape=T.shape,log=logs,grams=[np.linalg.eigvalsh(g).tolist() for g in metrics(T)],
                 maps=[a.tolist() for a in L],tensor=T.tolist())
        result[str(key)]=row
        print(key,T.shape,logs[-1],flush=True)
    return result
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),default=lambda z:[z.real,z.imag],indent=2)+'\n')
