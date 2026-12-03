import sys, subprocess
import numpy as np
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import expm_multiply,eigsh
f=subprocess.Popen([sys.argv[1]],stdout=subprocess.PIPE,text=True)
rows=[]; cols=[]; dat=[]
for i,line in enumerate(f.stdout):
    a,b,e,*js=map(int,line.split())
    dat.append((a,b,e)); rows.extend([i]*len(js));cols.extend(js)
assert f.wait()==0
x,y,el=np.array(dat).T
n=len(x);A=csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(n,n))
assert (A!=A.T).nnz==0
H=diags(.02*el)-A
v,q=eigsh(H,k=1,which='SA',tol=1e-12)
q=q[:,0]; q*=np.sign(q.sum()); x=x/np.sqrt(8); y=y/np.sqrt(8)
def stats(d):
    d=d/d.sum();return [d@(x*x),d@(y*y),d@(x*y),d@el/8]
print("n",n,"nnz",A.nnz,"ground E/V",v[0]/8,"pure",stats(q*q))
for alpha in (0,.1,.25):
  T=np.exp(-alpha*el)
  print("alpha",alpha,"mixed",stats(T*q))
  for lag in (.5,1,2):
    P=expm_multiply(-lag*(H-diags(np.repeat(v[0],n))),T)
    print("lag",lag,"FW limit",stats(P*q))

