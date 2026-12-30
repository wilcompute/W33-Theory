"""Autonomous local reversible tape, shaped half-line clock, exact prefix tests."""
import itertools,json,math
import numpy as np
import sympy as sp
from scipy.special import jv, gammaln
from scipy.linalg import expm
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply

def shapes(d,M):
    return sorted([x for x in itertools.product(range(M+1),repeat=d-1)
                   if all(x[i]>=x[i+1] for i in range(len(x)-1))], key=lambda l:(sum(l),l))
def dim(l,D):
    l=l+(0,)*(D-len(l))
    p=sp.Rational(1)
    for i in range(D):
        for j in range(i+1,D):p*=sp.Rational(l[i]-l[j]+j-i,j-i)
    return int(p)
def markov(d,D,M,protected=False):
    sh=shapes(d,M);ix={x:i for i,x in enumerate(sh)};q=sp.zeros(len(sh));a=sp.zeros(len(sh),1)
    survival=[]
    er=sp.Rational(1,10)
    for _ in range(3):er=3*er**2-2*er**3
    for i,l in enumerate(sh):
        b=0;dd=dim(l,D)
        while 3**b<dd:b+=1
        if protected=='fixed':
            b=0; total=sum(dim(ss,D) for ss in sh)+2
            while 3**b<total:b+=1
        surv=(1-er)**b if protected else sp.Integer(1)
        survival.append(surv)
        for k in range(d):
            ll=list(l)+( [0] )
            if k and ll[k]==ll[k-1]:continue
            ll[k]+=1;mu=tuple(ll);p=sp.Rational(dim(mu,d),d*dim(l,d))*surv
            if mu[-1]:a[i]+=p
            else:
                dest=l if mu[0]>M else mu[:-1]
                q[i,ix[dest]]+=p
        assert sum(q[i,j] for j in range(len(sh)))+a[i]==surv
    # Back-substitute avoids huge rational matrix inverse for ideal encoded noise.
    def solve(rhs,z=1):
        ans=sp.zeros(len(sh),1)
        for i in range(len(sh)-1,-1,-1):
            ans[i]=(rhs[i]+z*sum(q[i,j]*ans[j] for j in range(i+1,len(sh))))/(1-z*q[i,i])
        return ans
    Avec=solve(a)
    assert all(0<x<=1 for x in Avec)
    if not protected:assert all(x==1 for x in Avec)
    return q,Avec,solve
def coeffs(q,A,solve,P):
    # f(n)=gap to eventual success when n sites have been traversed; P idle edges.
    # active gap = e0 Q^(n-P) A. Weighted moments at z=±1.
    vals=[]
    for z in [1,-1]:
        v0=solve(A,z);v1=solve(z*q*v0,z);v2=solve(2*z*q*v1+z*q*v0,z)
        sm=sum((n+1)**2*z**n*A[0] for n in range(P))
        sm+=z**P*(v2[0]+2*(P+1)*v1[0]+(P+1)**2*v0[0])
        vals.append(sm)
    return (vals[0]+vals[1])/2,(vals[0]-vals[1])/2

def gap_seq(q,A,P,L):
    Q=np.array(q,float);v=np.array(A,float).ravel();tmp=[]
    for n in range(L):
        if n<P:tmp.append(float(A[0]))
        else:tmp.append(v[0]);v=Q@v
    return np.array(tmp)
def init(r):
    # Polynomial (I-A^2/4)^r|0>, computed exactly before normalization
    N=2*r+3;a=sp.zeros(N);v=sp.zeros(N,1);v[0]=1
    for i in range(N-1):a[i,i+1]=a[i+1,i]=1
    for _ in range(r):v=(sp.eye(N)-a*a/4)*v
    norm2=(v.T*v)[0];assert norm2==sp.Rational(2*math.comb(4*r+2,2*r+1),4**(2*r+1))
    return np.array(v[:2*r+1],float)/math.sqrt(float(norm2)),norm2
def halfline(t,n,j):
    return (-1j)**np.abs(n-j)*jv(np.abs(n-j),2*t)-(-1j)**(n+j+2)*jv(n+j+2,2*t)
def amplitudes(t,head,N):
    n=np.arange(N);return sum(x*halfline(t,n,j) for j,x in enumerate(head) if x)
def asym(t,r,E,O,norm2):
    phase=2*t-math.pi*(r+1.5)/2
    pref=4*math.exp(2*gammaln(r+1.5))/(math.pi**2*float(norm2))
    return pref*(float(E)*math.cos(phase)**2+float(O)*math.sin(phase)**2)

def explicit_gate_test(rng):
    # Real finite data/tape Hilbert, one mobile head and repeated identical collision.
    N=4;D=2;T=D**N
    z=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4));C=np.linalg.qr(z)[0]
    # C applied to head and record j; build actual global operator.
    W=[]
    for j in range(N):
        mat=np.zeros((D*T,D*T),complex)
        for ix in range(D*T):
            s=list(np.unravel_index(ix,(D,)*(N+1)))
            for i,b in itertools.product(range(D),repeat=2):
                r=s.copy();r[0]=i;r[j+1]=b
                mat[np.ravel_multi_index(tuple(r),(D,)*(N+1)),ix]=C[D*i+b,D*s[0]+s[j+1]]
        assert np.linalg.norm(mat.conj().T@mat-np.eye(D*T))<1e-12
        W.append(mat)
    L=D*T;H=np.zeros(((N+1)*L,(N+1)*L),complex)
    for j in range(N):
        H[(j+1)*L:(j+2)*L,j*L:(j+1)*L]=W[j]
        H[j*L:(j+1)*L,(j+1)*L:(j+2)*L]=W[j].conj().T
    payload=rng.normal(size=L)+1j*rng.normal(size=L);payload/=np.linalg.norm(payload)
    history=[payload]
    for w in W:history.append(w@history[-1])
    psi=np.zeros((N+1)*L,complex);psi[:L]=payload
    A=np.diag(np.ones(N),1)+np.diag(np.ones(N),-1)
    errs=[]
    for t in [.1,1.3,3,6.2]:
        y=expm_multiply(-1j*t*H,psi)
        a=expm(-1j*t*A)[:,0]
        yp=(a[:,None]*np.array(history)).ravel()
        errs.append(float(np.max(np.abs(y-yp))))
        assert errs[-1]<1e-12
        assert np.max(np.abs(expm_multiply(1j*t*H,y)-psi))<1e-11
    return max(errs)
def dense_instrument_test(rng):
    # Rank-two M=1 plane in ambient 3. Exact local symmetric/antisymmetric branch.
    D=3
    swap=np.zeros((9,9))
    for i,j in itertools.product(range(D),repeat=2):swap[D*j+i,D*i+j]=1
    ps=(np.eye(9)+swap)/2;pa=(np.eye(9)-swap)/2
    wedge=np.column_stack([(np.eye(9)[:,3*i+j]-np.eye(9)[:,3*j+i])/np.sqrt(2) for i,j in itertools.combinations(range(3),2)])
    # Head direct sum empty(1), pending(3), halt(1); site record garbage output
    # Define W isometry into head x site (dimension 5x12 minimum):
    # each tape label is distinct: empty-entry log, overflow, success output, pass.
    # Tape labels 0;1..3;4..6;7..9. Blank ancilla needs local unitary extension.
    V=np.zeros((5*10,5*3),complex)
    for i in range(3):
        V[(i+1)*10, i]=1
        V[4*10+7+i,4*3+i]=1
    for i,j in itertools.product(range(3),repeat=2):
        old=3*i+j;col=(i+1)*3+j
        for a,b in itertools.product(range(3),repeat=2):V[(a+1)*10+1+b,col]=ps[3*a+b,old]
        V[4*10+4:4*10+7,col]=wedge.conj().T@pa[:,old]
    assert np.linalg.norm(V.conj().T@V-np.eye(15))<1e-12
    errs=[]
    for _ in range(15):
        z=rng.normal(size=(3,2))+1j*rng.normal(size=(3,2));W=np.linalg.qr(z)[0];rho=W@W.conj().T/2
        head=np.zeros((5,5),complex);head[0,0]=1
        expected=wedge.conj().T@np.kron(W[:,0],W[:,1])*np.sqrt(2)
        for n in range(1,7):
            out=(V@np.kron(head,rho)@V.conj().T).reshape(5,10,5,10)
            # successful branch output determinant pure, other head blocks decohere by orthogonal logs
            ww=out[4,4:7,4,4:7];prob=np.trace(ww).real
            if prob>1e-12:
                err=np.linalg.norm(ww/prob-np.outer(expected,expected.conj()));errs.append(err);assert err<1e-12
            head=np.einsum('asbs->ab',out)
            # T=1+Geom(1/4) => success at n =1-(3/4)^(n-1)
            assert abs(head[4,4]-(1-(3/4)**(n-1)))<1e-12
    return float(max(errs)),float(np.max(np.abs(V.conj().T@V-np.eye(15))))
def main():
    rng=np.random.default_rng(13147)
    local=explicit_gate_test(rng);inst,iso=dense_instrument_test(rng)
    rows=[];clocks=[]
    for r in range(5):
        h,norm2=init(r)
        # Verify method of images vs direct finite chain, before distant reflection.
        A=diags([np.ones(149),np.ones(149)],[-1,1],shape=(150,150),format='csr')
        vv=np.zeros(150,complex);vv[:len(h)]=h
        err=0.
        for t in [0.2,3.7,19,40]:
            xx=expm_multiply(-1j*t*A,vv);yy=amplitudes(t,h,150)
            err=max(err,float(np.max(np.abs(xx-yy))))
        assert err<1e-11
        # Large-time speed distribution <X>/t approaches analytic ballistic coefficient.
        t=300;aa=amplitudes(t,h,900);pp=np.abs(aa)**2
        mean=float(np.dot(np.arange(len(pp)),pp)/t)
        m=2*r+1
        velocity=2*math.exp(gammaln(m+1)-gammaln(m+1.5)+gammaln(m+1)-gammaln(m+.5))
        assert abs(pp.sum()-1)<1e-9 and abs(mean-velocity)<.007
        clocks.append(dict(r=r,norm2=str(norm2),support=len(h),finite_chain_error=err,mean_velocity=mean,limit_velocity=velocity,norm_error=float(abs(pp.sum()-1))))
    for d,D,M,protected in [(2,3,1,False),(3,9,3,False),(3,9,3,True),(3,9,3,'fixed'),(3,9,12,False)]:
        Q,A,solve=markov(d,D,M,protected)
        for r in [0,1,2,3]:
            head,norm2=init(r);P=2*r;E,O=coeffs(Q,A,solve,P)
            assert min(E,O)>0
            f=gap_seq(Q,A,P,600)
            vals=[]
            for t in [20.,50.,100.,200.,400.,800.,1600.]:
                a=amplitudes(t,head,len(f));value=float(np.dot(np.abs(a)**2,f))
                scaled=value*t**(2*r+3);pred=asym(t,r,E,O,norm2)
                vals.append([t,value,scaled,pred,scaled/pred])
            # Large-time relative asymptotic errors shrink; worst rates M=1 dominate.
            assert abs(vals[-1][-1]-1)<0.035
            rows.append(dict(d=d,D=D,M=M,protected=protected,r=r,rate=2*r+3,head_direct_sum=sum(dim(l,D) for l in shapes(d,M))+2,A=float(A[0]),even=float(E),odd=float(O),samples=vals))
    out=dict(local_gate_error=local,dense_cg_error=inst,collision_isometry_error=iso,clocks=clocks,rows=rows)
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
