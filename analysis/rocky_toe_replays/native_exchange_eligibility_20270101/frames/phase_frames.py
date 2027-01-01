"""All compact cubic link phases in eight orbitals; exact native phase susceptibility."""
import itertools as it,json,math
from fractions import Fraction as F
from pathlib import Path
from functools import reduce
import numpy as np
from scipy.linalg import expm
from cayley_u1 import matrices

def phase_lattice(L):
    sites=list(it.product(range(L),repeat=3));idx={x:i for i,x in enumerate(sites)}
    assert L%14==0
    colors=lambda x:sum(a*b for a,b in zip(x,(1,2,3)))%7
    # Actual edge variables are assigned independently (random control).
    rng=np.random.default_rng(721+L)
    V=np.ones((len(sites),8),complex)/np.sqrt(8)
    edge={}
    for x in sites:
        if sum(x)%2:continue
        V[idx[x]]=np.eye(8)[colors(x)]
    for x in sites:
        if not sum(x)%2:continue
        neigh=[]
        for d,s in it.product(range(3),(-1,1)):
            a=list(x);a[d]=(a[d]+s)%L;a=tuple(a)
            c=colors(a);neigh.append(c)
            phase=float(rng.uniform(-np.pi,np.pi));edge[a,x]=np.exp(1j*phase)
            V[idx[x],c]=np.exp(1j*phase)/np.sqrt(8)
        assert len(set(neigh))==6
    assert np.max(np.abs(np.linalg.norm(V,axis=1)-1))<1e-12
    maxr=0
    for (a,b),z in edge.items():
        maxr=max(maxr,abs(np.vdot(V[idx[a]],V[idx[b]])*np.sqrt(8)-z))
    assert maxr<1e-12
    def phase(a,b):
        if (a,b)in edge:return edge[a,b]
        return edge[b,a].conjugate()
    maxp=0;n=0
    for x in sites:
        for i,j in it.combinations(range(3),2):
            a=list(x);a[i]=(a[i]+1)%L;a=tuple(a)
            b=list(a);b[j]=(b[j]+1)%L;b=tuple(b)
            c=list(x);c[j]=(c[j]+1)%L;c=tuple(c)
            p=[x,a,b,c,x]
            target=math.prod(phase(u,v)for u,v in zip(p,p[1:]))
            actual=math.prod(np.vdot(V[idx[u]],V[idx[v]])*np.sqrt(8)for u,v in zip(p,p[1:]))
            maxp=max(maxp,abs(target-actual));n+=1
    assert maxp<1e-12
    return {'L':L,'sites':len(sites),'independent_links':len(edge),'plaquettes':n,'link_residual':float(maxr),'flux_residual':float(maxp),'orbitals':8}

def reduce_col(B):
    for c in B.T:
        if np.any(c):
            g=reduce(math.gcd,map(int,c))
            v=c//g
            return v
    raise ValueError('rank zero')

def ground_blocks():
    _,H,num,Q16,_=matrices()
    H=H.real.astype(np.int64);Q16=Q16.real.astype(np.int64)
    allrows=[];dynamic=[]
    for q in (3,4,5):
        ids=np.flatnonzero(num==q);h=H[np.ix_(ids,ids)];n=len(ids);I=np.eye(n,dtype=np.int64)
        evs=sorted(set(np.round(np.linalg.eigvalsh(h)).astype(int)))
        assert evs[0]==-24
        P={}
        for e in evs:
            a=I.copy();d=1
            for i in evs:
                if i!=e:a=a@(h-i*I);d*=e-i
            P[e]=(a,d)
        G=P[-24][0]
        occ=Q16[np.ix_(ids,ids)]
        B=[]
        for O in (16*I-occ,occ):
            M=O@G
            if np.any(M):B.append(reduce_col(M))
        B=np.array(B).T
        assert np.array_equal(h@B,-24*B)
        norms=np.diag(B.T@B);assert np.array_equal(B.T@B,np.diag(norms))
        N=np.array([[(s>>(7-i))&1 for s in ids]for i in range(8)],dtype=np.int64)
        # integer centered generators (8Ni-q) and exact rational spectral projection.
        W=np.array([(8*N[i,:,None]-q)*B for i in range(8)])
        for X in W: assert not np.any(B.T@X)
        row={'charge':q,'ground_dimension':B.shape[1],'ground_norms':list(map(int,norms)),
             'berry_occupation':str(F(q,8)),'energy_shells':[]}
        inertia=F(0);total_metric=F(0);count=0
        for e in evs[1:]:
            Pn,den=P[e]
            diag=None
            for i,j in it.product(range(8),repeat=2):
                A=W[i].T@Pn@W[j]
                for k,l in it.product(range(B.shape[1]),repeat=2):
                    count+=1
                    if k!=l:assert A[k,l]==0;continue
                    c=F(int(A[k,k]),int(den*64*norms[k]))
                    if diag is None:diag=c
                    assert c==(diag if i==j else -diag/7)
            row['energy_shells'].append({'gap':int(e+24),'diagonal':str(diag),'off_diagonal':str(-diag/7)})
            inertia+=2*diag/F(e+24);total_metric+=diag
        row['metric_diagonal']=str(total_metric);row['induced_inertia_diagonal']=str(inertia);row['checks']=count
        # 6x6 angular torus after holding 2 references fixed: mass matrix m*(8I-J)/7.
        # inverse has local diagonal term and one positive star-charge square.
        row['inertia_inverse_prefactor']=str(F(7,8)/inertia)
        row['berry_winding_phase_turns']=str(-F(q,8))
        allrows.append(row)
        # Actual rotating frame dynamics for individual physical chart phase.
        # q4 uses BOTH ground vectors, removes common dynamic and Berry phases.
        v=B/np.sqrt(norms)
        for T in (4,16,64):
            U=expm(-1j*(T*(h+24*I)+2*np.pi*np.diag(N[0])))@v
            overlap=v.T@U
            target=np.exp(-2j*np.pi*q/8)*np.eye(B.shape[1])
            dynamic.append({'charge':q,'duration':T,'return_probability':float(np.trace(overlap.conj().T@overlap).real/B.shape[1]),'phase_error':float(np.max(np.abs(overlap-target)))})
    assert allrows[0]['induced_inertia_diagonal']==allrows[-1]['induced_inertia_diagonal']
    return allrows,dynamic

def main():
    rows,dyn=ground_blocks()
    out={'lattices':[phase_lattice(L)for L in (14,28,42)],'phase_response':rows,'rotating_frame_controls':dyn,
         'orbital_color':'(x+2y+3z) mod 7 on even sublattice','amplitude':'1/sqrt(8)',
         'six_angle_inverse_kinetic':'(7/(8m))*(I+J/2)'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('PASS',out['lattices'],rows)
if __name__=='__main__':main()
