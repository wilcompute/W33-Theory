import subprocess,sys,numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import expm_multiply
p=subprocess.run([sys.argv[1]],check=True,capture_output=True,text=True)
r=[list(map(int,line.split())) for line in p.stdout.splitlines()]
n=len(r); probe=np.array([a[0] for a in r])/np.sqrt(8)
rows=[i for i,a in enumerate(r) for _ in a[1:]];cols=[j for a in r for j in a[1:]]
A=coo_matrix((np.ones(len(rows)),(rows,cols)),shape=(n,n)).tocsr()
D=diags(np.asarray(A.sum(axis=1)).ravel());one=np.ones(n)/np.sqrt(n)
for beta in [.125,.375,.75]:
    for d in [0,.0025,.005,.01,.02,.04,.08,.1]:
        H=(1-d)*D-A
        psi=expm_multiply(-beta*H,one)
        S=np.dot((psi*probe)**2,np.ones(n))/np.dot(psi,psi)
        assert S>0
        print(beta,d,S)
for beta in [.375]:
    for t in [.0625,.25]:
        for d in [0,.003,.01,.02,.03,.05]:
            H=(1-d)*D-A
            psi=expm_multiply(-beta*H,one)
            p0=psi*probe
            exact=np.dot(p0,expm_multiply(-t*H,p0))/np.dot(psi,expm_multiply(-t*H,psi))
            print('DYNAMIC',d,beta,t,exact)
