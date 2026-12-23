"""Primary nilpotent block of the ternary torus, exact rank over F3."""
from finite_ternary_helicity import *
a,b,c=sp.symbols('a b c')
def rank_local(M,m):
    dims=(3*m,m,m); N=math.prod(dims);pts=list(product(*(range(q) for q in dims)))
    cols=[]
    for j in range(M.cols):
        col=[]
        for i in range(M.rows):
            for ex,v in sp.Poly(M[i,j].subs(dict(zip(p,[a,b-a,c+a]))).expand(),a,b,c).terms():
                if v%3 and all(x<q for x,q in zip(ex,dims)):col.append((i,ex,int(v)%3))
        cols.append(col)
    piv={}
    for col in cols:
        for t in pts:
            A=B=0
            for i,e,v in col:
                x,y,z=(q+r for q,r in zip(t,e))
                if x>=dims[0] or y>=dims[1] or z>=dims[2]:continue
                bit=((x*m+y)*m+z)+i*N
                if v==1:A|=1<<bit
                else:B|=1<<bit
            while A or B:
                h=(A|B).bit_length()-1
                if h not in piv:
                    if(B>>h)&1:A,B=B,A
                    piv[h]=(A,B);break
                C,D=piv[h]
                if(A>>h)&1:C,D=D,C
                U=A|B; V=C|D
                A,B=(A&~V)|(C&~U)|(B&D),(B&~V)|(D&~U)|(A&C)
    return len(piv)
