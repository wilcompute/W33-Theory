"""Sparse independent E6 encoding replay and Casimir-limited channel optimization."""
import numpy as np
from scipy.sparse import coo_matrix,csr_matrix
from scipy.optimize import brentq
from itertools import permutations,product
from fractions import Fraction as F

def e6_sparse():
    d=27;D=np.zeros((d,d,d),dtype=np.int64)
    for b in range(3):
        for p in permutations(range(3)):
            t=tuple(b*9+3*i+p[i] for i in range(3));s=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
            for v in permutations(t):D[v]=s
    for i,j,k in product(range(3),repeat=3):
        for v in permutations((3*i+j,9+3*j+k,18+3*k+i)):D[v]=-1
    support=np.argwhere(D);A=csr_matrix(np.einsum('ibl,jal->iajb',D,D).reshape(d*d,d*d))
    I=csr_matrix(np.eye(d*d,dtype=int));P=csr_matrix(np.outer(np.eye(d,dtype=int).ravel(),np.eye(d,dtype=int).ravel()))
    out=[]
    for phase in (0,1,2,3):
        z=(1j)**phase;Z=4+(12 if phase==0 else -4)/d
        # Direct sparse encoding coefficients in the computational basis, normalized at the end.
        rr=[];cc=[];vv=[]
        for t in support:
            s=D[tuple(t)]
            for a in range(d):
                for pos in range(4):
                    coords=list(t);coords.insert(pos,a);rr.append(np.ravel_multi_index(coords,(d,)*4));cc.append(a);vv.append(s*z**pos)
        V=coo_matrix((vv,(rr,cc)),shape=(d**4,d)).tocsr();V.eliminate_zeros()
        norm=270*Z;gram=V.conj().T@V
        assert np.max(abs(gram.toarray()-norm*np.eye(d)))<1e-10
        # Unnormalized Choi numerator uses Gaussian integers: alpha=(270+10*c), gamma=30, beta=c.
        c=6 if phase==0 else -2
        expected=(270+10*c)*P+c*A+30*I
        err=0.;v=V.tocoo();coord=np.array(np.unravel_index(v.row,(d,)*4))
        for site in range(4):
            row=coord[site]*d+v.col;col=np.ravel_multi_index(np.delete(coord,site,axis=0),(d,)*3)
            W=coo_matrix((v.data,(row,col)),shape=(d*d,d**3)).tocsr()
            diff=W@W.conj().T-expected;diff.eliminate_zeros()
            assert diff.nnz==0
        out.append(dict(phase=phase,encoding_nonzeros=V.nnz,exact_site_choi_checks=4,normalization=norm))
    return out

def ceiling(d,dim,casimir,casimirs,N):
    r=[F(x,d*d) for x in dim];c=[1-F(x)/(2*casimir) for x in casimirs]
    assert sum(r)==1 and sum(x*y for x,y in zip(r,c))==0
    var=sum(x*y*y for x,y in zip(r,c))
    R=np.array(r,float);C=np.array(c,float)
    def p(theta):
        w=R/(1-theta*C)**2
        return w/w.sum()
    theta=brentq(lambda x:p(x)@C-1/N,0,1-1e-12,xtol=1e-14)
    P=p(theta);upper=(1-theta/N)*sum(R/(1-theta*C))
    lower=sum(np.sqrt(P*R))**2
    assert abs(upper-lower)<1e-10 and abs(P@C-1/N)<1e-10
    return dict(N=N,F=upper,theta=theta,sector_weights=P.tolist(),var=str(var),scaled_infidelity=(1-upper)*N*N)

def main():
    configs=[('SU2',2,3,[1,3],F(3,4),[0,2],5),('E6',27,78,[1,78,650],F(26,3),[0,12,18],4),('E8',248,248,[1,248,3875,27000,30380],F(30),[0,30,48,62,60],3)]
    out={}
    for name,d,g,dim,C,Cs,n in configs:
        rows=[ceiling(d,dim,C,Cs,N) for N in (n,10,100,1000,10000)]
        assert all(F(x['var'])==F(1,g) for x in rows)
        out[name]=rows
    return dict(e6_sparse=e6_sparse(),casimir_ceiling=out)
if __name__=='__main__':
    import json
    print(json.dumps(main(),indent=2))
