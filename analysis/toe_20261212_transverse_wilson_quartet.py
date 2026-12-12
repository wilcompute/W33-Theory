"""Interacting two-transverse-cell Wilson comparator (four flavors, 16 modes).
Not full Spin10 or 3+1D. The k=0 target factors at zero twist."""
import json
from itertools import combinations,combinations_with_replacement,product
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
def make(F,diff,g,mirrors):
    L=len(F);occ=[[sum(1<<i for i in a) for a in combinations(range(L),k)] for k in range(L+1)]
    bs=[]
    for n in range(L+1):
        ns=[n+x for x in diff]
        if min(ns)<0 or max(ns)>L:continue
        bs.extend(sum(v<<(L*f) for f,v in enumerate(a)) for a in product(*(occ[k] for k in ns)))
    ix={m:i for i,m in enumerate(bs)};rr=[];cc=[];vv=[]
    edges=[(i,j,F[i,j]) for i,j in combinations(range(L),2) if abs(F[i,j])>1e-15]
    for j,m in enumerate(bs):
        diag=0.
        for f in range(4):
            for i in range(L):
                if m>>(L*f+i)&1:diag+=F[i,i]
            for i,k,t in edges:
                a=1<<(L*f+i);b=1<<(L*f+k)
                if bool(m&a)!=bool(m&b):
                    lo,hi=sorted((a,b));sg=(-1)**((m&(hi-2*lo)).bit_count())
                    rr.append(ix[m^a^b]);cc.append(j);vv.append(t*sg)
        for i in mirrors:
            inds=[L*f+i for f in range(4)];mask=sum(1<<k for k in inds)
            n=(m&mask).bit_count();diag+=g*[4/7,1,8/7,1,4/7][n]
            if n in (0,4):
                y=m;sg=1
                for k in (inds if n else inds[::-1]):
                    sg*=(-1)**((y&((1<<k)-1)).bit_count());y^=1<<k
                rr.append(ix[y]);cc.append(j);vv.append(-g*4/7*sg)
        rr.append(j);cc.append(j);vv.append(diag)
    H=coo_matrix((vv,(rr,cc)),shape=(len(bs),len(bs))).tocsr()
    assert (H-H.T).nnz==0
    return H,bs,ix

def low(H,k=1):
    if H.shape[0]<=max(64,k+1):
        e,u=np.linalg.eigh(H.toarray());return e[:k],u[:,:k]
    e,u=eigsh(H,k=k,which='SA',tol=1e-11,v0=np.random.default_rng(92).normal(size=H.shape[0]))
    i=np.argsort(e);assert np.max(np.linalg.norm(H@u[:,i]-u[:,i]*e[i],axis=0))<1e-7
    return e[i],u[:,i]

def scan(F,g,mirrors,ops):
    L=len(F);H,bs,_=make(F,(0,0,0,0),g,mirrors);e,u=low(H,2);E=e[0]
    comp=[]
    for c in combinations_with_replacement(range(L+1),3):
        if not any(c):continue
        G,_,_=make(F,(0,)+c,g,mirrors)
        if G.shape[0]:comp.append(float(low(G)[0][0]))
    gap=float(min(e[1],*comp)-E)
    assert gap>1e-8,(F,g,gap)
    H1,_,ix=make(F,(1,0,0,0),g,mirrors);v,w=low(H1, min(12,H1.shape[0]))
    weights={}
    for label,vec in ops.items():
        p=np.zeros(H1.shape[0])
        for j,m in enumerate(bs):
            for site,a in enumerate(vec):
                if a and not m>>site&1:p[ix[m|1<<site]]+=a*u[j,0]*(-1)**((m&((1<<site)-1)).bit_count())
        z=abs(w.T@p)**2
        weights[label]=dict(lowest_pole=float(z[abs(v-v[0])<1e-8].sum()),total_addition=float(p@p),
            first_12_weights=z.tolist())
    return dict(global_gap=gap,addition_gap=float(v[0]-E),addition_energies=(v-E).tolist(),weights=weights,ground_sector_dimension=len(bs))
def run():
    s=2**-.5;rows=[]
    # zero twist: eliminate exactly free T0 momentum before ED, keep Tpi,M0,M1.
    F=np.array([[0,2*s,-2*s],[2*s,0,0],[-2*s,0,0]])
    for g in (.25,1.,4.):
        r=scan(F,g,[1,2],dict(target_pi=[1,0,0],mirror_zero=[0,s,s],mirror_pi=[0,s,-s]))
        rows.append(dict(twist=0.,quartet_scale=g,exact_target_zero_modes=4,**r))
    # twisted momenta theta and pi+theta; full target and mirror real-space basis
    U=np.array([[s,s],[s,-s]])
    for theta,g in product((.01,.05,.2,.5),(1.,4.)):
        ss=np.sin(theta);cc=np.cos(theta)
        A=U@np.diag([ss,-ss])@U.T;B=U@np.diag([1-cc,1+cc])@U.T
        F=np.block([[A,B],[B,-A]])
        r=scan(F,g,[2,3],dict(target_zero=[s,s,0,0],target_pi=[s,-s,0,0],mirror_zero=[0,0,s,s],mirror_pi=[0,0,s,-s]))
        rows.append(dict(twist=theta,quartet_scale=g,exact_target_zero_modes=0,**r))
    return dict(rows=rows,scope='two transverse sites, two Wilson components and four flavor copies; local genuine quartets; twist resolves derivative, Wilson mass present; finite 1D comparator, not 3+1D or full Spin10')
if __name__=='__main__':print(json.dumps(run(),indent=2))
