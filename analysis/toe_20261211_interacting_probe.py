"""Actual quartic Spin(10) cluster with one dynamical fermionic probe.
Charge-sector exact diagonalization; not a full Spin10-invariant slab."""
import numpy as np
from itertools import combinations,product
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh
from fractions import Fraction as F
import json

def run():
    I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
    def kron(ls):
        a=np.array([[1]])
        for x in ls:a=np.kron(a,x)
        return a
    G=[kron([Z]*i+[p]+[I]*(4-i)) for i in range(5) for p in (X,Y)];C=np.eye(32,dtype=complex)
    for g in G[1::2]:C=C@g
    idx=[k for k in range(32) if k.bit_count()%2==0];M=np.array([(C@g)[np.ix_(idx,idx)] for g in G])
    # Cartan weights doubled and spin-z doubled, including test mode 32 of same charge as mode0.
    weights=np.array([[1-2*((k>>(4-a))&1) for a in range(5)]+[s] for s in (1,-1) for k in idx],int)
    weights=np.vstack([weights,weights[0]])
    # Verify weight conservation of every quartic scattering coefficient.
    pairs=[(i,16+j) for i,j in product(range(16),repeat=2)]
    A=M.reshape(10,256);Kpair=A.conj().T@A
    pw=np.array([weights[i]+weights[j] for i,j in pairs])
    for i,j in np.argwhere(Kpair):assert np.array_equal(pw[i],pw[j])
    pair_terms={}
    for q,(i,j) in enumerate(pairs):
        if np.any(A[:,q]):pair_terms[(i,j)]=[(a,z) for a,z in enumerate(A[:,q]) if z]
    def basis(n):
        target=(n-4)*weights[0];out=[]
        # use tuple sums, actual complete conserved charge sector
        for occ in combinations(range(33),n):
            if all(sum(weights[i,j] for i in occ)==target[j] for j in range(6)):out.append(occ)
        return out
    U=12000;mu=36083/4
    def ham(n):
        bs=basis(n);ix={v:i for i,v in enumerate(bs)};row=[];col=[];val=[];ys={};r=[];c=[];v=[]
        for j,occ in enumerate(bs):
            nc=n-int(32 in occ);row.append(j);col.append(j);val.append(U*(nc-4)**2+mu*(nc-4))
            for a,b in combinations(range(n),2):
                for k,z in pair_terms.get((occ[a],occ[b]),[]):
                    rem=tuple(x for l,x in enumerate(occ) if l not in (a,b));key=(k,rem)
                    r.append(ys.setdefault(key,len(ys)));c.append(j);v.append((-1)**(a+b-1)*z)
        B=coo_matrix((v,(r,c)),shape=(len(ys),len(bs))).tocsr();H=diags(val)-B.conj().T@B
        r=[];c=[];v=[]
        for j,occ in enumerate(bs):
            if (0 in occ)==(32 in occ):continue
            new=tuple(sorted(set(occ)^set((0,32))));r.append(ix[new]);c.append(j);v.append((-1)**sum(0<x<32 for x in occ))
        T=coo_matrix((v,(r,c)),shape=H.shape).tocsr()
        assert (T-T.T).nnz==0
        return bs,H,T
    b4,H4,T4=ham(4);b5,H5,T5=ham(5)
    def low(H):
        ev,V=eigh(H.toarray(),subset_by_index=[0,1]);return ev,V[:,0]
    e4,v4=low(H4);e5,v5=low(H5)
    assert np.allclose([e4[0],e5[0]],[-48,-48],atol=1e-8)
    # Exact second-order response from one addition/removal pole.
    a4=T4@v4;a5=T5@v5;dm=F(12013,4);dp=7*dm
    assert abs(np.vdot(a4,a4).real-1/8)<1e-9 and abs(np.vdot(a5,a5).real-7/8)<1e-9
    assert np.linalg.norm((H4+48*diags(np.ones(len(b4))))@a4-float(dm)*a4)<1e-7
    assert np.linalg.norm((H5+48*diags(np.ones(len(b5))))@a5-float(dp)*a5)<1e-7
    # fourth-order Rayleigh-Schrodinger coefficient via reduced resolvent.
    def fourth(H,T,v,a,delta):
        h=H.toarray()+48*np.eye(len(v));ev,V=eigh(h);w=T@a;w-=v*np.vdot(v,w)
        q=V[:,ev>1e-6].conj().T@w
        return float(-np.sum(abs(q)**2/ev[ev>1e-6])/delta**2+(np.vdot(a,a).real**2)/delta**3)
    c4=fourth(H4,T4,v4,a4,float(dm));c5=fourth(H5,T5,v5,a5,float(dp))
    # Exact reduced-resolvent certificate using the prior polynomial spectrum.
    from math import gcd
    from functools import reduce
    import sympy as sp
    keep=[j for j,b in enumerate(b4) if 32 not in b];A=H4[keep][:,keep].toarray()+48*np.eye(len(keep))
    assert not np.any(A.imag) and np.array_equal(A.real,np.round(A.real))
    A=np.array(A.real,dtype=np.int64).astype(object)
    lam=[20,24,28,36,48];e=np.zeros(len(keep),dtype=object);e[int(np.argmax(abs(v4[keep])))]=1
    for z in lam:e=A@e-z*e
    e=e//reduce(gcd,[abs(int(x)) for x in e]);assert np.any(e) and not np.any(A@e)
    norm=int(e@e);n0=np.array([int(0 in b4[j]) for j in keep],dtype=object);w=(8*n0-1)*e
    assert e@w==0 and w@w==7*norm
    m=[];u=w.copy()
    for j in range(5):m.append(int(w@u));u=A@u
    q=w.copy()
    for z in lam:q=A@q-z*q
    assert not np.any(q)
    spectral=sp.Matrix([[z**j for z in lam] for j in range(5)]).inv()*sp.Matrix(m)
    wt=[F(x)/(64*norm) for x in spectral];assert all(x>=0 for x in wt) and sum(wt)==F(7,64)
    S=sum(x/z for x,z in zip(wt,lam));c4q=-S/dm**2+F(1,64)/dm**3;c5q=-S/dp**2+F(49,64)/dp**3
    assert abs(float(c4q)-c4)<1e-20 and abs(float(c5q)-c5)<1e-20
    exact=dict(primitive_ground_norm=norm,excited_gaps=lam,spectral_weights=[str(x) for x in wt],reduced_resolvent=str(S),fourth_coefficients=[str(c4q),str(c5q)],splitting_coefficient=str(c5q-c4q))
    rows=[]
    for t in (1,4,10,20,40):
        a,x=low(H4+t*T4);b,y=low(H5+t*T5)
        # <N=5|probe creation|N=4> quasiparticle residue
        ix={s:i for i,s in enumerate(b5)};z=sum(y[ix[s+(32,)]].conjugate()*x[j] for j,s in enumerate(b4) if 32 not in s)
        rows.append(dict(hopping=t,E4=float(a[0]),E5=float(b[0]),probe_addition_gap=float(b[0]-a[0]),fourth_order_prediction=(c5-c4)*t**4,probe_residue=float(abs(z)**2),cluster_gap4=float(a[1]-a[0]),cluster_gap5=float(b[1]-b[0])))
    return dict(charge_sector_dimensions=[len(b4),len(b5)],zero_hopping_gap=[float(e4[1]-e4[0]),float(e5[1]-e5[0])],common_second_order=str(-F(1,8)/dm),fourth_coefficients=[c4,c5],exact_fourth_order=exact,scan=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))
