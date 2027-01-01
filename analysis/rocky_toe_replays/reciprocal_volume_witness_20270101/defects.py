import sympy as s
import json
from pathlib import Path
I=s.eye(4); G=I-s.ones(4); E=[I[:,i] for i in range(4)]
def reflect(i):
    M=G.inv()
    return I-2*M[:,i]*E[i].T/M[i,i]
def key(v): return tuple(v)
def det(v): return abs(s.det(s.Matrix.hstack(*v)))
def volume(v): return det([r/sum(r) for r in v])
def gram(v):
    A=s.Matrix.hstack(*v)
    return A.T*G*A
stats=[]
for i in (2,3):
    R=reflect(i)
    assert R*R==I and R.T*G*R==G
    v=R*E[i]
    face=[E[j] for j in range(4) if j!=i]
    new=[[face[j],face[k],E[i],v] for j,k in ((0,1),(0,2),(1,2))]
    assert sum(volume(t) for t in new)==volume(E)+volume(face+[v])==s.Rational(3,2)
    for t in new:
        K=gram(t); M=K.inv()
        assert all(x==0 for x in K.diagonal())
        assert sum(int(bool(M[j,k]>0)) for j in range(4) for k in range(j+1,4))==2
        assert list(M*s.ones(4,1))==[1,1,-1,-1]
    stats.append({'face_opposite':i,'reflected_ray':list(map(int,v)),'defect_tetra_volume':'1/2','negative_base_edges_per_tetra':2})
# The two neighbors of the original simplex have disjoint interiors:
# coordinate i is strictly negative in its reflected neighbor, every other coordinate nonnegative.
for i in (2,3):
    v=reflect(i)*E[i]
    assert v[i]<0 and all(v[j]>=0 for j in range(4) if j!=i)
D,a,b,t,z=s.symbols('D a b t z', positive=True)
B=s.Matrix([[0,a,b],[a,D,0],[b,0,D]])
z0=B.charpoly().gen; assert s.factor(B.charpoly().as_expr()-(z0-D)*(z0*z0-D*z0-a*a-b*b))==0
f=lambda x:(D-s.sqrt(D*D+4*x))/2
gap=f(t*t*(a*a+b*b))-f(t*t*a*a)-f(t*t*b*b)
assert s.simplify(s.series(gap,t,0,6).removeO().coeff(t,4))==2*a*a*b*b/D**3
fraction=lambda x:(1-D/s.sqrt(D*D+4*x))/2
out={'geometry':stats,'symbolic_linked_energy':str(gap),'series':str(s.expand(s.series(gap,t,0,8).removeO())+s.Order(t**8,t)),
     'example_D_1_a_b_1over5':{'linked_energy':float(gap.subs({D:1,a:s.Rational(1,5),b:s.Rational(1,5),t:1})),
     'blocked_defect_probability':float(fraction(s.Rational(2,25)).subs(D,1))}}
Path(__file__).with_name('defects.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
