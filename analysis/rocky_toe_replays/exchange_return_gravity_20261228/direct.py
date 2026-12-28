import numpy as np
from shear import response
N=48
q=2*np.pi/N
x=np.arange(N)*q
a=2-2*np.cos(x)
u=np.cos(x)
L=2*np.eye(N)-np.roll(np.eye(N),1,0)-np.roll(np.eye(N),-1,0)
def tr(t,h,kind):
    F=np.exp(2*h)
    G=1/F if kind=='shear' else F
    v=np.exp(-h)
    V=-(L@v)/v if kind=='volume_reversible' else 0
    M=L+np.eye(N)*(a[:,None,None,None]*F+a[None,:,None,None]*G+V)
    return np.exp(-t*np.linalg.eigvalsh(M)).mean()
for t in (1.,3.,6.):
    e=.0005
    base=tr(t,x*0,'shear')
    for kind in ('shear','volume_raw','volume_reversible'):
        def even(h):
            return (tr(t,h,kind)+tr(t,-h,kind))/2
        v=(even(e*u)-even(np.full(N,e/np.sqrt(2))))/base/e**2
        pred=t*q*q*response(t,q)[kind]*(-1 if kind=='shear' else 1)
        print(t,kind,v,pred,v/pred,flush=True)
        assert abs(v/pred-1)<.0001
