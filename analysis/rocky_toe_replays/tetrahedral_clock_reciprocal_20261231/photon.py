import numpy as np
import scipy.sparse as sp
from scipy.linalg import expm,eigvalsh
from scipy.sparse.linalg import expm_multiply
import itertools,json
from pathlib import Path

def build(N,M,e=1.,K=.8):
    rows=list(itertools.product(range(-M,M+1),repeat=N))
    ix={r:i for i,r in enumerate(rows)}
    x=np.array(rows); h=[]
    for j in range(N):
        D=2*x[:,j]**2
        D=D.astype(float)
        D += x[:,j]**2 if j==0 else .5*(x[:,j]-x[:,j-1])**2
        D += x[:,j]**2 if j==N-1 else .5*(x[:,j]-x[:,j+1])**2
        u=[];v=[]
        for i,r in enumerate(rows):
            if r[j]<M:
                z=list(r);z[j]+=1;u.append(ix[tuple(z)]);v.append(i)
        S=sp.coo_matrix((np.ones(len(u)),(u,v)),shape=(len(rows),len(rows))).toarray()
        h.append(np.diag(e*D/2)-K*(S+S.T)/2)
    return h,ix,x

def run(N,T,M,dt,alpha,dense=True):
    H,ix,x=build(N,M)
    d=len(x);I=np.eye(d)
    U=[expm(-1j*dt*h) for h in H]
    A=[]
    for h in H:
        vals,V=np.linalg.eigh(h+.8*I)
        assert vals.min()>-1e-10
        A.append((V*(1+alpha*vals/(1+vals)))@V.T)
    legal=lambda c:all(c[j if j%2==0 else j+1]-c[j+1 if j%2==0 else j] in (0,1) for j in range(N-1))
    C=sorted([c for c in itertools.product(range(T+1),repeat=N) if legal(c)],key=lambda c:(sum(c),c))
    idx={c:i for i,c in enumerate(C)}; L=len(C);edges=[];V=[None]*L;V[0]=I
    err=0.; G=np.zeros((L,L));deg=np.zeros((L,N),int)
    for l,c in enumerate(C):
        assert V[l] is not None
        for i in range(N):
            cc=list(c);cc[i]+=1;cc=tuple(cc)
            if cc not in idx:continue
            r=idx[cc];w=U[i]@V[l]
            if V[r] is None: V[r]=w
            else:err=max(err,np.linalg.norm(w-V[r]))
            edges.append((l,r,i)); G[l,l]+=1;G[r,r]+=1;G[l,r]-=1;G[r,l]-=1
            deg[l,i]+=1;deg[r,i]+=1
    assert err<1e-10
    # Every legal forward square is between nonadjacent sites; every adjacent clock edge cannot be swapped.
    sq=0
    for l,c in enumerate(C):
        for i,j in itertools.combinations(range(N),2):
            ci=list(c);ci[i]+=1;cj=list(c);cj[j]+=1;cij=list(ci);cij[j]+=1
            if all(tuple(t) in idx for t in (ci,cj,cij)):
                assert abs(i-j)>1
                sq+=1
    P=I
    for r in range(T):
        for parity in (0,1):
            for i in range(parity,N,2):P=U[i]@P
    endpoint=np.linalg.norm(V[-1]-P);assert endpoint<1e-10
    forbidden=np.linalg.norm(U[0]@U[1]-U[1]@U[0])
    assert forbidden>1e-8
    blocks={}
    def add(l,r,a):blocks[l,r]=blocks.get((l,r),0)+a
    for l,r,i in edges:
        a=A[i];u=U[i]
        add(l,l,a);add(r,r,u@a@u.conj().T);add(r,l,-u@a);add(l,r,-a@u.conj().T)
    HH=sp.bmat([[sp.csr_matrix(blocks[l,r]) if (l,r) in blocks else None for r in range(L)] for l in range(L)],format='csr')
    ground=np.vstack(V)/np.sqrt(L)
    res=np.linalg.norm(HH@ground);assert res<1e-10
    gap0=eigvalsh(G)[1]
    aa=min(eigvalsh(a)[0] for a in A);bb=max(eigvalsh(a)[-1] for a in A)
    gap=None
    if dense:
        vals=eigvalsh(HH.toarray());assert np.max(np.abs(vals[:d]))<1e-9
        gap=vals[d];assert aa*gap0-1e-9<=gap<=bb*gap0+1e-9
        if not alpha:assert abs(gap-gap0)<1e-9
    # Clock-sensitive short-time jump, input clock zero, allowed initial i=0.
    l,r,i=next(e for e in edges if e[0]==0 and e[2]==0)
    vals,vec=np.linalg.eigh(A[i]);a,b=vals[0],vals[-1];Ccontrast=(b*b-a*a)/(b*b+a*a)
    psi=(vec[:,0]+vec[:,-1])/np.sqrt(2);target=U[i]@psi
    short=1e-4;probs=[];fid=None
    for state in [vec[:,0],vec[:,-1],psi]:
        start=np.zeros(L*d,complex);start[:d]=state
        got=expm_multiply(-1j*short*HH,start)[r*d:(r+1)*d]
        probs.append(float(np.vdot(got,got).real/short**2))
        if state is psi:fid=float(abs(np.vdot(target,got))**2/np.vdot(got,got).real)
    assert np.allclose(probs[:2],[a*a,b*b],rtol=1e-5)
    exactfid=(a+b)**2/(2*(a*a+b*b))
    assert abs(fid-exactfid)<1e-7
    return dict(N=N,T=T,M=M,dt=dt,alpha=alpha,clock_vertices=L,edges=len(edges),legal_squares=sq,
        gauge_dim=d,flat_residual=err,endpoint_residual=endpoint,forbidden_adjacent_commutator=forbidden,
        kernel_residual=res,clock_gap=gap0,actual_gap=gap,lower_gap=aa*gap0,upper_gap=bb*gap0,
        min_max_conductance=[a,b],clock_rates=probs[:2],contrast=Ccontrast,hop_fidelity=fid,expected_fidelity=exactfid)
if __name__=='__main__':
    out=[run(N,T,1,.15,alpha,dense=(N<=3 or T==1)) for N,T in [(2,2),(3,2),(4,1),(4,2)] for alpha in [0.,1.,4.]]
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',len(out),'max flat',max(v['flat_residual'] for v in out))
    for r in out:
        if r['N']==3 and r['alpha'] in [1.,4.]: print(r)
