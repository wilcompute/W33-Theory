import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json
from scipy.linalg import expm
from numpy.polynomial.legendre import leggauss
# Two noncommuting local matter translation generators, real orthogonal action on three modes.
T=np.array([[[0,1,0],[-1,0,0],[0,0,0]],[[0,0,0],[0,0,1],[0,-1,0]]],float)
rng=np.random.default_rng(20261202)
x=np.array([.37,-.51]);q=rng.normal(size=3);p=rng.normal(size=3)
def U(x,g):return expm(g*np.einsum('i,ijk->jk',x,T))
def conn(x,g):
 X=g*np.einsum('i,ijk->jk',x,T);v,w=leggauss(12)
 # U^-1 dU
 return np.array([sum(wi/2*expm(-((vi+1)/2)*X)@(g*t)@expm(((vi+1)/2)*X) for vi,wi in zip(v,w)) for t in T])
def curvature(x,g):
 h=1e-5;d=np.eye(2)*h;A=conn(x,g)
 return (conn(x+d[0],g)[1]-conn(x-d[0],g)[1])/(2*h)-(conn(x+d[1],g)[0]-conn(x-d[1],g)[0])/(2*h)+A[0]@A[1]-A[1]@A[0]
rows=[]
for g in [.4,.2,.1,.05]:
 A=conn(x,g);X=np.einsum('i,ijk->jk',x,T);A2=g*T-g*g/2*np.array([X@t-t@X for t in T])
 F=curvature(x,g);naive=g*g*(T[0]@T[1]-T[1]@T[0])
 # canonical cotangent lift Q=Uq, P=Up, P_X=p_x-p^T A q
 def lift(z):
  xx=z[:2];ppx=z[2:4];qq=z[4:7];pp=z[7:];uu=U(xx,g);aa=conn(xx,g)
  return np.r_[xx,ppx-np.einsum('i,aij,j->a',pp,aa,qq),uu@qq,uu@pp]
 z=np.r_[x,[.2,-.1],q,p];h=1e-5;Jac=np.column_stack([(lift(z+h*e)-lift(z-h*e))/(2*h) for e in np.eye(10)])
 J=np.zeros((10,10));J[:2,2:4]=np.eye(2);J[2:4,:2]=-np.eye(2);J[4:7,7:]=np.eye(3);J[7:,4:7]=-np.eye(3)
 rows.append(dict(g=g,naive_curvature=float(np.linalg.norm(naive)),flat_curvature=float(np.linalg.norm(F)),quadratic_connection_error=float(np.linalg.norm(A-A2)),symplectic_residual=float(np.linalg.norm(Jac.T@J@Jac-J))))
print('RESULT '+json.dumps(dict(rows=rows,scope='Exact cotangent-lift flat relational connection; pure-gauge clock variables, supplied group and generators. Nonlinear constraint repair via Maurer-Cartan, not Einstein constraint algebra or local emergent gravity.')),flush=True)
