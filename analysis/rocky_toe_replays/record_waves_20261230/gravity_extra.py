import numpy as np,json
def rankmat(n,m2):
    p=1009; I=np.eye(n,dtype=np.int64)
    J=np.block([[np.zeros((n,n),dtype=np.int64),I],[-I,np.zeros((n,n),dtype=np.int64)]])
    def B(A,C): return (A@J@C-C@J@A)%p
    basis={}; queue=[]; total=0
    def insert(A):
      nonlocal total
      a=A.flatten()%p
      for i,v in sorted(basis.items()):
        a=(a-a[i]*v)%p
      k=np.flatnonzero(a)
      if len(k):
        i=int(k[0]); a=a*pow(int(a[i]),-1,p)%p
        basis[i]=a; queue.append(a.reshape(2*n,2*n)); return 1
      return 0
    Gs=[]
    for i in range(n):
      N=I[i]; Q=2*m2*np.diag(N)
      for j in [(i-1)%n,(i+1)%n]:
        v=I[j]-I[i]; Q+=np.outer(v,v)
      G=np.block([[Q,np.zeros((n,n),dtype=np.int64)],[np.zeros((n,n),dtype=np.int64),2*np.diag(N)]])
      Gs.append(G);insert(G)
    k=0
    while k<len(queue):
      A=queue[k];k+=1
      for g in Gs:
        total+=1;insert(B(A,g))
      if len(basis)==n*(2*n+1):break
    return dict(n=n,m2=m2,rank=len(basis),brackets=total)
print(json.dumps([rankmat(n,m) for n in [3,4,5,6,7,8,9] for m in [0,1,3]]))
