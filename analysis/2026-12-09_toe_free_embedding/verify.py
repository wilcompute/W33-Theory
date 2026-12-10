"""Exact algebraic verifier for a free Lorentzian embedding comparator.
Run: python verify.py (requires sympy). No repository imports.
"""
import itertools as it
import json
import sympy as s

n=4
eta=s.diag(-1,1,1,1)
pairs=list(it.combinations_with_replacement(range(n),2))
e=[s.eye(n)[:,i] for i in range(n)]
k=e+[e[i]+e[j] for i,j in it.combinations(range(n),2)]
S=sum((v*v.T for v in k),s.zeros(n))
a=s.Rational(1,4)
M=eta-a*a*S
minors=[s.Integer(1)]+[M[:j,:j].det() for j in range(1,n+1)]
pivots=[minors[j+1]/minors[j] for j in range(n)]
assert sum(bool(x<0) for x in pivots)==1 and sum(bool(x>0) for x in pivots)==3
# Equivalent ambient flat metric diag(M,I20). Rotate each circle's frame.
ambient=s.diag(M,s.eye(20))
J=s.zeros(24,4); J[:4,:]=s.eye(4)
B={p:s.zeros(24,1) for p in pairs}
for i,v in enumerate(k):
    J[4+2*i,:]=a*v.T
    for mu,nu in pairs: B[mu,nu][5+2*i]=-a*v[mu]*v[nu]
assert J.T*ambient*J==eta
assert all(J.T*ambient*b==s.zeros(4,1) for b in B.values())
F=s.Matrix.hstack(*B.values())
assert F.rank()==10
assert s.Matrix.hstack(J,F).rank()==14
b=lambda i,j:B[tuple(sorted((i,j)))]
gauss=0
for i,j,l,m in it.product(range(n),repeat=4):
    assert (b(i,l).T*ambient*b(j,m)-b(i,m).T*ambient*b(j,l))[0]==0
    gauss+=1
R=s.Matrix([[2*a*v[i]*v[j] for v in k] for i,j in pairs]); assert R.det()!=0
for p in pairs:
    h={q:s.Integer(q==p) for q in pairs}
    f=[(h[i,i]-sum(h[tuple(sorted((i,j)))] for j in range(n) if i!=j))/(2*a) for i in range(n)]
    f += [h[i,j]/(2*a) for i,j in it.combinations(range(n),2)]
    assert R*s.Matrix(f)==s.Matrix([h[q] for q in pairs])
def flatten(h):return s.Matrix([h[i,j] for i,j in pairs])
def tensor(z):return s.Matrix(n,n,lambda i,j:z[pairs.index(tuple(sorted((i,j))))])
def einstein(p,h):
    q=eta*p; p2=(p.T*q)[0]; tr=s.trace(eta*h); ph=h*q; php=(q.T*h*q)[0]
    return (p2*h-p*ph.T-ph*p.T+p*p.T*tr+eta*(php-p2*tr))/2
ranks={}
for label,p in [('timelike',s.Matrix([1,0,0,0])),('spacelike',s.Matrix([0,1,0,0])),('null',s.Matrix([1,0,0,1]))]:
    E=s.Matrix.hstack(*[flatten(einstein(p,tensor(s.eye(10)[:,j]))) for j in range(10)])
    G=s.Matrix.hstack(*[flatten(p*v.T+v*p.T) for v in e])
    assert E*G==s.zeros(10,4) and G.rank()==4
    assert (E*R).rank()==E.rank()
    D=s.Matrix([[v[i]*v[j]*(1 if i==j else 2) for i,j in pairs] for v in k]); assert D.det()!=0
    ranks[label]={'einstein_rank':E.rank(),'gauge_rank':4,'physical_symbol_kernel':10-E.rank()-4}
assert [ranks[x]['physical_symbol_kernel'] for x in ranks]==[0,0,2]
p=s.Matrix([1,0,0,1]); plus=s.diag(0,1,-1,0); cross=s.zeros(4); cross[1,2]=cross[2,1]=1
G=s.Matrix.hstack(*[flatten(p*v.T+v*p.T) for v in e]); assert s.Matrix.hstack(G,flatten(plus),flatten(cross)).rank()==6
assert einstein(p,plus)==s.zeros(4) and einstein(p,cross)==s.zeros(4)
vars=s.symbols('h:10'); H=tensor(vars); constraints=[]
for i,j in it.combinations(range(4),2):
    L=s.zeros(4); L[i,j]=1; L[j,i]=-eta[i,i]*eta[j,j]
    assert L.T*eta+eta*L==s.zeros(4)
    constraints+=list(L.T*H+H*L)
C,_=s.linear_eq_to_matrix(constraints,vars);assert C.rank()==9
assert C*flatten(eta)==s.zeros(C.rows,1)
q=[(v.T*eta*v)[0] for v in k]
mean_curvature_sq=a*a*sum(x*x for x in q)
assert mean_curvature_sq==1
frequency_checks={}
for w in [s.Rational(1,2),s.Integer(1),s.Integer(2),s.Integer(4)]:
    radius=a/w
    assert radius*w==a
    assert (w*R).rank()==10
    frequency_checks[str(w)]=str(w*w*mean_curvature_sq)
assert eta[0,0]*eta[1,1]-eta[0,1]**2==-1
out={'ambient_dimension':24,'ambient_signature_negative_positive':[1,23],'tangent_rank':4,'second_fundamental_rank':F.rank(),'combined_rank':14,'normal_dimension':20,'metric_invisible_normal_dimension':10,'residual_metric':str(M),'LDL_pivots':[str(x) for x in pivots],'metric_response_determinant':str(R.det()),'gauss_component_checks':gauss,'inverse_basis_checks':10,'einstein_symbol':ranks,'TT_radial_plus':[str(x) for x in R.inv()*flatten(plus)],'TT_radial_cross':[str(x) for x in R.inv()*flatten(cross)],'lorentz_invariant_symmetric_form_dimension':10-C.rank(),'mean_curvature_squared':str(mean_curvature_sq),'frequency_scaled_mean_curvature_squared':frequency_checks,'scope':'supplied flat Lorentzian carrier and induced Einstein-Hilbert action; no microscopic selection or quantum gravity'}
print(json.dumps(out,indent=2))
