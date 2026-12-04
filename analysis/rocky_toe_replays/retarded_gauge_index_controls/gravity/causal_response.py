"""Retarded Regge line-port comparator; requires NumPy/SciPy."""
import json, math, sys
from collections import deque
import numpy as np
from scipy.linalg import block_diag, eigh, solve_banded
from scipy.optimize import minimize_scalar
from scipy.integrate import quad

def interval_bound(t, lam, d):
    # For x=1-2A/lam, cosine Jacobi-Anger coefficients J_2k(s),
    # s=t sqrt(lam), and the k<d matrix elements vanish.
    def logb(a):
        return (math.log(2*t)+t*math.sqrt(lam)*math.sinh(a)
                -2*d*a-math.log(-math.expm1(-2*a)))
    return min(math.log(t), minimize_scalar(logb,bounds=(.002,6),method='bounded').fun)

def aux(row):
    parts=[]; rotated=[]
    n=row['n']
    for h in row['hs']:
        for key in ('minus','plus'):
            B=np.array([x['b'] for x in h[key]]).T
            diag=np.array(h[key][0]['diag']); N=len(diag)
            F=np.zeros((3,N));F[0,1:]=F[2,:-1]=-1;F[1]=diag
            C=B.T@solve_banded((1,1),F,B)
            idx=np.arange(1,N+1)
            theta=(2*idx-1)*np.pi/(2*n+1) if key=='minus' else idx*np.pi/n
            W=np.sin(np.outer(theta,idx));W/=np.linalg.norm(W,axis=1)[:,None]
            rotated.append((4*np.sin(theta/2)**2,W@B))
            parts.append((B,diag,C))
    # Keep the full two-dimensional residue of each degenerate band.
    ell=[];b=[]
    for typ in (0,1):
        inds=rotated[typ::2]
        for j,x in enumerate(inds[0][0]):
            _,s,v=np.linalg.svd(np.stack([S[j] for _,S in inds]),full_matrices=False)
            ell.extend((x,x));b.extend(s[:,None]*v)
    return np.array(ell),np.array(b),parts

def graph_distance(parts):
    N=2+sum(len(d) for B,d,_ in parts)
    a=[[] for _ in range(N)]
    def edge(i,j):
        a[i].append(j);a[j].append(i)
    cur=2
    for B,d,_ in parts:
        for i in range(len(d)-1):edge(cur+i,cur+i+1)
        for i,j in zip(*np.nonzero(B)):edge(cur+i,j)
        cur+=len(d)
    q=deque([(0,0)]);seen={0}
    while q:
        j,d=q.popleft()
        if j==1:return d
        for i in a[j]:
            if i not in seen:seen.add(i);q.append((i,d+1))
    raise ValueError('disconnected metric ports')

def retarded(A, ts):
    v,Q=eigh(A)
    assert v[0]>0
    w=np.sqrt(v)
    return (Q[0]*Q[1])@(np.sin(np.outer(w,ts))/w[:,None]), float(v[-1])

bands=((1/16,1/4),(3/4,15/16))
def weight(x,a,b):
    return 16*((x-a)*(b-x))**2/(b-a)**4
def J(x,a,b):
    return 2*weight(x,a,b)+x*32*(x-a)*(b-x)*(b+a-2*x)/(b-a)**4
def continuum(nu,R2):
    def green(x,y,s):
        X,Y=min(x,y),max(x,y)
        return X if s==0 else np.sinh(s*X)*np.cosh(s*(1-Y))/(s*np.cosh(s))
    def kernel(s):
        out=np.zeros((2,2))
        for i,(a,b) in enumerate(bands):
            for j,(c,d) in enumerate(bands):
                def inner(x):
                    return quad(lambda y:J(y,c,d)*green(x,y,s),c,d,
                                points=[x] if c<x<d else None,epsabs=1e-12)[0]*J(x,a,b)
                out[i,j]=quad(inner,a,b,epsabs=1e-12)[0]
        return R2*out
    return np.linalg.inv((1+nu*nu)*np.eye(2)+kernel(0)-kernel(nu))
def coefficient(row):
    n=row['n'];x=(np.arange(n)+.5)/n;six=[]
    for h in row['hs']:
        two=[]
        for j,(a,b) in enumerate(bands):
            w=np.array([weight(xx,a,b) if a<xx<b else 0 for xx in x])
            rhs=(np.array(h['Us'][j])+n**3*np.array(h['Vs'][j]))/np.sqrt(2)
            R=np.dot(rhs,w)/np.dot(w,w)
            np.testing.assert_allclose(rhs,R*w,atol=2e-14,rtol=1e-13)
            two.append(R)
        np.testing.assert_allclose(two,two[::-1],atol=2e-14)
        six.append(two[0])
    return np.dot(six,six),six

if __name__=='__main__':
 for row in json.load(open(sys.argv[1])):
    n=row['n']
    ell,b,parts=aux(row)
    C=sum(k for _,_,k in parts); C2=b.T@(b/ell[:,None])
    assert np.max(abs(C-C2))<4e-11
    R2,r=coefficient(row)
    now=np.linalg.inv(2*np.eye(2)+C-b.T@(b/(ell[:,None]+1/n**2)))
    cp=continuum(1,R2)
    print('Laplace ν=1 G12',now[0,1],'continuum',cp[0,1],'R2',R2,
          'eps8 coefficient',-R2*32**2*(3/4)*(1/4)/(80640*(3/16)**4))
    D=np.diag(np.diagonal(C))
    if np.linalg.svd(C-D,compute_uv=False)[0]>=1:raise ValueError('local reference not positive')
    d=graph_distance(parts)
    geom=sum(np.array(h['moments']) for h in row['hs'])
    # Physical readouts at the two windows are separately supported.
    assert geom[0,1]==geom[1,0]==0 and np.min(abs(np.diag(geom)))>.00001
    ts=np.array([.25,.4,.49,.5,.55,.65,.75,.9,1.,1.1,1.25])
    print('n',n,'distance',d,'cross contact',f'{C[0,1]:+.10e}','curvature gradients',np.diag(geom))
    for c in (1,n):
        A=np.block([[np.eye(2)+C,c*b.T],[c*b,np.diag(c*c*ell)]])
        A0=A.copy();A0[:2,:2]=np.eye(2)+D
        u,hi=retarded(A,ts); u0,hi0=retarded(A0,ts)
        # Rigorous upper lambda bound on the full sparse reference by absolute row sums.
        rowbound=max(max((1+D[j,j])+c*sum(np.sum(abs(B[:,j])) for B,_,_ in parts) for j in range(2)),
                      max(np.max(c*c*(di+np.r_[0,np.ones(len(di)-1)]+np.r_[np.ones(len(di)-1),0])+c*np.sum(abs(B),axis=1)) for B,di,_ in parts))
        assert hi0<=rowbound
        # The top-right correction subtracting C12 changes retarded entry by <= |C12| t^3/6.
        assert np.all(abs(u-u0)<=abs(C[0,1])*ts**3/6+1e-11)
        if n==16:
            K=block_diag(*[np.diag(di)-np.eye(len(di),k=1)-np.eye(len(di),k=-1) for B,di,_ in parts])
            B=np.concatenate([B for B,di,_ in parts])
            A_dense=np.block([[np.eye(2)+C,c*B.T],[c*B,c*c*K]])
            ve,_=retarded(A_dense,ts)
            np.testing.assert_allclose(ve,u,atol=2e-13,rtol=1e-12)
        print(' clock',c,'rowbound',f'{rowbound:.6g}')
        for t,a0,a in zip(ts,u0,u):
            tail=interval_bound(t,rowbound,d)
            assert abs(a0)<=math.exp(tail)+1e-11
            print(f'  t={t:4.2f}  local={a0:+.8e}  matched={a:+.8e}  log_bound={tail:.4f}')
