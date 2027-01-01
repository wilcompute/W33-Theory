import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'vacuum_flags_20261231'))
from vacuum import *
def clocks(b):
    out=[]
    for h in vac:
        P=np.outer(h,h.conj())
        v=Z@h;u=Z.conj().T@h
        # advance clockwise or anticlockwise with total probability 1/9
        a=(1+b)/18;c=(1-b)/18
        T=np.roll(np.eye(3),1,axis=0)*a+np.roll(np.eye(3),-1,axis=0)*c
        T[0]+=8/9
        p=np.linalg.solve(np.eye(3)-T+np.ones((3,3)),np.ones(3))
        D=P+np.sqrt(p[1]/p[0])*np.outer(v,v.conj())+np.sqrt(p[2]/p[0])*np.outer(u,u.conj())
        out.append(D)
    return np.array(out),p,T
def study(b):
    D,p,T=clocks(b)
    D=np.concatenate([D,clocks(-b)[0]])
    K=D[:,None]@D[None,:]-D[None,:]@D[:,None]
    C=(abs(K)**2).sum((-1,-2))
    L=np.linalg.det(K).imag
    t=(D[:,None,None].transpose(0,1,2,4,3)@np.array([Y(h) for h in np.eye(3)])@D[None,:,None]).reshape(12,12,3,9)
    ev,H=np.linalg.eigh(t.conj()@t.swapaxes(-1,-2))
    h=H[...,-1]
    U,S,_=np.linalg.svd((h[...,None]*t).sum(2).reshape(12,12,3,3))
    V=U[:,:,None].conj().swapaxes(-1,-2)@U[:,None,:]
    J=(V[...,0,0]*V[...,1,1]*V[...,0,1].conj()*V[...,1,0].conj()).imag
    E=ev[...,-1]
    score=E[:,:,None]+E[:,None,:]
    conflict=C[:,:,None]+C[:,None,:]+C[None,:,:]
    anti=np.isclose(conflict,conflict.max())
    opt=anti&np.isclose(score,score[anti].max(),rtol=1e-10)
    return locals()
