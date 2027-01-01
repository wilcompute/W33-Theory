from pencil import *
import math
def matrix(m):
    M=np.zeros((2*m+1,2*m+1),object)
    for k in range(-m,m+1):
        for i in range(m+k+1):
            for j in range(m-k+1):
                M[i+j,k+m]+=(-1)**j*math.comb(m+k,i)*math.comb(m-k,j)
    return M
def act(P,A,i):
    return np.moveaxis(np.tensordot(A,P,axes=(1,i)),0,i)
def build(f,m,w):
    P=np.zeros((2*m+1,)*4,object)
    for k,val in f.items():
        P[tuple(x+m for x in k[:3])+(sum(k[6:]),)]+=val*math.prod(a**b for a,b in zip(w,k[3:]))
    assert np.array_equal(P,P[::-1,::-1,::-1,::-1])
    for i in range(4):P=act(P,matrix(m),i)
    for k in np.ndindex(P.shape):
        if sum(k)%2:assert P[k]==0
        P[k]*=(-1)**(sum(k)//2)
    return P
def box(P,num,den):
    n=len(P)-1
    A=np.array([[math.comb(n-j,i-j)*num**j*den**(n-j) if i>=j else 0 for j in range(n+1)] for i in range(n+1)],object)
    return act(P,A,3)
import sympy as sp
def prove(name,m,H,limit):
    f=polynomial(m,H)
    P=build(f,m,[1,3,2,3,1,2])
    if name=='pair':P=P[::-1,::-1]
    u=sp.symbols('u')
    edge=sum(x*u**i for i,x in enumerate(P[0,0,0]))
    roots=[(a,b) for (a,b),q in sp.intervals(edge,eps=sp.Rational(1,10**25)) if a>0]
    a,b=min(roots)
    assert b<sp.Rational(limit,10000) and P[0,0,0,0]>0
    # exact positive cone decomposition
    Q=box(P,limit,10000)
    N=2*m
    A=np.array([[math.comb(N-j,i-j) if i>=j else 0 for j in range(N+1)] for i in range(N+1)],object)
    for k in np.ndindex(Q.shape[:3]):
        if len(set(j%2 for j in k))>1:assert not Q[k].any()
    margin=[]
    for sign in (-1,1):
        for bits in it.product(range(2),repeat=3):
            D=Q.copy()
            D[1::2]*=sign
            if not any(bits):D[0,0,0]=0
            for i,bit in enumerate(bits):D=act(D,A[:,::-1] if bit else A,i)
            for l in range(N+1):
                if D[1,1,1,l]<0:
                    # absorb the xyz monomial into x² and y²z²
                    ratio=sp.Rational(D[1,1,1,l]**2,4*D[2,0,0,l]*D[0,2,2,l])
                    assert 0<ratio<1
                    margin.append(float(ratio))
                    D[1,1,1,l]=0
            assert D.min()>=0,(name,bits,sign,np.argwhere(D<0)[:3])
            for k in it.product((0,N),repeat=3):
                if any(bits) or any(k):assert D[k].min()>0
    # curvature of squared chord g² with respect to momentum squared
    slopes=[]
    for i in range(3):
        coeff=P[tuple(2*int(i==j) for j in range(3))]
        assert np.all(Q[tuple(2*int(i==j) for j in range(3))]>0)
        slopes.append(float((-2*u*sum(x*u**j for j,x in enumerate(coeff))/((1+u*u)**2*sp.diff(edge,u))).subs(u,a)))
    assert sp.gcd(edge,sp.diff(edge,u)).subs(u,a)!=0
    assert sp.count_roots(sp.diff(edge,u),a,b)==0 and sp.diff(edge,u).subs(u,a)<0
    return dict(terms=len(f),edge=str(sp.factor(edge)),root=[str(a),str(b)],gap=float(a/sp.sqrt(1+a*a)),slopes=slopes,max_absorption=max(margin,default=0))
if __name__=='__main__':
    out={}
    for name,m,H,limit in [('four',5,{k:t[k[0]]@t[k[1]] for k in R},261),('five',6,R,3),('pair',6,T,380)]:
        out[name]=prove(name,m,H,limit)
        print(name,out[name],flush=True)
    (p/'cert.json').write_text(json.dumps(out,indent=1)+'\n')
