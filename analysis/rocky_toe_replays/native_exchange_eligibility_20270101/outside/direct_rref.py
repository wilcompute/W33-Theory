"""Independent full W(7,3) rank-0..4 isotropic RREF enumeration and causal census."""
import itertools as it
import json
from collections import Counter
from pathlib import Path
import numpy as np
from causal_pascal import all_isotropic,two_memory,two_bidirectional,causal_rows

def rank_batch(M):
    M=M.copy()%3
    nr,nc=M.shape[1:]
    r=np.zeros(len(M),dtype=np.int64)
    index=np.arange(len(M))
    for j in range(nc):
        c=(M[:,:,j]!=0)&(np.arange(nr)[None,:]>=r[:,None])
        valid=np.any(c,axis=1);ids=index[valid];p=np.argmax(c[valid],axis=1);rk=r[valid]
        if len(ids):
            temp=M[ids,rk,:].copy();M[ids,rk,:]=M[ids,p,:];M[ids,p,:]=temp
            M[ids,rk,:]=(M[ids,rk,:]*M[ids,rk,j][:,None])%3 # inverse in F3
            fac=M[ids,:,j].copy();fac[np.arange(len(ids)),rk]=0
            M[ids]=(M[ids]-fac[:,:,None]*M[ids,rk,None,:])%3
            r[valid]+=1
    return r

def row_choices(piv,i):
    js=[j for j in range(piv[i]+1,8)if j not in piv]
    a=np.zeros((3**len(js),8),dtype=np.int8);a[:,piv[i]]=1
    if js:a[:,js]=np.array(list(it.product(range(3),repeat=len(js))),dtype=np.int8)
    return a

def bases(piv):
    k=len(piv)
    if k==0:
        yield np.zeros((1,0,8),dtype=np.int8);return
    old=row_choices(piv,0)[:,None,:]
    for i in range(1,k):
        new=row_choices(piv,i)
        out=[]
        block=max(1,200000//len(new))
        Jnew=new.copy();Jnew[:,::2]=new[:,1::2];Jnew[:,1::2]=-new[:,::2]
        for start in range(0,len(old),block):
            part=old[start:start+block];checks=(part@Jnew.T)%3
            a,b=np.nonzero(np.all(checks==0,axis=1))
            if len(a):out.append(np.concatenate([part[a],new[b,None,:]],axis=1))
        old=np.concatenate(out,axis=0)if out else np.empty((0,i+1,8),dtype=np.int8)
    for start in range(0,len(old),30000):yield old[start:start+30000]

def main():
    counts=[];hist=Counter();back=Counter();r0=0
    for k in range(5):
        count=0;good=0;reverse_good=0
        for piv in it.combinations(range(8),k):
            for A in bases(piv):
                count+=len(A)
                if k==0:
                    good+=1;reverse_good+=1;hist[0,0]+=1;back[0,0]+=1;continue
                past=rank_batch(A[:,:,:4]);future=rank_batch(A[:,:,4:])
                rb2=rank_batch(A[:,:,6:]);ra1other=rank_batch(A[:,:,2:])
                forward=(future==rb2)&(ra1other==k)
                rb1=rank_batch(A[:,:,2:4]);ra2other=rank_batch(A[:,:,[0,1,2,3,6,7]])
                rev=(past==rb1)&(ra2other==k)
                good+=int(forward.sum());reverse_good+=int((forward&rev).sum())
                M=A[forward,:,:4]
                J=M.copy();J[:,:,::2]=M[:,:,1::2];J[:,:,1::2]=-M[:,:,::2]
                erank=rank_batch(M@J.transpose(0,2,1));assert not np.any(erank%2)
                e=erank//2;c=past[forward]+future[forward]-k-erank
                for E,C in zip(e,c):hist[int(E),int(C)]+=1
                for E,C in zip(e[rev[forward]],c[rev[forward]]):back[int(E),int(C)]+=1
        assert count==all_isotropic(3,2,k)
        assert good==causal_rows(3,2)[2][k]
        counts.append(dict(rank=k,all_isotropic=count,forward_causal=good,both_orders_causal=reverse_good))
        print(counts[-1],flush=True)
    assert hist==Counter({(x['e'],x['c']):x['supports']for x in two_memory(3)})
    assert back==Counter({(x['e'],x['c']):x['supports']for x in two_bidirectional(3)})
    rows=lambda C:[dict(e=e,c=c,supports=v)for (e,c),v in sorted(C.items())]
    out=dict(total_isotropic=sum(x['all_isotropic']for x in counts),by_rank=counts,
             forward_memory=rows(hist),both_orders_memory=rows(back))
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':main()
