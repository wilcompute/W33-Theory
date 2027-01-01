"""Explicit extra conjugate 27 from a new stable equivariant three-term monad."""
import sympy as s,itertools as it,math,json
from pathlib import Path
Z=s.symbols('z0:5');z0,z1,z2,z3,z4=Z;Q=sum(z**5 for z in Z)
def mons(d,n=5):
 if n==1:yield (d,);return
 for a in range(d+1):
  for p in mons(d-a,n-1):yield (a,)+p
def w(m):return sum(i*a for i,a in enumerate(m))%5
def mon(m):return math.prod(z**a for z,a in zip(Z,m))
BD=[0,0,1,1,1,1,1];BC=[1,2,0,1,2,3,4];CC=[0,1,2];assert sum(BC)%5==sum(CC)%5
g=s.Matrix([z1,z2,z0**2+7*z1*z4+7*z2*z3,8*z0*z1+9*z2*z4+5*z3**2,8*z0*z2+5*z1**2+7*z3*z4,9*z0*z3+4*z1*z2+6*z4**2,3*z0*z4+5*z1*z3+3*z2**2])
F=s.Matrix([[47*z0*z4-40*z1*z3-47*z2**2,-121*z0*z3+2*z1*z2+9*z4**2,0,-7*z4,5*z3,9*z2,3*z1],[938*z0**2-190*z1*z4-1995*z2*z3,984*z0*z4+175*z1*z3-630*z2**2,70*z1,-126*z0,-60*z4,70*z3,210*z2],[-22*z0*z1-623*z2*z4-280*z3**2,81*z0**2+56*z1*z4-567*z2*z3,63*z2,14*z1,-18*z0,0,42*z3]])
assert all(s.expand(x)==0 for x in F*g)
for j,p in enumerate(g):
 assert all(sum(m)==BD[j]+1 and w(m)==BC[j] for m,c in s.Poly(p,*Z).terms()if c)
for i,j in it.product(range(3),range(7)):
 assert all(sum(m)==2-BD[j] and w(m)==(CC[i]-BC[j])%5 for m,c in s.Poly(F[i,j],*Z).terms()if c)
def empty(polys):
 out=[]
 for z in Z:
  G=s.groebner([f.subs(z,1) for f in [*polys,Q]],*[w for w in Z if w!=z],modulus=101,order='grevlex')
  assert len(G.polys)==1 and G.polys[0].as_expr()==1;out.append(1)
 return out
gcert=empty(list(g));fcert=empty([s.expand(F[:,cols].det())for cols in it.combinations(range(7),3)])
cols=[(j,m)for j,d in enumerate(BD)for m in mons(d)];outs=[(i,m)for i in range(3)for m in mons(2)];index={v:i for i,v in enumerate(outs)}
M=s.zeros(len(outs),len(cols))
for k,(j,m) in enumerate(cols):
 for i in range(3):
  for n,x in s.Poly(F[i,j]*mon(m),*Z).terms():
   if x:M[index[i,n],k]=x
assert M.rank()==27
chB=[(BC[j]-w(m))%5 for j,m in cols];chC=[(CC[i]-w(m))%5 for i,m in outs]
assert all(chC[i]==chB[j]for i,j in it.product(range(len(outs)),range(len(cols)))if M[i,j])
H=[]
for t in range(5):
 ii=[i for i,x in enumerate(chC)if x==t];jj=[j for j,x in enumerate(chB)if x==t];r=M.extract(ii,jj).rank();assert r==len(jj);H.append(len(ii)-r)
Hdual=[1]*5
for c in BC[:2]:Hdual[(-c)%5]-=1
assert H==[4,3,3,4,4] and Hdual==[1,1,1,0,0] and all(H[(-t)%5]-Hdual[t]==3 for t in range(5))
c1=sum(BD)-sum([2]*3)+1;c2=(12+1-sum(x*x for x in BD))//2;c3=(sum(x**3 for x in BD)-24+1)//3
assert (c1,c2,c3)==(0,4,-6)
out=dict(g=list(map(str,g)),f=[[str(x)for x in r]for r in F.tolist()],composition_zero=True,injective_chart_certificates=gcert,surjective_chart_certificates=fcert,H0_map_rank=27,H0_dual_rank=2,H1_character_dims=H,H1_dual_character_dims=Hdual,H1_quotient=H[0],H1_dual_quotient=Hdual[0],c1=c1,c2_H2=c2,c3_H3=c3,index_cover=-15,index_quotient=-3,Bianchi_residual_H2=6)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
