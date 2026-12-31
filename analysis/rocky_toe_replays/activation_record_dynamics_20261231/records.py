"""Operational geometry of conserving random record exchanges."""
import json,itertools,math
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigh, eigvalsh,expm
from scipy.special import i0e
from scipy.sparse.csgraph import shortest_path

def w33():
    def norm(x):
        a=next(z for z in x if z);return tuple(a*z%3 for z in x)
    pts=sorted(set(norm(x) for x in itertools.product(range(3),repeat=4) if any(x)))
    ids={x:i for i,x in enumerate(pts)}
    def symp(x,y):return (x[0]*y[2]+x[1]*y[3]-x[2]*y[0]-x[3]*y[1])%3
    lines=set()
    for i,x in enumerate(pts):
      for j,y in enumerate(pts):
        if i<j and symp(x,y)==0:
          line=tuple(sorted(set(ids[norm(tuple((a*p+b*q)%3 for p,q in zip(x,y)))] for a,b in itertools.product(range(3),repeat=2) if a or b)))
          lines.add(line)
    B=np.zeros((40,40),int)
    for j,line in enumerate(sorted(lines)):B[list(line),j]=1
    assert np.all(B.sum(0)==4) and np.all(B.sum(1)==4)
    return B@B.T-4*np.eye(40,dtype=int),np.block([[np.zeros((40,40),int),B],[B.T,np.zeros((40,40),int)]])

def graph_test(A,label,exact=False):
    N=len(A);L=np.diag(A.sum(1))-A
    e,V=eigh(L);P=(V[:,1:]/e[1:])@V[:,1:].T
    R=np.diag(P)[:,None]+np.diag(P)[None,:]-2*P
    J=np.eye(N)-np.ones((N,N))/N
    inv=np.linalg.pinv(-J@R@J/2,hermitian=True)
    rec=float(np.max(abs(inv-L)))
    assert rec<1e-10
    # finite time Bell measurements reconstruct generator through matrix logarithm.
    t=.37;heat=(V*np.exp(-t*e))@V.T
    bell=(1+8*heat)/9;observed=(9*bell-1)/8
    vals,W=eigh(observed);L_meas=(W*(-np.log(vals)/t))@W.T
    lg=float(np.max(abs(L_meas-L)));assert lg<1e-9
    D=shortest_path(A,directed=False,unweighted=True)
    # exact coefficient order via integer powers for W33 adjacency (positive rates).
    coef=np.eye(N);cur=np.eye(N);order=np.full((N,N),-1,int);order[np.eye(N,dtype=bool)]=0
    for j in range(1,int(D.max())+1):
        cur=cur@(-L)
        mask=(order<0)&(abs(cur)>1e-9)
        order[mask]=j
        assert np.min(cur[mask])>0
    assert np.array_equal(order,D.astype(int))
    out=dict(label=label,N=N,degree_range=[float(A.sum(1).min()),float(A.sum(1).max())],reconstruction_residual=rec,bell_log_residual=lg,gap=float(e[1]),diameter=int(D.max()),first_arrivals_checked=int(N*(N-1)),R_by_distance=[])
    if exact:
        # Rational reconstruction with exact inverse verification.
        PP=np.vectorize(lambda x:F(float(x)).limit_denominator(10**6),otypes=[object])(P)
        assert np.array_equal(L.astype(object)@PP, np.array([[F(int(i==j))-F(1,N) for j in range(N)] for i in range(N)],object))
        assert all(sum(PP[i,:])==0 for i in range(N))
        RR=np.array([[PP[i,i]+PP[j,j]-2*PP[i,j] for j in range(N)] for i in range(N)],object)
        for d in range(int(D.max())+1):
            vals=set(RR[D==d])
            out['R_by_distance'].append(dict(distance=d,values=sorted(map(str,vals))))
        out['rational_entries_verified']=N*N
    return out

def interchange(A):
    n=len(A);L=np.diag(A.sum(1))-A;gap=eigvalsh(L)[1]
    rows=[]
    labels=[tuple(range(n)),(0,)*(n-2)+(1,2),(0,)*(n//2)+(1,)*(n-n//2)]
    for word in labels:
        states=sorted(set(itertools.permutations(word)));ids={x:i for i,x in enumerate(states)}
        C=np.zeros((len(states),len(states)))
        for i,x in enumerate(states):
            for a,b in zip(*np.where(np.triu(A,1)>0)):
                y=list(x);y[a],y[b]=y[b],y[a];j=ids[tuple(y)]
                C[i,i]+=A[a,b];C[i,j]-=A[a,b]
        g=eigvalsh(C)[1]
        assert abs(g-gap)<1e-10
        rows.append(dict(word=word,dimension=len(states),gap=float(g),graph_gap=float(gap)))
    return rows

def coherent(A,d=3):
    n=len(A);states=list(itertools.product(range(d),repeat=n));ids={x:i for i,x in enumerate(states)}
    H=np.zeros((len(states),len(states)))
    for k,x in enumerate(states):
        for i,j in zip(*np.where(np.triu(A,1)>0)):
            y=list(x);y[i],y[j]=y[j],y[i];H[ids[tuple(y)],k]+=A[i,j]
    L=np.diag(A.sum(1))-A;W=A.sum()/2
    ix=[ids[tuple(1 if j==i else 0 for j in range(n))] for i in range(n)]
    res=float(np.max(abs(H[np.ix_(ix,ix)]-(W*np.eye(n)-L))))
    leak=float(np.max(abs(H[ix,:][:,[i for i in range(len(states)) if i not in ix]])))
    assert max(res,leak)<1e-13
    return dict(N=n,d=d,residual=res,leak=leak)

def bell_direct():
    # 3 system qutrits, one reference, other two maximally mixed.
    d=3;n=3;A=np.array([[0,.8,.4],[.8,0,1.2],[.4,1.2,0]])
    L=np.diag(A.sum(1))-A
    words=list(itertools.permutations(range(n)));ids={x:i for i,x in enumerate(words)}
    C=np.zeros((len(words),len(words)))
    for k,x in enumerate(words):
        for i,j in zip(*np.where(np.triu(A,1)>0)):
            y=list(x);y[i],y[j]=y[j],y[i]
            C[k,k]+=A[i,j];C[ids[tuple(y)],k]-=A[i,j]
    phi=np.eye(d).reshape(-1)/np.sqrt(d);bell=np.outer(phi,phi)
    initial=np.kron(bell,np.eye(d*d)/(d*d)).reshape([d]*8)
    err=0.
    for t in [.1,.4,2.]:
        weights=expm(-t*C)[:,ids[(0,1,2)]]
        density=np.zeros([d]*8)
        for p,perm in zip(weights,words):
            ax=[0]+[i+1 for i in perm]
            density+=p*initial.transpose(ax+[i+4 for i in ax])
        for j in range(n):
            # keep reference and output j: trace other two system slots
            axes=[i for i in range(1,4) if i!=j+1]
            rho=density
            for i in sorted(axes,reverse=True):rho=np.trace(rho,axis1=i,axis2=i+rho.ndim//2)
            Fbell=float(np.trace(rho.reshape(d*d,d*d)@bell))
            target=(1+8*expm(-t*L)[j,0])/9
            err=max(err,abs(Fbell-target))
    assert err<1e-12
    return dict(cases=9,max_Bell_residual=err)

def torus(d,L):
    k=2*np.pi*np.arange(L)/L
    axes=[2*(1-np.cos(k)).reshape([L if j==i else 1 for j in range(d)]) for i in range(d)]
    lam=sum(axes);g=np.zeros_like(lam);mask=lam>1e-14;g[mask]=1/lam[mask]
    G=np.fft.ifftn(g).real
    r=[dict(distance=j,R=float(2*(G.flat[0]-G[(j,)+(0,)*(d-1)]))) for j in [1,2,4,8,16,L//2] if j<=L//2]
    # spectral dispersion ratio and heat gap
    l1=2*(1-np.cos(2*np.pi/L));l2=2*(1-np.cos(4*np.pi/L))
    return dict(d=d,L=L,N=L**d,R=r,gap=l1,coherent_frequency_double_k_ratio=l2/l1)

def ambiguity():
    vertices=list(itertools.product(range(4),repeat=2))
    rook=np.array([[int(x!=y and (x[0]==y[0] or x[1]==y[1])) for y in vertices] for x in vertices])
    gens={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}
    shr=np.array([[int(tuple((a-b)%4 for a,b in zip(x,y)) in gens) for y in vertices] for x in vertices])
    out=[]
    for A in [rook,shr]:
        assert np.all(A.sum(1)==6)
        # SRG(16,6,2,2): A^2=4I+2J
        assert np.array_equal(A@A,4*np.eye(16,dtype=int)+2*np.ones((16,16),int))
        four=sum(all(A[i,j] for i,j in itertools.combinations(S,2)) for S in itertools.combinations(range(16),4))
        out.append(dict(K4_count=four,local_return=[float(np.diag(expm(-t*(6*np.eye(16)-A)))[0]) for t in [.01,.1,1.,10.]]))
    assert [z['K4_count'] for z in out]==[8,0] and np.max(abs(np.array(out[0]['local_return'])-out[1]['local_return']))<1e-12
    return dict(rook=out[0],shrikhande=out[1],same_SRG_parameters=[16,6,2,2],nonisomorphic_by_K4=True)
if __name__=='__main__':
    P,I=w33()
    A=np.array([[0,.8,.4,0],[.8,0,1.2,.3],[.4,1.2,0,.9],[0,.3,.9,0]])
    B=np.zeros((5,5));B[:4,:4]=A;B[0,4]=B[4,0]=.7
    rows=[graph_test(P,'W33 collinearity',True),graph_test(I,'W33 incidence',True),graph_test(A,'weighted graph')]
    tor=[torus(d,L) for d in [1,2,3] for L in [32,64,128]]
    heat=[dict(d=d,t=t,return_probability=float(i0e(2*t)**d),scaled_diffusive_return=float(i0e(2*t)**d*(4*np.pi*t)**(d/2))) for d in [1,2,3] for t in [1.,10.,100.,1000.]]
    print(json.dumps(dict(graphs=rows,interchange=interchange(B),coherent=coherent(A),bell=bell_direct(),tori=tor,infinite_heat=heat,self_record_ambiguity=ambiguity(),assertions_passed=True),indent=2))
