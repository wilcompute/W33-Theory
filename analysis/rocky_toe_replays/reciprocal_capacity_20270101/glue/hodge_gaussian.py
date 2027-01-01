"""Exact toroidal primal-dual periodic Gaussian Fourier identity and numerical tail checks."""
import sympy as s,numpy as np,math,random,json
from itertools import combinations
from pathlib import Path
from glue import B,F # actual native geometry
def cycle(M):
    n,m=M.shape;T=[]
    for k in range(m):
        if M[:,T+[k]].rank()>len(T):T.append(k)
        if len(T)==n-1:break
    rest=[k for k in range(m) if k not in T]
    R=M[:-1,T]; assert abs(R.det())==1
    V=s.zeros(m,len(rest));Q=-R.inv()*M[:-1,rest]
    for k,i in enumerate(rest):V[i,k]=1
    for k,i in enumerate(T):V[i,:]=Q[k,:]
    assert M*V==s.zeros(n,len(rest));return V,rest
def extend(M,F):
    C,idx=cycle(M);F=F[:,:-1];f=F[idx,:]
    assert C*f==F
    for i,j in combinations(range(C.cols),2):
        if abs(f.row_join(s.eye(C.cols)[:,[i,j]]).det())==1:return F,C[:,[i,j]]
    raise AssertionError
def hodge(F,H,G):
    return H.T*G*H-H.T*G*F*(F.T*G*F).inv()*F.T*G*H
def gauss(H,N):
    # sympy exact SPD metric; conservative eigenvalue lower bound det(H)/trace(H)/2.
    h=np.array(H,dtype=float)
    lb=float(H.det()/s.trace(H))/2;assert lb>0
    c=math.pi*N*lb
    K=0
    while True:
        r=K+1;ratio=(r+1)/r*math.exp(-2*c*r)
        if ratio<1:
            tail=8*r*math.exp(-c*(r-.5)**2)/(1-ratio)
            if tail<1e-15/N:break
        K+=1
    q=np.arange(N,dtype=float);q=np.where(q>N/2,q-N,q)
    x=np.stack(np.meshgrid(q,q,indexing='ij'),axis=-1)
    out=np.zeros((N,N))
    for i in range(-K,K+1):
        for j in range(-K,K+1):
            z=x+N*np.array([i,j])
            out+=np.exp(-math.pi/N*np.einsum('...i,ij,...j->...',z,h,z))
    return out,K,tail
def main():
    Fb,X=extend(B,F);Db,Y=extend(F.T,B.T);Q=X.T*Y
    assert abs(Q.det())==1
    rng=random.Random(20270101);out=[]
    for k in range(25):
        diag=[s.Integer(1)]*21 if k==0 else [s.Rational(rng.randint(1,7),rng.randint(1,7)) for _ in range(21)]
        G=s.diag(*diag);H=hodge(Fb,X,G);Hd=hodge(Db,Y,G.inv())
        assert Hd==Q.T*H.inv()*Q
        det=float(H.det());q=np.array(Q,dtype=np.int64)
        for N in [3,7,21,49]:
            f,K,t=gauss(H,N);g,Kd,td=gauss(Hd,N)
            xy=np.stack(np.meshgrid(np.arange(N),np.arange(N),indexing='ij'),axis=-1)
            iy=xy@q.T%N
            fhat=np.fft.fft2(f)/N
            fhat=fhat[iy[:,:,0],iy[:,:,1]]
            target=g/math.sqrt(det)
            err=float(np.max(abs(fhat-target)))
            tail=N*t+td/math.sqrt(det)
            assert err<tail+1e-11
            err_norm=float(abs(np.linalg.norm(f)-np.linalg.norm(target)))
            assert err_norm<1e-10
            # Shannon uncertainty for probability amplitudes as another operational check.
            def entropy(a):
                p=(a*a).ravel();p/=p.sum();p=p[p>0];return -float(np.sum(p*np.log(p)))
            ent=entropy(f)+entropy(g);assert ent>=2*math.log(N)-1e-9
            out.append(dict(case=k,N=N,primal_metric=[[str(v) for v in row] for row in H.tolist()],
                dual_metric=[[str(v) for v in row] for row in Hd.tolist()],K=K,Kdual=Kd,
                tail_bound=tail,maximum_residual=err,norm_residual=err_norm,entropy_sum=ent,
                entropy_lower=2*math.log(N)))
    res=dict(cases=len(out),pairing=[[str(v) for v in row] for row in Q.tolist()],
        max_residual=max(v['maximum_residual'] for v in out),
        max_norm_residual=max(v['norm_residual'] for v in out),
        max_tail_bound=max(v['tail_bound'] for v in out),tests=out)
    Path(__file__).with_suffix('.json').write_text(json.dumps(res,indent=2)+'\n')
    print({k:v for k,v in res.items() if k!='tests'})
if __name__=='__main__':main()
