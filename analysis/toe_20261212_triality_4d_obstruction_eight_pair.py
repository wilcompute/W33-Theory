"""Four-dimensional two-loop gauge obstruction and improved N=8 global positivity."""
import sympy as s,json
from pathlib import Path
n,m=s.symbols('n m',nonnegative=True);R=s.Rational
A=s.Matrix([[105*n-R(13,4),-R(48,5)],[-R(9,2),16*n+R(72,5)]])
# beta_g=-g^3/(16pi^2)[b0+b1*g²/(16pi²)+Y4/(16pi²)]
# Weyl index 30N, C_F=15/2; real scalars T=(1,54), C=(7/2,27/2).
b0=(77-120*n)/6;b1=R(34,3)*36-(20+15)*30*n-(2+7)-(2+27)*54
assert b1==-1167-1050*n
rows=[]
for act in [(),(0,),(1,),(0,1)]:
 q=s.zeros(2,1)
 if act:
  for i,x in zip(act,A.extract(act,act).inv()*s.ones(len(act),1)*45):q[i]=x
 D=s.factor(n*R(15,56)*(840*q[0]+1792*q[1]));b=s.factor(b1+D)
 num,den=s.fraction(s.factor(-b.subs(n,m+1)))
 assert all(c>0 for c in s.Poly(num,m).all_coeffs()) and all(c>0 for c in s.Poly(den,m).all_coeffs())
 rows.append(dict(active=act,Yukawa_over_g2=list(map(str,q)),Y4_over_g2=str(D),effective_b1=str(b),positive_coefficients_after_shift=True))
data=Path(__file__).resolve().parents[1]/'data'
j=json.loads((data/'toe_20261212_exact_gauge_quartic_certificate.json').read_text(encoding='utf-8-sig'))
cert=next(x for x in j['root_certificates'] if x['n']==8)
x=s.Matrix(list(map(R,cert['exact_center'])))
change=s.Matrix([['1','0','2/5','11/50','0','0','14/125','11/125'],
 ['3/10','1','4/25','31/500','3/10','9/100','71/2500','93/5000'],
 ['0','0','1','3/5','0','0','11/25','9/25'],['0','0','0','1','0','0','4/5','6/5'],
 ['0','0','0','1/10','1','3/5','1/25','3/50'],['0','0','0','0','0','1','0','0'],
 ['0','0','0','0','0','0','1','0'],['0','0','0','0','0','0','0','1']]).applyfunc(R)
h=change*x;k=-h[7];assert k>0
h[6]-=2*k/3;h[5]-=k/42;h[7]+=k
# For symmetric tracefree H and unit t=e0:
# b=H000²+3||H00a||²+3||H0ab||²+||Habc||²,
# C²=H000²+2||H00a||²+||H0ab||².
# ||H0ab||²>=H000²/7, hence C²<=4b/5 (sharp).
p=R(-433,10**9);q=R(469,10**9);u=R(1414,10**9)
M=s.Matrix([[h[6],h[3]/2,p],[h[3]/2,h[2]-2*p+u,h[0]/2],[p,h[0]/2,q]])
S=s.Matrix([[h[5]+h[6]/8,(h[4]+p/4-R(4,5)*u)/2],[(h[4]+p/4-R(4,5)*u)/2,h[1]-7*q/8]])
margin=R(30,10**9);mins=[]
for G in [M,S]:
 G=G-margin*s.eye(G.rows);ds=[G[:i,:i].det() for i in range(1,G.rows+1)]
 assert all(v>0 for v in ds);mins.append(list(map(str,ds)))
lower=margin/(R(1,160)**2+R(9,800)**2)-R(1,10**8)
assert lower>0
out=dict(b0=str(b0),b1=str(b1),nullclines=rows,perturbative_4d_nonzero_gauge_fixed_point=False,
 eight_pair_global_certificate=dict(sharp_contraction_bound='||H(t,.,.)||^2 <= 4||H||^2||t||^2/5',curvature_coefficient=str(k),Cauchy_coefficient=str(u),
 M=[[str(v) for v in M.row(i)] for i in range(3)],S=[[str(v) for v in S.row(i)] for i in range(2)],shifted_principal_minors=mins,
 exact_global_lower_bound=str(lower),global_lower_bound=float(lower),root_ball_radius=1e-8,stability_lower=cert['stability_lower']),
 scope='two-loop gauge/one-loop Yukawa in 4D, real flavor-symmetric ansatz; bounded 4-epsilon root using previous exact root-ball certificate; no all-loop no-go')
(data/'toe_20261212_triality_4d_obstruction_eight_pair.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
