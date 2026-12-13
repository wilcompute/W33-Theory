"""Local two-derivative obstruction for scale-free Fisher metric and spatial gauge."""
import sympy as s,json
from pathlib import Path
q=s.Matrix(s.symbols('q0:3'));I=s.eye(3);a,b,c=s.symbols('a b c');r=q.dot(q)
def tf(h):return h-I*s.trace(h)/3
def gauge(x):return tf(q*x.T+x*q.T)
def K(h):
 return a*r*h+b*tf(q*(h*q).T+(h*q)*q.T)
# Rotationally invariant parity-even two-derivative operator on Sym0² R3
# has only a,b (trace h=0). Exact Ward forces both vanish.
eq=[]
for x in I.columnspace():eq+=list(K(gauge(x)).applyfunc(s.expand))
co=[]
for x in eq:co.extend(s.Poly(x,*q).coeffs())
sol=s.linsolve(co,(a,b));assert sol==s.FiniteSet((0,0))
# The 4th-order TT projection is polynomial, since denominators cancel.
P=I-q*q.T/r
def TT(h):return P*h*P-P*s.trace(P*h)/2
H=[s.diag(1,-1,0),s.diag(0,1,-1)]
for i,j in [(0,1),(0,2),(1,2)]:
 h=s.zeros(3);h[i,j]=h[j,i]=1;H.append(h)
for x in I.columnspace():assert TT(gauge(x)).applyfunc(s.simplify)==s.zeros(3)
for h in H:
 t=(r*r*TT(h)).applyfunc(s.cancel)
 assert all(s.denom(v)==1 for v in t)
 # q² times projection still has nonpolynomial entries for generic h.
assert any(s.denom(s.cancel(r*TT(h)[i,j]))!=1 for h in H for i in range(3) for j in range(3))
# Exact rank at q=(1,2,3), TT image dim2, gauge dim3.
vals=dict(zip(q,[1,2,3]));C=s.Matrix.hstack(*[(TT(h).subs(vals)).reshape(9,1) for h in H])
G=s.Matrix.hstack(*[gauge(x).subs(vals).reshape(9,1) for x in I.columnspace()])
assert C.rank()==2 and G.rank()==3
# Standard local conformal compensator h_trace restores ordinary FP:
# traceless variation = tf(q xi+xi q), trace variable transforms 2 q.xi.
# Thus normalization's scale-null coordinate cannot simply be discarded
# if one demands local 2-derivative full spatial diffeo symmetry.
out=dict(parity_even_two_derivative_Ward_solution=['0','0'],TT_polynomial_minimum_order=4,TT_rank=C.rank(),traceless_gauge_rank=G.rank(),
 scope='Exact rotationally invariant parity-even polynomial spatial quadratic kernel on traceless symmetric 3x3 field alone, full trace-projected spatial diffeomorphism linear gauge. No nonzero 2-derivative operator in this ansatz; 4th-order TT kernel exists. Does not forbid compensators, nonlocal kernels, lapse/shift constraints, Lorentzian full fields, or different gauge symmetries.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_Fisher_traceless_Ward_nogo.json').write_text(json.dumps(out,indent=2))
