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

# Exact local coarse restriction commuting with both original operators.
tc=[x,y,z];dc=[dx,dy,dz];Bc=s.zeros(6);Cc=s.zeros(1,6)
for a,(i,j) in enumerate(P):
 if i==j:
  for k in range(3):
   if k!=i:Bc[a,P.index((k,k))]=1/tc[k]
  Cc[0,a]=-sum(dc[k]**2/tc[k]/tc[i] for k in range(3) if k!=i)
 else:
  Bc[a,a]=-2/(tc[i]*tc[j]);Cc[0,a]=2*dc[i]*dc[j]/tc[i]/tc[j]
E=s.zeros(1,6);E[0,3]=-dz**2/(y*z);E[0,4]=2*dy*dz/(y*z);E[0,5]=-dy**2/(y*z)
L=s.zeros(6,12);L[:,:6]=Bc
L[0,:6]-=E/2
k=(x+1)/(4*x)
L[3,11]=k/z;L[4,10]=-2*k/(y*z);L[5,9]=k/y
Rh=(Bc.inv()*L*R).applyfunc(s.factor);Rx=Q[:3,:];Rc=s.Matrix([[s.Rational(1,2),(x+1)/(4*x)]])
assert (Rh*G-Gc*Rx).applyfunc(s.factor)==s.zeros(6,6)
assert (Cc*Rh-Rc*C).applyfunc(s.factor)==s.zeros(1,12)
for mat in [Rh,Rx,Rc]:
 for f in mat:
  den=s.fraction(s.cancel(f))[1];terms=s.Poly(den,x,y,z).terms()
  assert len(terms)==1 and abs(int(terms[0][1]))&(abs(int(terms[0][1]))-1)==0,den
print('RESULT '+json.dumps(dict(gauge_identity=True,scalar_identity=True,metric_restriction=[[str(a) for a in r] for r in Rh.tolist()],displacement_restriction=[[str(a) for a in r] for r in Rx.tolist()],source_restriction=[[str(a) for a in r] for r in Rc.tolist()],scope='Local simultaneous coarse restriction for original anisotropic tensor complex, exact over Z[1/2] Laurent ring. Not proven split retraction of previous prolongation, nor full physical symplectic RG.')),flush=True)
