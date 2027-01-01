"""Two spin-1/2 compact link records and a neutral relative lock. NumPy/SciPy."""
import itertools as it
import json
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh_tridiagonal

V=list(it.product(range(2),repeat=3))
edges=[(u,v) for u,v in it.combinations(range(8),2) if sum(a!=b for a,b in zip(V[u],V[v]))==1]
B=np.zeros((8,12),int)
for e,(u,v) in enumerate(edges):B[u,e]=1;B[v,e]=-1
C=[]
for fixed in range(3):
    a,b=[i for i in range(3) if i!=fixed]
    for bit in range(2):
        x=[0,0,0];x[fixed]=bit;p=[V.index(tuple(x))]
        for ax in [a,b,a,b]:x[ax]^=1;p.append(V.index(tuple(x)))
        row=np.zeros(12,int)
        for u,v in zip(p[:-1],p[1:]):
            e=edges.index(tuple(sorted((u,v))));row[e]=1 if u<v else -1
        C.append(row)
C=np.array(C);assert not np.any(B@C.T)
tree=[];seen={0}
while len(seen)<8:
    for i,(u,v) in enumerate(edges):
        if (u in seen)^(v in seen):tree.append(i);seen.update([u,v]);break
chord=[i for i in range(12) if i not in tree]
Binv=np.rint(np.linalg.inv(B[1:,tree])).astype(int)
def physical(mobile,defects):
    E=np.zeros((3**5,12),int);E[:,chord]=list(it.product(range(-1,2),repeat=5))
    out=[]
    for x in range(8 if mobile else 1):
        q=np.eye(8,dtype=int)[0]-np.eye(8,dtype=int)[x]
        a=E.copy();a[:,tree]=(q[1:]-a[:,chord]@B[1:,chord].T)@Binv.T
        for e in a[np.max(abs(a),axis=1)<=1]:
            assert np.array_equal(B@e,q)
            # -1,0,1 triplet; code2 = singlet electric0
            opts=[(0,2) if j==0 and defects else (int(j),) for j in e]
            out.extend((x,v) for v in it.product(*opts))
    return out
def model(mobile,defects):
    st=physical(mobile,defects);ix={s:i for i,s in enumerate(st)};n=len(st)
    el=np.array([e for x,e in st]);Em=np.where(el==2,0,el)
    S=np.sum(el==2,axis=1);Ex=np.sum(Em**2,axis=1)/2
    D=diags(Ex);N=diags(S)
    rr=[];cc=[]
    for i,(x,e) in enumerate(st):
        for c in C:
            if any(e[j]==2 for j in np.nonzero(c)[0]):continue
            dest=tuple(np.array(e)+c)
            # Avoid interpreting triplet +1 shifted to2 as a singlet.
            if any(abs(dest[j])>1 for j in np.nonzero(c)[0]):continue
            k=ix[(x,dest)];rr.append(k);cc.append(i)
    T=coo_matrix((-np.ones(len(rr))/2,(rr,cc)),shape=(n,n)).tocsr();Mag=T+T.T
    rr=[];cc=[]
    if mobile:
        for i,(x,e) in enumerate(st):
            for j,(u,v) in enumerate(edges):
                if x!=u or e[j] not in (-1,0):continue
                dest=list(e);dest[j]+=1;k=ix[(v,tuple(dest))];rr.append(k);cc.append(i)
    T=coo_matrix((-np.ones(len(rr)),(rr,cc)),shape=(n,n)).tocsr();Hop=T+T.T
    rr=[];cc=[];rprobe=[];cprobe=[]
    if defects:
        for i,(x,e) in enumerate(st):
            for j in range(12):
                if e[j]!=0:continue
                dest=list(e);dest[j]=2;k=ix[(x,tuple(dest))];rr.append(k);cc.append(i)
                if j==0:rprobe.append(k);cprobe.append(i)
    T=coo_matrix((np.ones(len(rr)),(rr,cc)),shape=(n,n)).tocsr();R=T+T.T
    T=coo_matrix((np.ones(len(rprobe)),(rprobe,cprobe)),shape=(n,n)).tocsr();RP=T+T.T
    return st,Em,S,D,N,Mag,Hop,R,RP
def ground(H):
    val,vec=eigsh(H,k=1,which='SA',v0=np.linspace(1.,2.,H.shape[0]),tol=1e-10)
    p=vec[:,0]
    if p.sum()<0:p=-p
    return val[0],p
def moments(H,E0,p,b,Omega,k=80):
    b=b-p*(p@b);norm=float(b@b)
    if norm<1e-14:return dict(var=norm,mean=0.,relative_var=0.,low_fraction=0.,krylov_steps=0)
    v=b/np.sqrt(norm);z=H@v-E0*v
    m1=float(v@z);m2=float(z@z)
    # Fully reorthogonalized Lanczos quadrature, a spectral diagnostic not rigorous lower bound.
    Q=[];d=[];e=[];old=np.zeros_like(v);beta=0.
    for j in range(k):
        Q.append(v.copy());w=H@v-E0*v-beta*old;a=float(v@w);d.append(a);w-=a*v
        for q in Q:w-=q*(q@w)
        for q in Q:w-=q*(q@w)
        beta=float(np.linalg.norm(w))
        if beta<1e-11 or j==k-1:break
        e.append(beta);old=v;v=w/beta
    om,U=eigh_tridiagonal(np.array(d),np.array(e));prob=U[0]**2
    return dict(var=norm,mean=m1,relative_var=m2/m1**2-1,low_fraction=float(prob[om<Omega].sum()),krylov_steps=len(d))
def calc(mobile):
    st,E,S,D,N,Mag,Hop,R,RP=model(mobile,True);n=len(st)
    phys0=np.where(S==0)[0]
    U=1.;K=2.;t=.6 if mobile else 0.
    Hg=U*D+K*Mag+t*Hop
    H0=Hg[np.ix_(phys0,phys0)];En,u=ground(H0)
    eprobe=E@(C[0]/2)
    f0=moments(H0,En,u,eprobe[phys0]*u,2.)
    # Explicit finite defect comparison of each one-singlet sector with
    # its corresponding submatrix of the all-triplet Hamiltonian.
    ix={s:i for i,s in enumerate(st)}
    egaps=[];err=0.
    for l in range(12):
        ids=np.array([i for i,(x,e) in enumerate(st) if S[i]==1 and e[l]==2])
        im=np.array([ix[(st[i][0],tuple(0 if q==2 else q for q in st[i][1]))] for i in ids])
        dif=Hg[np.ix_(ids,ids)]-Hg[np.ix_(im,im)]
        if dif.nnz:err=max(err,float(np.max(abs(dif.data))))
        ed,_=ground(Hg[np.ix_(ids,ids)])
        egaps.append(float(ed-En))
    assert err<1e-12 and min(egaps)>-1e-9
    # J=10 exact lock, compare no-defect embedded ground and relative probe spectrum.
    p=np.zeros(n);p[phys0]=u
    rel=RP@p
    rows=[dict(J=10.,lam=0.,ground=float(En),mean_defect=0.,electric=f0,relative=moments(Hg+10*N,En,p,rel,2.),relative_bound=None)]
    # R=S1z-S2z maps triplet0 to singlet. Relative anti-Hermitian A=[P_s,R].
    P0=diags(np.array([e[0]==2 for x,e in st],float));A=P0@RP-RP@P0
    # Add genuine local mixing; no longer an exact conserved sector.
    # For mobile case use one point to limit memory; neutral tests several J.
    for J,lam in ([(10.,-.4)] if mobile else [(4.,-.4),(10.,-.4),(20.,-.4)]):
        H=Hg+J*N+lam*R;ev,p=ground(H)
        ee=moments(H,ev,p,eprobe*p,2.)
        rel=moments(H,ev,p,RP@p,2.)
        Bcomm=(Hg+lam*R)@A-A@(Hg+lam*R)
        # Local commutator expectation bound on low relative spectral weight.
        # ||P_Ω Rψ|| ≤ (Ω||Aψ||+||Bψ||)/J for excitation window excluding ground.
        bvec=Bcomm@p
        bound=(2*np.linalg.norm(A@p)+np.linalg.norm(bvec))**2/J**2
        if rel['var']>0:assert rel['var']*rel['low_fraction']<=bound+1e-8
        # total reciprocal link current follows [Hg,E], mix/lock commute with E.
        b=eprobe*p;cur=(H@b-eprobe*(H@p))
        comp=(Hg@b-eprobe*(Hg@p))
        cres=float(np.linalg.norm(cur-comp))
        assert cres<1e-10
        row=dict(J=J,lam=lam,ground=float(ev),mean_defect=float(S@(p*p)),electric=ee,relative=rel,relative_bound=float(bound),current_residual=cres)
        if not mobile:
            # global spinflip+swap: triplet +- exchanged, singlet unchanged;
            # E odd, R even. Exact symmetry with neutral Gauss.
            perm=np.array([ix[(x,tuple(-q if q!=2 else 2 for q in e))] for x,e in st])
            assert np.linalg.norm(p[perm]-p)<1e-8
            b=eprobe*p;a=RP@p-p*(p@(RP@p))
            for k in range(4):
                assert abs(b@a)<1e-8
                a=H@a-ev*a
            row['parity_residual']=float(np.linalg.norm(p[perm]-p))
        rows.append(row)
    return dict(mobile=mobile,dimension=n,triplet_dimension=len(phys0),single_defect_compression_residual=err,single_defect_bare_gaps=egaps,runs=rows)
if __name__=='__main__':
    result=dict(status='PASS',neutral=calc(False),mobile=calc(True))
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
