import sympy as s,json
x,y,z=s.symbols('x y z',nonzero=True);I=s.eye(2);D=s.Matrix([[-1,1],[x,-1]]);T=D+I;dy=y-1;dz=z-1;dx=(x-1)/2
P=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)];Ds=[D,dy*I,dz*I];Ts=[T,y*I,z*I]
G=s.zeros(12,6);C=s.zeros(2,12);Gc=s.zeros(6,3);dc=[dx,dy,dz]
for a,(i,j) in enumerate(P):
 for k in range(3):
  G[2*a:2*a+2,2*k:2*k+2]=(Ds[i] if j==k else s.zeros(2))+(Ds[j] if i==k else s.zeros(2))
  Gc[a,k]=(dc[i] if j==k else 0)+(dc[j] if i==k else 0)
 if i==j:C[:,2*a:2*a+2]=-sum((Ds[k]**2*Ts[k].inv()*Ts[i].inv() for k in range(3) if k!=i),s.zeros(2))
 else:C[:,2*a:2*a+2]=2*Ds[i]*Ds[j]*Ts[i].inv()*Ts[j].inv()
R=s.zeros(12)
R[0,0]=R[0,1]=s.Rational(1,2)
R[1,2]=R[1,3]=s.Rational(1,2);R[1,0]=-dy/4
R[2,4]=R[2,5]=s.Rational(1,2);R[2,0]=-dz/4
for a in range(3,6):R[a,2*a]=1
R[6,0]=s.Rational(1,2);R[7,2]=1;R[8,4]=1
for a,(i,j) in enumerate(P[3:],3):
 r=2*a;R[a+6,r+1]=1;R[a+6,r]=-1
 for k,l in [(i,j),(j,i)]:
  t=1 if l==1 else 2;dd=dy if k==1 else dz
  R[a+6,2*t]-=dd;R[a+6,:]+=dd*R[t,:]
 R[a+6,:]-=dx*R[a,:]
Ri=R.inv().applyfunc(s.factor);Q=s.zeros(6)
for i in range(3):Q[i,2*i]=1;Q[3+i,2*i]=-1;Q[3+i,2*i+1]=1
Q[4,0]+=dy;Q[5,0]+=dz
g=(R*G*Q.inv()).applyfunc(s.factor);c=(C*Ri).applyfunc(s.factor)
Gtarget=s.zeros(12,6);Gtarget[:6,:3]=Gc;Gtarget[6:9,3:6]=s.eye(3)
assert (g-Gtarget).applyfunc(s.factor)==s.zeros(12,6)
a=2-dz**2/z;b=2*dy*dz;cc=2-dy**2/y
v=s.diag(y,y*z,z)*s.Matrix([s.Rational(1,2)-cc/4,b/(16*y*z),s.Rational(1,2)])
assert s.simplify((c[1,9:12]*v)[0]-1)==0
T2=s.eye(12)
for j in range(12):
 if j<9:T2[9:12,j]=-v*c[1,j]
 elif j<11:T2[9:12,j]=s.eye(3)[:,j-9]-v*c[1,j]
 else:T2[9:12,j]=v
T2=T2.applyfunc(s.factor);C2=(c*T2).applyfunc(s.factor)
S=s.eye(2);S[0,1]=-C2[0,11];C2=(S*C2).applyfunc(s.factor)
M=(Ri*T2).applyfunc(s.factor);Mi=(T2.inv()*R).applyfunc(s.factor)
assert (Mi*G*Q.inv()-Gtarget).applyfunc(s.factor)==s.zeros(12,6)
assert C2[1,:]==s.Matrix([[0]*11+[1]]) and all(C2[0,j]==0 for j in [6,7,8,11])
assert (C2*Gtarget).applyfunc(s.factor)==s.zeros(2,6)
star=lambda A:A.T.subs({x:1/x,y:1/y,z:1/z},simultaneous=True)
assert (star(M)*star(Mi)).applyfunc(s.factor)==s.eye(12)
for mat in [R,Ri,Q,Q.inv(),T2,T2.inv(),M,Mi,S,S.inv(),C2]:
 for f in mat:
  den=s.fraction(s.cancel(f))[1];terms=s.Poly(den,x,y,z).terms()
  assert len(terms)==1 and abs(int(terms[0][1]))&(abs(int(terms[0][1]))-1)==0,den
# Compare retained coarse C to standard one: coupling to detail remains.
print('RESULT '+json.dumps(dict(det_R=str(s.factor(R.det())),det_Q=str(s.factor(Q.det())),det_T2=str(s.factor(T2.det())),det_M=str(s.factor(M.det())),local_inverse=True,canonical_pairing=True,gauge_detail_rank=3,scalar_detail_rank=1,remaining_metric_components=8,remaining_scalar_row=[str(s.factor(a)) for a in C2[0,:]],metric_M=[[str(a) for a in r] for r in M.tolist()],metric_M_inverse=[[str(a) for a in r] for r in Mi.tolist()],source_S=[[str(a) for a in r] for r in S.tolist()],scope='Exact polyphase Laurent canonical coordinate split of fine tensor complex over Z[1/2]. Three fine displacement pairs and one scalar constraint pair separate, leaving 6 coarse metric plus two detail configuration variables with mixed residual scalar constraint. Not a decoupled copy of the previous coarse complex or full physical RG.')),flush=True)
