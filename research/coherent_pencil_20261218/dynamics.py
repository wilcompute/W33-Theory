import mpmath as mp
mp.mp.dps=55
import numpy as np
import json
from inverse import mixing,PAIRS,pencil,witness

def unpack(X):
    x=np.array(X)
    return x[...,0]+1j*x[...,1]

def check(w,eps):
    a,b=unpack(w['spinors'])
    C=np.stack([a*a,np.sqrt(2)*a*b,b*b])
    v=C[:,w['anchor']]
    X=np.eye(3)+w['s']*np.outer(v,v.conj())
    L=unpack(w['basis'])
    states=[]
    sectors=[]
    for weights,T in zip(w['weights'],pencil(mixing(),PAIRS[w['branch']])):
        H=(C*weights)@C.conj().T
        h,V=np.linalg.eigh(H)
        u=V[:,np.argmin(abs(h))]
        Y=L@np.linalg.inv(X)
        err=np.linalg.norm(Y@H@Y.conj().T-T,2)
        block=np.block([[np.zeros((3,3)),eps*X],[eps*X,H]])
        e,q=mp.eighe(mp.matrix(((block+block.conj().T)/2).tolist()))
        E,U=np.array(e.tolist(),float).ravel(),np.array(q.tolist(),complex)
        idx=np.argsort(abs(E))[:3]
        states.append(U[:3,idx])
        target=1/np.sort(abs(np.linalg.eigvalsh(T)))[::-1]
        sectors.append(dict(heavy=h.tolist(),anchor_rank=int(np.argsort(abs(np.array(weights))).tolist().index(w['anchor']))+1,
            lightest_overlap=abs(v.conj()@u)**2,inverse_error=err,
            max_mass_fraction_error=max(abs(abs(E[idx])/eps**2/target-1))))
    ck=states[0].conj().T@states[1]
    return dict(eps=eps,sectors=sectors,max_ckm_error=np.max(abs(abs(ck)-abs(mixing()))),
                unitarity=np.linalg.norm(ck.conj().T@ck-np.eye(3),2))

if __name__=='__main__':
    d=json.load(open('result.json'))
    w=d['example']
    trials=[]
    for i,k,t in d['crossings']:
        x=witness(mixing(),i,k)
        info=check(x,.01)['sectors']
        if all(s['anchor_rank']==1 for s in info):
            trials.append([x['t'],i,k,[s['lightest_overlap'] for s in info]])
    g=np.sqrt(w['t']**-2-1)
    assert abs(1/np.hypot(1,g)-w['t'])<1e-12
    print(json.dumps(dict(g_over_M=g,lightest=sorted(trials,reverse=True),
        checks=[check(w,e) for e in [.3,.1,.03,.01,.003,.001]]),indent=2))
