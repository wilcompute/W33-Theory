"""Exact modular bracket ideal of physical Whitney local energy constraints."""
from pathlib import Path
from fractions import Fraction as F
from refinement_memory import tetdata,meshdata,invmod,rankmod,mod
import itertools as it
import numpy as np,json

def lie_rank(gens,P,commutator_ideal):
    # Echelon row witnesses over F_P. Store original (not reduced)
    # independent Hamiltonian matrices to generate the invariant span.
    n=gens[0].shape[0];rows={};basis=[];rounds=[]
    def add(A):
        v=A.ravel().copy()%P
        for j in sorted(rows):
            if v[j]:v=(v-v[j]*rows[j])%P
        idx=np.flatnonzero(v)
        if len(idx):
            j=int(idx[0]);rows[j]=v*pow(int(v[j]),-1,P)%P;basis.append(A%P);return True
        return False
    if commutator_ideal:
        for a,b in it.combinations(gens,2):add((a@b-b@a)%P)
    else:
        for a in gens:add(a)
    i=0;rounds.append(len(basis));target=n*(n+1)//2
    while i<len(basis) and len(basis)<target:
        end=len(basis)
        while i<end and len(basis)<target:
            A=basis[i];i+=1
            for G in gens:
                add((G@A-A@G)%P)
                if len(basis)==target:break
        rounds.append(len(basis))
    return len(basis),rounds

def case(v,T,parents,tag):
    M,K,R,G,B,P,mf,kf,rf=meshdata(v,T,parents)
    E=sorted({e for t in T for e in it.combinations(t,2)})
    def mm(*xs):
        a=xs[0]
        for x in xs[1:]:a=(a@x)%P
        return a
    BP=(B-mm(G,invmod(mm(G.T,M,G),P),G.T,M,B))%P
    V=np.hstack((R,BP));m=mm(V.T,M,V);Mi=invmod(m,P);N=len(m)
    k=mm(V.T,K,V)
    gens=[];sumk=np.zeros_like(m);summ=sumk.copy()
    for t in T:
        ed,me,ke=tetdata(v,t)
        ids=[E.index(e)for e in ed]
        Q=V[ids,:]
        locM=mm(Q.T,np.array([[mod(x,P)for x in row]for row in me],np.int64),Q)
        locK=mm(Q.T,np.array([[mod(x,P)for x in row]for row in ke],np.int64),Q)
        summ=(summ+locM)%P;sumk=(sumk+locK)%P
        vel_energy=mm(Mi,locM,Mi)
        # Flow X_i=(dq/dt,dp/dt) for canonical local H_i.
        z=np.zeros_like(m)
        gens.append(np.block([[z,vel_energy],[-locK,z]])%P)
    assert np.array_equal(summ,m) and np.array_equal(sumk,k)
    J=np.block([[np.zeros_like(m),np.eye(N,dtype=np.int64)],[-np.eye(N,dtype=np.int64),np.zeros_like(m)]])
    for x in gens:assert not ((x.T@J+J@x)%P).any()
    nonzero=sum(bool(((a@b-b@a)%P).any())for a,b in it.combinations(gens,2))
    dim,r=lie_rank(gens,P,False);ideal,ir=lie_rank(gens,P,True)
    expected=N*(2*N+1)
    assert dim==ideal==expected,(tag,dim,ideal,expected)
    return dict(tag=tag,vertices=len(v),tetrahedra=len(T),physical_q=N,independent_clock_constraints=len(T),nonzero_initial_bracket_pairs=nonzero,full_symplectic_lie_dim=expected,generated_rank=dim,generated_growth=r,commutator_ideal_rank=ideal,ideal_growth=ir,prime=P)

def main():
    base=[[F(0),F(0),F(0)],[F(1),F(0),F(0)],[F(0),F(1),F(0)],[F(0),F(0),F(1)]]
    orig=[tuple(i for i in range(4)if i!=j)+(4,)for j in range(4)]
    rows=[]
    for pt,tag in [([F(1,4)]*3,'centroid'),([F(1,10),F(1,5),F(3,10)],'offcenter'),([F(1,7),F(2,7),F(3,7)],'asymmetric')]:
        rows.append(case(base+[pt],orig,{(0,4)},tag));print(rows[-1],flush=True)
    # next nested insertion, same physical outer tetrahedron
    v=base+[[F(1,10),F(1,5),F(3,10)]]
    t=orig[0];T=orig[1:];w=[F(x,11)for x in (1,2,3,5)]
    v.append([sum(a*v[j][i]for a,j in zip(w,t))for i in range(3)])
    T+= [tuple(sorted(tuple(a for a in t if a!=b)+(5,)))for b in t]
    rows.append(case(v,T,{(0,4),(min(t),5)},'two nested insertions'));print(rows[-1],flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='Actual physical Maxwell Whitney positive local energy pieces. Modular full rank proves real symplectic Lie/derived ideal rank. Independent clocks P_i+H_i with time independent H_i and no compensating shift/geometry fields cannot form a first-class algebra; not a theorem for general discrete gravity.',cases=rows),indent=2)+'\n')
if __name__=='__main__':main()
