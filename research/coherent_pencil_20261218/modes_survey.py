import numpy as np,itertools
from scipy.linalg import hadamard
from herald import norm
from collections import Counter
def run(W):
 rows=list(itertools.combinations_with_replacement(range(len(W)),4))
 X=np.zeros((len(rows),6,6),complex)
 for i,j in itertools.combinations(range(6),2):
    cols=list(itertools.permutations([x for x in range(6) if x not in [i,j]]))
    X[:,i,j]=X[:,j,i]=np.prod(W[np.array(rows)[:,None,:],np.array(cols)[None,:,:]],axis=2).sum(1)
 u=np.linalg.svd(X,compute_uv=False)
 ok=(u[:,0]>1e-8)&(u[:,0]-u[:,-1]<1e-9)
 p=3*u[:,-1]**2/np.array(list(map(norm,rows)))*16/729
 print(ok.sum(),p[ok].sum(),p.sum(),Counter(round(x,8) for x in p[ok]))
for n in range(6,13):
 print(n)
 run(np.fft.fft(np.eye(n),norm='ortho')[:,:6])
run(hadamard(8)[:,:6]/np.sqrt(8))
T=np.array([[0,0,0,0,0,0],[0,0,1,1,2,2],[0,1,0,2,2,1],[0,1,2,0,1,2],[0,2,2,1,0,1],[0,2,1,2,1,0]])
run(np.exp(2j*np.pi*T/3)/np.sqrt(6))
