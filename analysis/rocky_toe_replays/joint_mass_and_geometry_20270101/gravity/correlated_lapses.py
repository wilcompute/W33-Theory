"""Finite rank controls when one scalar lapse is interpolated to edges and faces."""
from dynamic_metric import mesh
import numpy as np
from itertools import combinations,product
from pathlib import Path
import json

def pivots(A,p):
    A=A.copy()%p; r=0; cols=[]; row=[]
    idx=np.arange(len(A))
    for c in range(A.shape[1]):
        t=np.flatnonzero(A[r:,c])
        if not len(t):continue
        j=t[0]+r; A[[j,r]]=A[[r,j]];idx[[j,r]]=idx[[r,j]]
        A[r]=(A[r]*pow(int(A[r,c]),-1,p))%p
        A[r+1:]=(A[r+1:]-A[r+1:,c,None]*A[r])%p
        cols.append(c);row.append(int(idx[r]));r+=1
        if r==len(A):break
    return row,cols

def inverse(A,p):
    r=len(A); A=np.hstack((A.copy()%p,np.eye(r,dtype=np.int64)))
    for c in range(r):
        j=c+np.flatnonzero(A[c:,c])[0];A[[j,c]]=A[[c,j]]
        A[c]=(A[c]*pow(int(A[c,c]),-1,p))%p
        z=A[:,c].copy();z[c]=0;A=(A-z[:,None]*A[c])%p
    return A[:,r:]

def run(L,d,p,stress_only=False):
    sites,pairs,D=mesh(L,d);D=D.toarray();F,E=D.shape;V=len(sites);r=(d-1)*(V-1)
    # interpolated N: edge endpoint sums, face corner sums (omit common factors 2,4).
    ne=np.zeros((V,E),np.int64); nf=np.zeros((V,F),np.int64)
    idx={x:i for i,x in enumerate(sites)}
    for x,n in idx.items():
        def plus(*inds):return idx[tuple((z+(j in inds))%L for j,z in enumerate(x))]
        for i in range(d):ne[n,d*n+i]+=1;ne[plus(i),d*n+i]+=1
        for k,(i,j) in enumerate(pairs):
            for m in [n,plus(i),plus(j),plus(i,j)]:nf[m,len(pairs)*n+k]+=1
    rows,cols=pivots(D.T,p); assert len(cols)==r
    U=D.T[:,cols]%p; LL=inverse(U[rows],p)
    gens=[]
    for i,j in combinations(range(V),2):
        P=(ne[i,:,None]*nf[j,None,:]-ne[j,:,None]*nf[i,None,:])*D.T
        A=LL@((D.T@P.T@U)[rows]%p)%p
        if A.any():gens.append(A)
    if stress_only:
        gram=U.T@U%p; ii,jj=np.triu_indices(r); basis={}
        def insert_stress(A):
            z=-(A.T@gram+gram@A)[ii,jj]%p
            for k,b in sorted(basis.items()):
                if z[k]:z=(z-z[k]*b)%p
            inds=np.flatnonzero(z)
            if len(inds):
                k=inds[0];basis[k]=z*pow(int(z[k]),-1,p)%p
        for a in gens:insert_stress(a)
        start=len(basis);target=d*(d+1)//2*V
        count=0
        for a,b in combinations(gens,2):
            insert_stress((a@b-b@a)%p);count+=1
            if len(basis)>target:break
        assert len(basis)>target
        return {'L':L,'d':d,'modulus':p,'active_rank':r,'initial_stress_rank':start,
                'rank_after_sampled_nested_shifts_lower_bound':len(basis),'local_metric_dimension':target,
                'sampled_brackets':count}
    # modular span, bracket against generators. Constructively full once dim=r².
    basis={}; raw=[]; fronts=[]
    def insert(A):
        vec=A.ravel().copy()%p
        for i,b in sorted(basis.items()):
            if vec[i]:vec=(vec-vec[i]*b)%p
        piv=np.flatnonzero(vec)
        if not len(piv):return False
        i=piv[0];vec=(vec*pow(int(vec[i]),-1,p))%p;basis[i]=vec
        raw.append(A.copy()%p);return True
    for a in gens:insert(a)
    init=len(raw)
    # original independent generators enough for repeated ad-span
    generators=raw.copy();depths=[init]; cursor=0
    # caps avoid attempting very large rank control
    while cursor<len(raw) and len(raw)<r*r:
        step=len(raw)
        while cursor<step and len(raw)<r*r:
            a=raw[cursor];cursor+=1
            for b in generators:
                insert((a@b-b@a)%p)
                if len(raw)==r*r:break
        depths.append(len(raw))
    # trace of A should vanish for correlated lapses? compute exact trace over full electric space.
    # It vanishes if sums of ne_i*nf_j symmetric under i,j; use raw initial modular values.
    traces=sorted(set(int(np.trace(a)%p) for a in gens))
    if traces==[0]:assert len(raw)<=r*r-1
    return {'L':L,'d':d,'modulus':p,'active_rank':r,'initial_independent_shift_rank':init,
            'generated_shift_rank':len(raw),'gl_rank':r*r,'sl_rank':r*r-1,'rank_by_closure_round':depths,
            'initial_modular_traces':traces,'positive_interpolation':'vertex averages'}
def main():
    out={'cases':[run(3,2,1009),run(3,2,1013),run(4,2,1009),run(4,2,1013)],'stress_rank_3d':[run(3,3,1009,True),run(3,3,1013,True)]}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out)
if __name__=='__main__':main()
