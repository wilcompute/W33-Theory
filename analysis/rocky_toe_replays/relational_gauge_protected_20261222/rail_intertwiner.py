import numpy as np,json,itertools
C=np.zeros((8,2))
for x in range(8):C[x,x.bit_count()%2]=.5
X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1]);P=np.diag([1,1,-1]);I=np.eye(2)
def kron(xs):
 a=np.array([[1.]])
 for x in xs:a=np.kron(a,x)
 return a
for k in range(3):
 a=[I]*3;a[k]=X
 assert np.max(abs(kron(a)@C-C@X))==0
assert np.max(abs(kron([Z,Z,Z])@C-C@Z))==0
E=np.zeros((9*64,9))
for i,(a,b) in enumerate(itertools.product(range(3),repeat=2)):
    E[i*64:(i+1)*64,i]=np.kron(C[:,int(a==2)^int(b==2)], C[:,int(b==2)])
# Full Knill-Laflamme check for physical rail Paulis only.
operators=[E.astype(complex)]
for k in range(6):
 for x,z in [(1,0),(0,1),(1,1)]:
  R=np.diag([1,(-1)**z]) if x==0 else X@np.diag([1,(-1)**z])
  # Efficient axis-local action on E tensor matter index / six rails / logical column.
  T=E.reshape((9,)+(2,)*6+(9,))
  U=np.moveaxis(np.tensordot(R,T,axes=(1,k+1)),0,k+1).reshape((576,9))
  operators.append(U)
err=0;checks=0
for a,b in itertools.product(operators,repeat=2):
 M=a.conj().T@b;err=max(err,float(np.max(abs(M-np.trace(M)/9*np.eye(9)))));checks+=1
assert err<1e-12
print(json.dumps(dict(logical_dimension=9,physical_dimension=576,KL_checks=checks,max_residual=err,code_X= "one rail",code_Z="three rails"),indent=2))
