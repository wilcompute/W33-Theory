"""Lower bound on the characteristic-zero polar holonomy commutator rank, reduced at sqrt(5)=45 mod 101."""
from transition_net import *
def inverse(M,p):
    n=len(M);F=np.c_[M,np.eye(n,dtype=np.int64)]%p
    for i in range(n):
        j=i+np.flatnonzero(F[i:,i])[0]
        F[[i,j]]=F[[j,i]]
        F[i]=F[i]*pow(int(F[i,i]),-1,p)%p
        z=F[:,i].copy();z[i]=0
        F=(F-z[:,None]*F[i])%p
    return F[:,n:]
def run():
    y=cloud();w=np.r_[1,1,1,np.full(24,2)]
    z=y[~(y*w@y.T==7).any(1)]
    A=z*w@z.T==5;J,_=product();p=101;I=np.eye(27,dtype=np.int64)
    B=np.einsum('ai,ijk->akj',z,J)
    P=B@(6*I-B)
    assert np.array_equal(P@P,9*P)
    r=45;assert r*r%p==5
    cache={}
    def link(i,j):
        if (i,j) in cache:return cache[i,j]
        # numerator T of Pi Pj Pi, denominator 729. Restrict minimal polynomial to range Pi.
        T=P[i]@P[j]@P[i]
        assert not (((T-729*I)@(T-405*I))@(T-9*I)@P[i]).any()
        poly=np.zeros_like(I)
        nodes={729:1,405:3*pow(r,-1,p),9:9}
        for a,b in nodes.items():
            term=b*I%p
            for c in nodes:
                if a!=c:term=term@(T-c*I)*pow(a-c,-1,p)%p
            poly=(poly+term)%p
        cache[i,j]=poly@P[i]@P[j]*pow(81,-1,p)%p
        return cache[i,j]
    C=P[0][:,11:];L=inverse(C[11:],p)
    assert np.array_equal(L@C[11:]%p,np.eye(16))
    rows=[];eye=np.eye(16,dtype=np.int64);counts=[]
    for i,j in itertools.combinations(np.flatnonzero(A[0]),2):
        if not A[i,j]:continue
        R=link(0,i)@link(i,j)@link(j,0)@C%p
        R=L@R[11:]%p
        rows.append(np.kron(eye,R.T)-np.kron(R,eye))
        if len(rows) in (4,8,16,32,64,126):
            k=len(span(np.vstack(rows),p));counts.append([len(rows),k])
            if k==255:break
    assert counts[-1][1]==255
    return dict(modulus=p,root=r,rank_progress=counts,commutant_dimension=1)
if __name__=='__main__':print(json.dumps(run(),indent=2))
