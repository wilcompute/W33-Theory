"""Dense compact E6 from mixed two-slot spinors. See ONE_GATE for rotation proof."""
from small_seed import *
def reduce_set(A):
    # A fixed linear compression suffices for a lower bound. Keep actual independent rows.
    f=A.reshape(len(A),729)
    cols=np.flatnonzero(np.any(f,axis=0))
    Y=f[:,cols].copy()%1009;ix=np.arange(len(Y));r=0
    for j in range(len(cols)):
        k=np.flatnonzero(Y[r:,j])
        if not len(k):continue
        k=r+k[0]
        ix[[k,r]]=ix[[r,k]];Y[[k,r]]=Y[[r,k]]
        a=Y[r]*pow(int(Y[r,j]),-1,1009)%1009
        sel=np.flatnonzero(Y[r+1:,j])+r+1
        Y[sel]=(Y[sel]-Y[sel,j,None]*a)%1009
        r+=1
        if r==52 or r==len(Y):break
    return A[ix[:r]]%1009
def rotations(y,G,J):
    I=np.eye(27,dtype=np.int64);A=(y@J.reshape(27,-1)).reshape(27,27)
    assert np.array_equal(y@A,6*y)
    S=9*I+2*A@(A-6*I)
    B=G.transpose(0,2,1)@A@G
    W=S@G.transpose(0,2,1)@S@G
    K=A@B-B@A
    t=((y@G)*y*np.r_[1,1,1,np.full(24,2)]).sum(1)
    mask=W.trace(axis1=1,axis2=2)%81!=0
    assert ((0<t[mask])&(t[mask]<9)).all()
    t=t[mask,None,None];W=W[mask];K=K[mask]
    H=K@K;u=t*(9-t);c=2*t-9
    P=(H+u*I)@(H+4*u*I)
    assert not (K@P).any() and not (P@(W-81*I)).any()
    assert not (H@(H+4*u*I)@(W-9*c*I-18*K)).any()
    assert not (H@(H+u*I)@(W-(2*c*c-81)*I-2*c*K)).any()
    D=reduce_set(K);dims=[len(D)]
    for _ in range(15):
        # Orthogonal signed permutations. S is an integer multiple of its own inverse.
        V=np.concatenate([D,S@D@S,*[m.T@D@m for m in G[[1,2,4,8,16,32]]]])
        E=reduce_set(V)
        if len(E)==len(D) and len(E)<52:
            E=reduce_set(np.concatenate([m.T@D@m for m in G]))
        D=E;dims.append(len(D))
        if len(D)==52:break
    assert len(D)==52,dims
    return dims
def run():
    J,_=product();rows=[]
    for G in actions():
        out=[];seen={};counts=Counter()
        for i in (0,1,2,3,8,9,10,11):
            for j in (4,5,6,7,12,13,14,15):
                y=point([i,j])
                key=min(map(tuple,y@G))
                if key not in seen:seen[key]=rotations(y,G,J)
                v=np.r_[y[0]-y[1],2*y[3:11]]
                m=int(4-v[[0,1,3]]@v[[0,1,3]])
                counts[m]+=1
                out.append(dict(ix=[i,j],mass2=m,ranks=seen[key]))
        rows.append(dict(orbits=len(seen),hist=counts,cases=out))
    return rows
if __name__=='__main__':print(json.dumps(run(),indent=2))
