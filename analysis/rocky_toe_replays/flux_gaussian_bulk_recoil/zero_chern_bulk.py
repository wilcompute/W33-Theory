import wilson_wall_reference as w
import numpy as np
from scipy.linalg import svd,svdvals
from scipy.optimize import root
q=6
_,v,z=0.,2.84748347292646,-.0047454667539177
U,S,V=svd(w.op3(0.,v,z)); P,Q=U.conj().T,V.conj().T
r=root(lambda a:w.scal(P,Q,[0.,*a]),[v,z],tol=1e-11)
v,z=r.x
print('wall',v,z,svdvals(w.op3(0.,v,z))[-2:])
_,_,_,_,_,parts,_=w.flatdata(6)
K=svdvals(parts[1][0]+parts[1][1])[0]/w.N
print('y derivative bound',K)
for L in (1,2,4,8,16,32,64,128,256,512,1024):
 k=int(np.round((v-np.pi)*L/(2*np.pi)))
 y=np.pi+2*np.pi*k/L
 sm=svdvals(w.op3(0.,y,z))[-1]
 ds=abs(y-v)
 assert sm<K*ds+1e-10
 print('tile',L,ds,sm,K*ds)
def polar(v):
 u,s,vh=svd(w.op3(0.,v,z))
 return u@vh
for e in (1e-2,1e-3,1e-4,1e-5,1e-6):
 print('projector jump',e,svdvals(polar(v+e)-polar(v-e))[0]/2)
