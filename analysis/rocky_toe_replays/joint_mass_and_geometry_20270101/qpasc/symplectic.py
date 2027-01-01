"""Primitive central Gaussian-Pascal chain and W(3,q) polar incidence selection."""
import numpy as np
from pathlib import Path
from collections import Counter
from itertools import combinations
from qpasc import spaces
from parent import calc as gauge_parent
import json
from fractions import Fraction
def calc(p):
    S=spaces(p)
    points=[m for k,m in S if k==1];lines=[m for k,m in S if k==2]
    def v(i):return np.array([i//p**j%p for j in range(4)])
    def iso(m):
        ids=[i for i in range(1,p**4) if (m>>i)&1]
        a=v(ids[0]);b=next(v(i) for i in ids if all(not np.array_equal(v(i),k*a%p) for k in range(p)))
        return int(a[:2]@b[2:]-a[2:]@b[:2])%p==0
    j=np.array([iso(m) for m in lines])
    F=np.array([[int(m&l==m) for l in lines] for m in points],dtype=int)
    n=len(points);k=len(lines)
    Gram=(p*p+p)*np.eye(n)+np.ones((n,n))
    assert np.array_equal(F@F.T,Gram)
    assert j.sum()==n and (~j).sum()==k-n
    X=np.eye(k)-F.T@np.linalg.solve(Gram,F)
    assert np.max(abs(X@X-X))<1e-11
    Xii=X[np.ix_(j,j)]; Xnn=X[np.ix_(~j,~j)]
    ei=np.linalg.eigvalsh(Xii);en=np.linalg.eigvalsh(Xnn)
    def census(ev):
        return {str(f):n for f,n in sorted(Counter(Fraction(float(x)).limit_denominator(100000) for x in ev).items())}
    si=census(ei);sn=census(en)
    c=Fraction(p+1,p*p+p+1);d=Fraction(2,p+1)
    assert si[str(1-c)]==1
    # Full central complementary representation: nonisotropic restriction has exact 15-dimensional (q3) defect.
    # normalized invariant central contrast
    y=j.astype(float);z=X@y;z/=np.linalg.norm(z)
    res=np.linalg.norm(X@(j*z)-(1-float(c))*z);assert res<1e-11
    # Symplectic-invariant positive penalty can make unique selected primitive direction, using actual projected incidence.
    # P_K(D_iso - s I)P_K squared; unique zero because s distinct from 0,1,1-d except p2? p2 s=4/7,1-d=1/3.
    K=np.linalg.svd(F,full_matrices=True)[2][n:].T
    vals=np.linalg.eigvalsh(K.T@(j[:,None]*K))
    vals_count=census(vals)
    assert vals_count[str(1-c)]==1
    diff=min(abs(float(s)-(1-float(c))) for s in map(Fraction,vals_count) if s!=1-c)
    # Actual positive symplectic parent plus polar selection. K kills both U and U^T.
    raw, H=gauge_parent(p,True); assert raw==S
    li=[i for i,(k,_) in enumerate(S) if k==2]; N=len(S)
    U=np.zeros((N,N))
    for a,(ka,ma) in enumerate(S):
        for b,(kb,mb) in enumerate(S):
            if kb==ka+1 and ma&mb==ma:U[b,a]=1
    selector=np.zeros((N,N))
    T=X@(j[:,None]*X)-(1-float(c))*X
    selector[np.ix_(li,li)]=T@T
    assert np.linalg.norm(selector@U-U@selector)<1e-8
    assert np.linalg.norm(selector@H-H@selector)<1e-8
    _,W=np.linalg.eigh(H+selector)
    eigen=np.linalg.eigvalsh(H+selector)
    assert np.max(abs(eigen[:9]))<1e-9 and eigen[9]>0
    V=W[:,:9].T@U@W[:,:9]
    from qpasc import gaps,blocks
    evD=np.sort(np.linalg.svd(np.eye(9)+V,compute_uv=False))
    model=np.sort(np.concatenate([gaps(ws) for ws in blocks(p)]))
    delta=float(np.max(abs(evD-model)));assert delta<1e-9
    # Co-moving symplectic frame maps selected eigenspace isometrically.
    ids={m:i for i,(_,m) in enumerate(S)}; transports=[]
    for a,c0 in ((1,0),(1,1)):
        remap=[]
        for l in range(p**4):
            i,jj,kk,l0=[l//p**r%p for r in range(4)]
            remap.append(i+p*jj+p*p*((kk+a*i)%p)+p**3*((l0+c0*jj)%p))
        perm=[]
        for _,m in S:
            t=0
            while m:
                low=m&-m;t|=1<<remap[low.bit_length()-1];m-=low
            perm.append(ids[t])
        move=np.zeros_like(W[:,:9]);move[perm,:]=W[:,:9]
        # bare overlap across local fiber bases
        bare=move.T@W[:,:9]
        got=np.linalg.eigvalsh((bare+bare.T)/2)
        r=Fraction(p-1,p*(p+1)) if c0==0 else Fraction(-1,p*p)
        assert np.max(abs(got-np.array([float(r)]*3+[1.]*6)))<1e-9
        assert np.max(abs(bare-bare.T))<1e-9
        transports.append(dict(rank_difference=1+c0,scalar=str(r),multiplicities=[3,6],cotransport_error=float(np.max(abs(move.T@move-np.eye(9))))))
    return dict(transports=transports,symplectic_parent_nullity=9,positive_parent_gap=float(eigen[9]),mass_block_residual=delta,q=p,points=n,lines=k,isotropic_lines=int(j.sum()),nonisotropic_lines=int((~j).sum()),primitive_dimension=k-n,isotropic_compression=si,nonisotropic_compression=sn,central_projected_polar_spectrum=vals_count,isolated_contrast_eigenvalue=str(1-c),squared_selector_gap=diff**2,contrast_residual=res)
def main():
    ans=[calc(p) for p in (2,3,5)]
    print(json.dumps(ans,indent=2))
    Path(__file__).with_suffix('.json').write_text(json.dumps(ans,indent=2)+'\n')
if __name__=='__main__':main()
