"""Exact Laurent polynomial Regge factorization with optical edge eliminated.
Coefficients normalized by sqrt(det g); arbitrary diagonal/sheared metrics.
"""
from pathlib import Path
import itertools as it,json
from collections import defaultdict
import sympy as s
import numpy as np
D=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1),(1,1,1)]
ix={d:i for i,d in enumerate(D)}
E=list(it.combinations(range(4),2))
zero=(0,0,0)
class P(dict):
    def __add__(a,b):
        if not isinstance(b,dict):b=P({zero:b})
        o=P(a)
        for k,v in b.items():o[k]=o.get(k,0)+v
        return P({k:v for k,v in o.items()if v!=0})
    __radd__=__add__
    def __neg__(a):return P({k:-v for k,v in a.items()})
    def __sub__(a,b):return a+-b
    def __mul__(a,b):
        if not isinstance(b,dict):return P({k:v*b for k,v in a.items() if v*b!=0})
        o=defaultdict(lambda:0)
        for i,v in a.items():
            for j,w in b.items():o[tuple(a+b for a,b in zip(i,j))]+=v*w
        return P({k:v for k,v in o.items()if v!=0})
    __rmul__=__mul__
    def star(a):return P({tuple(-v for v in k):v for k,v in a.items()})
    def simp(a,fn=s.cancel):return P({k:z for k,v in a.items() if (z:=fn(v))!=0})
def p(x):return P({zero:x}) if x else P()
def mon(x,c=1):return P({tuple(x):c})
def transpose(A):return list(zip(*A))
def star(A):return [[x.star()for x in row]for row in transpose(A)]
def mul(A,B):return [[sum((a*b for a,b in zip(row,col)),P())for col in transpose(B)]for row in A]
def mat(a):return [[p(x)for x in row]for row in a]
def sadd(A,B):return [[a+b for a,b in zip(row1,row2)]for row1,row2 in zip(A,B)]
def ssub(A,B):return sadd(A,[[-x for x in row]for row in B])
def outer(a,b):return [[x*y for y in b]for x in a]
def scale(A,c):return [[x*c for x in row]for row in A]
def simp(A):return [[x.simp()for x in row]for row in A]
def count(A):return sum(len(x)for row in A for x in row)
def exps(n):return tuple(n[d] for d in range(3))
def localH(g):
    v=[s.zeros(3,1),s.Matrix([1,0,0]),s.Matrix([1,1,0]),s.Matrix([1,1,1])]
    U=s.Matrix.hstack(*v[1:]);B=U.T*g*U
    M=s.Matrix([[-1,-1,-1],[1,0,0],[0,1,0],[0,0,1]])
    # Q= N / det(g). This avoids huge rational matrix multiplications.
    N=M*B.adjugate()*M.T;det=B.det();dQ=[]
    for e in E:
        dB=s.Matrix(3,3,lambda i,j:s.Rational(int(e==(0,i+1))+int(e==(0,j+1))-int(e==tuple(sorted((i+1,j+1)))),2))
        dQ.append(-M*B.adjugate()*dB*B.adjugate()*M.T)
    H=s.zeros(6)
    for r,(a,b) in enumerate(E):
        i,j=sorted(set(range(4))-{a,b});d=v[b]-v[a];ell2=(d.T*g*d)[0]
        for c,X in enumerate(dQ):
            H[r,c]=s.cancel(-(X[i,j]-N[i,j]*(X[i,i]/N[i,i]+X[j,j]/N[j,j])/2)/(2*det*ell2))
    assert H==H.T
    return H
def assemble(g):
    H=[[P()for i in range(7)]for j in range(7)]
    for perm in it.permutations(range(3)):
        permuted=g.extract(perm,perm)
        local=localH(permuted)
        base=np.eye(3,dtype=int)[list(perm)]
        v=np.vstack([np.zeros(3,int),np.cumsum(base,axis=0)])
        edges=[(ix[tuple(v[b]-v[a])],v[a]+v[b])for a,b in E]
        for aa,(i,x) in enumerate(edges):
            for bb,(j,y) in enumerate(edges):
                H[i][j]+=mon(tuple(y-x),local[aa,bb])
    return simp(H)
def transforms():
    W=[mon(d)for d in D[:3]];Ws=[w.star()for w in W]
    C=[(W[j]*Ws[k]+Ws[j]*W[k])*s.Rational(1,2)for i in range(3)for j,k in [tuple(x for x in range(3)if x!=i)]]
    C += [-(W[k]+Ws[k])*s.Rational(1,2)for i,j in it.combinations(range(3),2)for k in [next(x for x in range(3)if x not in (i,j))]]
    C += [p(1)]
    L=mat(s.eye(7).tolist());L[-1]=[-x for x in C[:6]]+[p(1)]
    A=mat(s.eye(7).tolist())
    for i in range(3):A[i][i]=W[i]
    for idx,(i,j) in enumerate(it.combinations(range(3),2),3):
        A[idx][i]=A[idx][j]=W[i]*W[j];A[idx][idx]=p(2)
    return W,Ws,C,mul(L,A)
def expectedFP(W,Ws):
    # s_i=2sin(k_i/2), use Z_i=w_i−w_i^-1=i*s_i.
    Z=[w-v for w,v in zip(W,Ws)]
    sig=-sum([z*z for z in Z],P())
    norm=mat(s.diag(1,1,1,2,2,2).tolist());t=[p(1),p(1),p(1),P(),P(),P()]
    F=[[P()for _ in range(6)]for _ in range(3)]
    for i in range(3):F[i][i]=Z[i]
    for k,(i,j) in enumerate(it.combinations(range(3),2),3):F[i][k]=Z[j];F[j][k]=Z[i]
    zf=mul([Z],F)[0]
    # H_scaled=1/4[-s² P+s² t t^T+2 F_s^T F_s−t(s^T F_s)−...]
    H=scale(norm,-sig);H=sadd(H,scale(outer(t,t),sig));H=sadd(H,scale(mul(transpose(F),F),-2));H=sadd(H,outer(t,zf));H=sadd(H,outer(zf,t));return scale(H,s.Rational(1,4))
def certify(g):
    W,Ws,C,L=transforms();H=assemble(g);K=simp(mul(mul(star(L),H),L))
    FP=expectedFP(W,Ws);exp=[row+[P()]for row in FP]+[[P()for _ in range(6)]+[p(-s.Rational(1,2))]]
    D=ssub(K,exp);D=simp(D);assert count(D)==0
    # Gauge vertices with physical lower displacement covector. q variation is 2(w^d−w^-d)d·u.
    G=[[(mon(d)-mon(tuple(-j for j in d)))*2*j for j in d]for d in Dlist()]
    assert count(simp(mul([C],G)))==0
    # actual endpoint lapse curvature density, w^d phase of edge midpoint
    Cd=[(mon(d)+mon(tuple(-j for j in d)))* (s.Matrix(d).T*g*s.Matrix(d))[0]for d in Dlist()]
    Srow=mul(mul([Cd],H),L)[0]
    # effective b(k) has g_ii and g_ij cos(a_i+a_j)
    b=[p(g[i,i])for i in range(3)]
    b += [(W[i]*W[j]+Ws[i]*Ws[j])*(g[i,j]/2)for i,j in it.combinations(range(3),2)]
    # reduced Srow = 2 b^T FP; optical scalar source may remain before algebraic elimination
    assert count(simp([[a-2*c for a,c in zip(Srow[:6],mul([b],FP)[0])]]))==0
    # optical source is -1/2 times the transformed endpoint-lapse component; record nonzero if g sheared
    return dict(assembled_coefficients=count(H),factorized_coefficients=count(K),scalar_coefficients=count([Srow[:6]]),optical_lapse_coefficients=len(Srow[-1]),zero_identity_coefficients=count(D))
def Dlist():return D
def main():
    modes=[("Euclidean",s.eye(3)),("native",s.eye(3)-s.ones(3)/4),("anisotropic",s.diag(2,3,5)),("sheared",s.Matrix([[2,s.Rational(1,5),s.Rational(1,10)],[s.Rational(1,5),1,s.Rational(3,10)],[s.Rational(1,10),s.Rational(3,10),s.Rational(7,5)]]))]
    out=[]
    for name,g in modes:
        r=certify(g);out.append(dict(name=name,metric=str(g),**r));print(name,r,flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(cases=out),indent=2)+'\n')
if __name__=='__main__':main()
