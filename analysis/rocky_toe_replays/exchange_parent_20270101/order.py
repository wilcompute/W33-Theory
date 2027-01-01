"""Discrete-turn compatibility. No identification of a continuous mass with a group element."""
import numpy as np
from collections import Counter
from descent import test as descent

def test(src=None):
    if src is None:
        src=descent()
    G=np.array(src['lifts'],dtype=np.int16)
    I=np.eye(4,dtype=np.int16)
    now=I[None,:,:]
    allg=set()
    while len(now):
        new={g.tobytes() for g in (now[:,None,:,:]@G%3).reshape(-1,4,4)}-allg
        allg.update(new)
        now=np.frombuffer(b''.join(new),dtype=np.int16).reshape(-1,4,4)
    A=np.frombuffer(b''.join(allg),dtype=np.int16).reshape(-1,4,4)
    power=A.copy()
    affine_sum=np.broadcast_to(I,A.shape).copy()
    order=np.zeros(len(A),int)
    proj=order.copy()
    extra=order.copy()
    for i in range(1,61):
        same=(power==I).all((1,2))
        minus=(power==2*I).all((1,2))
        proj[(same|minus)&(proj==0)]=i
        fresh=same&(order==0)
        order[fresh]=i
        extra[fresh]=np.any(affine_sum[fresh],axis=(1,2))
        if order.min()>0: break
        affine_sum=(affine_sum+power)%3
        power=power@A%3
    assert order.min()>0
    J=np.array(src['J'])
    reverse=((A.transpose(0,2,1)@J@A+J)%3==0).all((1,2))
    assert len(A)==103680 and reverse.sum()==51840
    assert set(order[order%5==0])=={5,10,20}
    assert not extra[order%5==0].any()
    special=order==20
    assert special.sum()==10368 and reverse[special].all() and (proj[special]==10).all()
    return dict(linear=dict(sorted(Counter(map(int,order)).items())),
                projective={k:v//2 for k,v in sorted(Counter(map(int,proj)).items())},
                reversing_order20=int(special.sum()),affine_extension_at_five=False)
if __name__=='__main__':
    print(test())
