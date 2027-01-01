"""Exact scalar orbit traces in ambient mixed-anomaly-repaired symplectic monads."""
import itertools as it,json
from collections import Counter
from pathlib import Path
import sympy as s
P=Path(__file__).resolve().parent
x=s.symbols('x0:5');a,b,c,d=x[1:];t,A,B=s.symbols('t A B')
src=[s.sympify(v)for v in json.loads((P/'source_aligned.json').read_text())['cubics']]
AA={(1,2):-3*a*b-3*d*d-2*t*d*d,(1,3):-c*d-(s.Rational(3,2)*t+t*t)*a*a,(1,4):-2*b*d+3*c*c+s.Rational(4,3)*t*c*c,(2,3):3*b*d-c*c,(2,4):-a*d+2*b*c,(3,4):-2*a*c+2*b*b}
f5=src[4]+(5*t-t*t)*a*a*d
f=[s.expand(sum((AA[i,j]*x[j] if i<j else -AA[j,i]*x[j]) for j in range(1,5) if j!=i)) for i in range(1,5)]+[f5]
assert all(s.expand(f[i].subs(t,0)-src[i])==0 for i in range(5))
pairs=list(it.combinations(range(5),2));p=dict(zip(pairs,s.symbols('p01 p02 p03 p04 p12 p13 p14 p23 p24 p34')))
Psub={x[i]:p[0,i]for i in range(1,5)}
DV=s.expand(f5.subs(Psub,simultaneous=True)+sum(v.subs(Psub,simultaneous=True)*p[k]for k,v in AA.items()))
def pl(U,V):return {p[i,j]:U[i]*V[j]-U[j]*V[i]for i,j in pairs}
def pdet(i,j):
    if i==j:return s.Integer(0)
    return p[i,j]if i<j else -p[j,i]
def determinant(k,X,Y,sub):
    m=len(X)
    # Choosing repeated-coordinate scaling 7 on Y matches the previous native comparator.
    weights=[7 if i in X else 1 for i in Y]
    w=[s.expand(sum(weights[j]*pdet(X[i],Y[j])for i,j in it.product(range(m),repeat=2)if i+j==n).subs(sub,simultaneous=True))for n in range(2*m-1)]
    return s.expand(s.Matrix(k,k,lambda i,j:w[k+m-2-i-j]if 0<=k+m-2-i-j<len(w)else 0).det(method='domain-ge'))
K=s.QQ.cyclotomic_field(5);z=K.unit
qq=1-s.Rational(27,4)*t**3-t**4/6
def cyclotomic(poly,mu,nu):
    return sum((K.convert(cf)*(-z**mu)**i*(-z**nu)**j for (i,j),cf in s.Poly(poly,A,B).terms()),K.zero)
def tracepoly(poly,ia,ib):
    # Average over all phase pairs, with A^5=-q^-ia,B^5=-q^-ib.
    return s.factor(sum(cf*(-1)**((i+j)//5)*qq**(-(i*ia+j*ib)//5)*t**m for (m,i,j),cf in s.Poly(poly,t,A,B).terms()if i%5==j%5==0))
cs=json.loads((P/'equivariance.json').read_text())
scenarios=[dict(name='original',bands=[dict(k=7,X=[0,1,2],Y=[3,4,0])],char=1)]
for a in cs['rank4_stable_candidates']:scenarios.append(dict(name='rank4_'+''.join(map(str,a['X']))+'_'+''.join(map(str,a['Y'])),bands=[a],char=0))
scenarios.append(dict(name='split_rank2',bands=cs['first_rank2_pair'],char=0))
rows=[]
for case in scenarios:
    total=s.Integer(0);counts=Counter();traces=[]
    for missing in range(5):
        i,*rest=sorted(set(range(5))-{missing})
        for j in rest:
            k,l=sorted(set(rest)-{j});U=[0]*5;V=U.copy();U[i]=1;U[j]=A;V[k]=1;V[l]=B
            sub=pl(U,V)
            vd=s.expand(DV.subs(sub,simultaneous=True));hd=s.expand(s.prod(determinant(c['k'],c['X'],c['Y'],sub)for c in case['bands']))
            pd=s.expand(vd*hd)
            chars={((j-i)*a0+(l-k)*b0)%5 for (a0,b0),cf in s.Poly(pd,A,B).terms()if cf}
            assert chars.issubset({case['char']}),(case['name'],chars)
            seen=set();casecount=Counter()
            for mu,nu in it.product(range(5),repeat=2):
                if (mu,nu)in seen:continue
                orbit=[((mu+r*(j-i))%5,(nu+r*(l-k))%5)for r in range(5)]
                seen.update(orbit)
                vals=[cyclotomic(pd.subs(t,0),m,n)for m,n in orbit]
                assert all(vals[r]==z**(r*case['char'])*vals[0]for r in range(5))
                casecount[(bool(cyclotomic(vd.subs(t,0),mu,nu)),bool(cyclotomic(hd,mu,nu)))]+=1
            counts.update(casecount)
            tr=tracepoly(pd,int(j==4),int(l==4));total+=5*tr
            if tr!=0:traces.append(dict(missing=missing,pairs=[[i,j],[k,l]],quotient_trace=str(5*tr)))
    total=s.factor(total)
    # The physical Jacobian for all pair lines =5^6 psi²; this is numerator only.
    # For the original non-scalar case, trace is a formal lift average (zero).
    rows.append(dict(name=case['name'],band_specs=[{k:c[k]for k in ('k','X','Y')}for c in case['bands']],character=case['char'],joint_counts={str(k):v for k,v in counts.items()},quotient_75_weighted_trace_numerator=str(total),at_t0=str(total.subs(t,0)),derivative0=str(s.diff(total,t).subs(t,0)),nonzero_family_traces=traces))
    print(case['name'],rows[-1]['joint_counts'],total,flush=True)
(P/'scalar_lines.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf8')
