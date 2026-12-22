import numpy as np,itertools,json,math
from fractions import Fraction
from collections import Counter
from native_graph import graph
A=graph(3);N=len(A)
g=np.full(N,-1,int);g[0]=0;queue=[0]
for a in queue:
 for b in np.flatnonzero(A[a]):
  val=(g[a]+1-int(abs(A[a,b].imag)))%2
  if g[b]<0:g[b]=val;queue.append(b)
  else:assert g[b]==val
A=A*(1j**(g[None,:]-g[:,None]));assert np.max(abs(A.real))==0
J=A.imag.astype(np.int64);X2=-J@J
B=(X2-12*np.eye(N,dtype=np.int64))//4
assert np.array_equal(X2,12*np.eye(N,dtype=np.int64)+4*B)
assert np.max(abs(B))<=1
I=np.eye(N,dtype=np.int64);zeros=np.zeros((N,N),np.int64)
# Ring Q(sqrt(-3)): real integer coefficients times a common denominator.
P=(3*I+B,-J);R=(3*I+B,J);Z=(9*I-B,zeros)
def add(U,V):return (U[0]+V[0],U[1]+V[1])
def scale(a,U):return (a*U[0],a*U[1])
def mul(U,V):return (U[0]@V[0]-3*U[1]@V[1],U[0]@V[1]+U[1]@V[0])
def prod(*M):
 out=M[0]
 for m in M[1:]:out=mul(out,m)
 return out
def tr(U):
 imag=np.trace(U[1],axis1=-2,axis2=-1)
 assert np.all(imag==0)
 return np.trace(U[0],axis1=-2,axis2=-1)
W=add(scale(-4,Z),scale(-1,R));X=add(scale(-8,Z),scale(-1,R));Y=add(scale(-16,Z),scale(-1,R))
den=[1152,55296,2654208]
rows=[]
for k in range(1,5):
 S=np.array(list(itertools.combinations(range(N),k)))
 blocks=lambda U:tuple(z[S[:,:,None],S[:,None,:]] for z in U)
 p,w,x,y=map(blocks,(P,W,X,Y))
 c2=tr(prod(p,w));c3=tr(add(prod(p,w,w),prod(p,p,x)))
 c4=tr(add(add(prod(p,w,w,w),prod(p,p,add(prod(w,x),prod(x,w)))),add(prod(p,w,p,x),prod(p,p,p,y))))
 assert len(set(c2))==1
 row=dict(k=k,count=len(S),second=str(Fraction(int(c2[0]),den[0])),coefficient_minima=[])
 for order,cs,dd in [(3,c3,den[1]),(4,c4,den[2])]:
  best=cs.min();ids=np.flatnonzero(cs==best)
  ec=np.abs(J[S[ids,:,None],S[ids,None,:]]).sum(axis=(1,2))//2
  vals=sorted(set(cs));gap=Fraction(int(vals[1]-vals[0]),dd) if len(vals)>1 else None
  row["coefficient_minima"].append(dict(order=order,coefficient=str(Fraction(int(best),dd)),min_count=len(ids),edge_counts=dict(Counter(map(int,ec))),gap=str(gap),example=S[ids[0]].tolist()))
  # Rigorous tail bound: contour radius 1/2, rank k, |difference term_n|<=k*2^n/n.
  if gap is not None:
   f=Fraction(1,100000) if order==3 else Fraction(1,1000)
   tail=k*(2*f)**(order+1)/((order+1)*(1-2*f)) if order==3 else k*(2*f)**6/(6*(1-4*f*f))
   assert tail<gap*f**order
   row["coefficient_minima"][-1]["certified_f"]=str(f)
 rows.append(row)
print(json.dumps(rows,indent=2))
