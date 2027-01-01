"""Finite Gauss-constrained vacuum comparisons. Separate species copies."""
from pencil import *
from functools import lru_cache
# Oriented plaquette with half filling and staggered background.
bg=np.array([1,0,1,0])
@lru_cache(None)
def blocks(S2):
    states=[]
    for e in it.product(range(-S2,S2+1,2),repeat=4):
        occ=bg+(e-np.roll(e,1))//2
        if set(occ)<={0,1}:states.append((e,tuple(occ)))
    N=len(states)
    T=np.zeros((2,N,N));M=np.zeros((N,N));E=np.zeros_like(M)
    for k,(e,n0) in enumerate(states):
        E[k,k]=np.dot(e,e)/4
        M[k,k]=np.dot(1-2*bg,n0)
        for i in range(4):
            j=(i+1)%4
            if e[i]==S2 or n0[i] or not n0[j]:continue
            v=list(n0);v[i]=1;v[j]=0
            z=list(e);z[i]+=2
            h=states.index((tuple(z),tuple(v)))
            sign=(-1)**sum(n0[min(i,j)+1:max(i,j)])
            T[i%2,k,h]=T[i%2,h,k]=-sign*np.sqrt((S2-e[i])*(S2+e[i]+2))/(S2+1)
    assert np.linalg.norm(T[0]@T[1]-T[1]@T[0])>0
    return T,M,E
def score(a,b,S2,h,rule):
    T,M,E=blocks(S2)
    v={'equal':np.ones(3),'overlap':3*a*b,'norm':np.sqrt(1.5*(a*a+b*b))}[rule]
    m=np.concatenate([np.repeat(x[::4],d) for d,x in zip(dims,gaps(a,b))])
    H=m[:,None,None]*M
    # Include spin-dependent second-order stiffness as a separate control.
    k=6*h*h/(49*((S2+1)/2)**2)
    return float(np.mean([np.linalg.eigvalsh(H+k*E+h*(v[i]*T[0]+v[j]*T[1]))[:,0] for i,j in it.permutations(range(3),2)]))
if __name__=='__main__':
    models={'uniform':(n,n),'positive':coins(.5,0),'return':coins(1,0),'sea':coins(1,np.pi/6),'free':(np.eye(3)[0],np.eye(3)[1])}
    out=[]
    for S2,h,r in it.product([1,2,3],[.125,.5,1],['equal','overlap','norm']):
        vals={name:score(a,b,S2,h,r) for name,(a,b) in models.items()}
        out.append(dict(twice_spin=S2,size=len(blocks(S2)[1]),hop=h,rule=r,energy=vals,winner=min(vals,key=vals.get),reflected=min(list(vals)[:-1],key=vals.get)))
    for r in ['equal','overlap','norm']:print(r,[(v['winner'],v['reflected']) for v in out if v['rule']==r])
    (p/'links.json').write_text(json.dumps(out,indent=1)+'\n')
