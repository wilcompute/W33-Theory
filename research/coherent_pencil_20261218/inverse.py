"""Inverse test for Pass 12989. Run with Python 3 and NumPy."""
import itertools
import json
import numpy as np

SIG = [(a,b,1) for a,b in itertools.product([1,-1], repeat=2)]
M = np.array([[174000.,290.,1.],[1000.,50.,1.]])
PAIRS = list(itertools.product(SIG, repeat=2))


def mixing(us=.225, cb=.0435, ub=.0039, delta=np.arcsin(.91)):
    z = np.exp(1j*delta)
    c = np.sqrt(1-ub**2)
    a,b = us/c, cb/c
    A,B = np.sqrt(1-a*a), np.sqrt(1-b*b)
    return np.array([[A*c,a*c,ub/z],
                     [-a*B-A*b*ub*z,A*B-a*b*ub*z,b*c],
                     [a*b-A*B*ub*z,-A*b-a*B*ub*z,B*c]])


def pencil(V, signs, masses=M):
    u,d = masses*np.asarray(signs)
    return np.diag(u), (V*d)@V.conj().T


def defect(W):
    G = W.conj().T@W
    a = np.abs(G[[0,1,2],[1,2,0]])
    return abs(np.linalg.det(W))**2/(2*np.prod(1-a))-1


def test(A,B):
    e,W = np.linalg.eig(np.linalg.solve(B.T,A.T).T)
    if np.max(abs(e.imag)/abs(e))>1e-7:
        return None
    return float(defect(W))

def sweep(n=20001):
    angles = np.linspace(0,np.pi,n)
    V = np.array([mixing(delta=t) for t in angles])
    rows = []
    for i,s in enumerate(PAIRS):
        u,d = M*np.array(s)
        H = np.diag(u)@((V/d)@V.conj().transpose(0,2,1))
        e,W = np.linalg.eig(H)
        valid = np.max(abs(e.imag)/abs(e),axis=1)<1e-7
        G = W.conj().transpose(0,2,1)@W
        a = np.abs(G[:,[0,1,2],[1,2,0]])
        r = np.abs(np.linalg.det(W))**2/(2*np.prod(1-a,axis=1))-1
        j=np.argmin(np.where(valid,abs(r),np.inf))
        rows.append([i,int(valid.sum()),float(angles[j]) if valid.any() else None,float(r[j]) if valid.any() else None])
    return rows

def filtered(W,k,t):
    v = W[:,k]
    F = W + (t-1)*np.outer(v,v.conj()@W)
    return F/np.linalg.norm(F,axis=0)


def crossing(W,k):
    lo,hi = 0.,1.
    assert defect(W)>0
    for _ in range(50):
        t=(lo+hi)/2
        if defect(filtered(W,k,t))>0:
            hi=t
        else:
            lo=t
    return hi

def reconstruct(F):
    G = F.conj().T@F
    R = np.triu(np.sqrt(G),1)
    R = R+R.conj().T+np.eye(3)
    if np.sum(abs(G[np.triu_indices(3,1)]))<1:
        R[0,1]*=-1
        R[1,0]*=-1
    # Choose either triangle sign by the actual determinant.
    S = R.copy()
    S[0,1]*=-1
    S[1,0]*=-1
    R = min([R,S],key=lambda x:abs(np.linalg.det(x)))
    e,U = np.linalg.eigh(R)
    assert abs(e[0])<1e-9
    a,b = np.sqrt(e[1:,None])*U[:,1:].conj().T
    C = np.array([a*a,np.sqrt(2)*a*b,b*b])
    L,_,H = np.linalg.svd(F@C.conj().T)
    return np.array([a,b]),C,L@H


def pairs(X):
    return np.stack((X.real,X.imag),axis=-1).tolist()


def witness(V,i,k):
    A,B = pencil(V,PAIRS[i])
    e,W = np.linalg.eig(np.linalg.solve(B.T,A.T).T)
    W = W[:,np.argsort(e.real)]
    t = crossing(W,k)
    F = filtered(W,k,t)
    Z,C,U = reconstruct(F)
    X = np.eye(3)+(t-1)*np.outer(C[:,k],C[:,k].conj())
    Y = U@np.linalg.solve(X,C)
    H = np.linalg.inv(Y)
    masses,errors = [],[]
    for T in [A,B]:
        d = np.diag(H@T@H.conj().T).real
        masses.append(d.tolist())
        errors.append(float(np.linalg.norm((Y*d)@Y.conj().T-T,2)))
    return dict(branch=i,anchor=k,t=t,s=t-1,spinors=pairs(Z),basis=pairs(U),
                weights=masses,absolute_operator_errors=errors)



def finite_controls():
    omega = np.exp(2j*np.pi/3)
    sic = [np.roll([0,1,-omega**j],i)/np.sqrt(2)
           for i in range(3) for j in range(3)]
    mub = list(np.eye(3))+[omega**(a*np.arange(3)**2+b*np.arange(3))/np.sqrt(3)
                             for a in range(3) for b in range(3)]
    out = {}
    for name,rays in [('Hesse',sic),('stabilizer',mub)]:
        counts = {}
        for triple in itertools.combinations(rays,3):
            W = np.column_stack(triple)
            key = 'dependent' if abs(np.linalg.det(W))<1e-8 else str(round(float(1+defect(W)),8))
            counts[key] = counts.get(key,0)+1
        out[name] = counts
    return out

def main():
    V = mixing()
    assert np.allclose(V.conj().T@V,np.eye(3))
    defects = [test(*pencil(V,s)) for s in PAIRS]
    real = [i for i,d in enumerate(defects) if d is not None]
    assert len(real)==12 and min(defects[i] for i in real)>8
    trials = [witness(V,i,k) for i in real for k in range(3)]
    best = max(trials,key=lambda w:w["t"])
    assert max(best["absolute_operator_errors"])<1e-6
    assert .15<best["t"]<.16
    print(json.dumps(dict(controls=finite_controls(),signs=PAIRS,default_defects=defects,Vtd=abs(V[2,0]),
                          phase_grid_30001=sweep(30001),example=best,
                          crossings=[(w["branch"],w["anchor"],w["t"]) for w in trials]),
                     indent=2,allow_nan=False))


if __name__=="__main__":
    main()
