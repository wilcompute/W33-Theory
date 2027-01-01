"""Rational BCC quotient and lift ambiguity audit in the Pass 13197 convention."""
from branch import run,M,coeff,x,s,it,json,Path
def test(seed):
    data,f,Q,B,ch=run(seed,1)
    # polynomial base locus test via Groebner
    gb=s.groebner(f+[Q],*x,order='grevlex',domain=s.QQ_I)
    assert gb.is_zero_dimensional
    S=[]
    for i,j in it.combinations(range(5),2):
        v=[0]*5;v[i]=f[j];v[j]=-f[i];S.append(v)
    T=sum([M(3,c) for c in range(5)],[])
    for m in sum([M(2,c) for c in range(5)],[]):S.append([a*m for a in x]+[0])
    assert s.Matrix([sum([coeff(b,T) for b in v],[]) for v in S]).rank()==20
    assert s.Matrix([coeff(b,T) for b in f]).rank()==5
    out={}
    for name,i,j in [('QQQL',0,0),('uude',3,2)]:
        q=(i+j)%5
        T=M(6,q)
        labels=[(n,m) for n,c in enumerate(ch+[0]) for m in M(3 if n<5 else 1,q-c)]
        A=s.Matrix([coeff((f+[Q])[n]*m,T) for n,m in labels]).T
        R,piv=A.rref()
        assert len(piv)==len(T)
        inverse=A[:,list(piv)].inv()
        def lift(v):
            a=inverse*s.Matrix(coeff(v,T))
            w=s.zeros(len(labels),1)
            for k,l in enumerate(piv):w[l]=a[k]
            assert (A*w).applyfunc(s.expand)==s.Matrix(coeff(v,T))
            return w
        c=(q+i)%5
        spaces=[M(6,c-z) for z in ch]
        def vec(F):return sum([coeff(b,L) for b,L in zip(F,spaces)],[])
        rows=[]
        for a,b in it.combinations(range(5),2):
            for m in M(3,c-ch[a]-ch[b]):
                z=[0]*5
                z[b]=m*f[a];z[a]=-m*f[b]
                rows.append(vec(z))
        for m in M(5,c-1):rows.append(vec([v*m for v in x]+[0]))
        for a in range(5):
            for m in M(1,c-ch[a]):
                z=[0]*5;z[a]=m*Q
                rows.append(vec(z))
        W=s.Matrix(rows)
        N=W.to_DM().to_field().nullspace().to_Matrix().T
        def red(w,h):
            return s.Matrix([vec([sum(t*m*h for t,(k,m) in zip(w,labels) if k==a) for a in range(5)])])*N
        y=[red(lift(a*b),d)-red(lift(d*b),a) for a,d in it.combinations(B[i],2) for b in B[j]]
        amb=[red(v,h) for v in A.nullspace() for h in B[i]]
        out[name]=dict(room=N.cols,rank=s.Matrix.vstack(*y).applyfunc(s.expand).rank(),ambiguity=s.Matrix.vstack(*amb).applyfunc(s.expand).rank() if amb else 0,tests=len(y))
        print(name,out[name],flush=True)
    return out
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(test(2),indent=1)+'\n')
