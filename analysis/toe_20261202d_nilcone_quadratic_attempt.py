"""Certify an explicit global anisotropic quadratic on the reduced sl3 nilcone."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import sympy as s,itertools,json,random
x=s.symbols('x0:8')
E=[]
for i,j in itertools.product(range(3),repeat=2):
    if i!=j:
        a=s.zeros(3);a[i,j]=1;E.append(a)
E.extend([s.diag(1,-1,0),s.diag(0,1,-1)])
M=sum((a*z for a,z in zip(E,x)),s.zeros(3));G=s.Matrix(8,8,lambda i,j:s.trace(E[i]*E[j]))
rng=random.Random(20261202);Q=s.zeros(8)
for i in range(8):
    for j in range(i,8):Q[i,j]=Q[j,i]=rng.randrange(-7,8)
assert Q.det()%101
W=(s.Matrix(x).T*Q*s.Matrix(x))[0]
# Gradient in trace pairing: 2 G^-1 Q x, clear denominators.
v=6*G.inv()*Q*s.Matrix(x);B=sum((a*z for a,z in zip(E,v)),s.zeros(3))
comm=M*B-B*M
eq=[s.expand(e) for e in comm]+[s.expand(s.trace(M*M)),s.expand(s.trace(M*M*M)),s.expand(W)]
rows=[]
for i in range(8):
    z=[a for j,a in enumerate(x) if j!=i]
    f=[a.subs(x[i],1) for a in eq]
    gb=s.groebner(f,*z,modulus=101,order='grevlex',method='f5b')
    unit=len(gb.polys)==1 and gb.polys[0].as_expr()==1
    row=dict(chart=i,unit_ideal=unit,basis_count=len(gb.polys));rows.append(row)
    print('CHART',json.dumps(row),flush=True)
    if not unit:break
print('RESULT '+json.dumps(dict(Q=[[int(Q[i,j]) for j in range(8)] for i in range(8)],det=int(Q.det()),prime=101,rows=rows,all_unit=len(rows)==8 and all(r['unit_ideal'] for r in rows),scope='Critical on every nonzero nilpotent orbit iff [M,grad W]=0; homogeneous W=0 necessary by Euler. Projective closed locus. Unit charts mod101 imply no complex nonzero critical point by properness over Z_(101). This is reduced classical quotient, not quantum vacuum.')),flush=True)
