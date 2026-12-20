"""Complete central-sign mixed binary seed orbit, Gram shells and propagation."""
from small_seed import *
left=[0,1,2,3,8,9,10,11];right=[4,5,6,7,12,13,14,15]
def net():
    y=np.array([point([i,j]) for i in left for j in right],dtype=np.int64)
    t=(y*np.r_[1,1,1,np.full(24,2)])@y.T
    return y,t
def cloud():
    G=next(actions());y,_=net()
    return np.unique((y@G).reshape(-1,27),axis=0)
def components(A):
    left=set(range(len(A)));out=[]
    while left:
        comp=[left.pop()]
        for i in comp:
            nxt=set(np.flatnonzero(A[i]))&left
            left-=nxt;comp.extend(nxt)
        out.append(comp)
    return out
def layers(A):
    F=np.eye(len(A),dtype=bool);seen=F.copy();out=[]
    while F.any():
        out.append([int(F.sum(1).min()),int(F.sum(1).max())])
        F=(F@A)&~seen;seen|=F
    return out
def run():
    y=cloud();w=np.r_[1,1,1,np.full(24,2)]
    t=(y*w)@y.T
    assert len(y)==256
    for G in actions():
        assert np.array_equal(y,np.unique((net()[0]@G).reshape(-1,27),axis=0))
    A=t==7;sel=~A.any(1);assert np.array_equal(sel,y[:,0]==1)
    for c in components(A):
        if len(c)==1:continue
        assert len(c)==64
        x=y[c,11:];l=x[:,left];r=x[:,right]
        E=l@l.T;F=r@r.T
        assert np.array_equal(A[np.ix_(c,c)],((E==1)&(F==0))|((E==0)&(F==1)))
        assert len(np.unique(l,axis=0))==len(np.unique(r,axis=0))==8
    out={}
    for z in [7,5,3]:
        B=(t>=z)&(t!=9)
        out[z]=dict(degree=Counter(map(int,B.sum(1))),components=Counter(map(len,components(B))),shells=layers(B))
    # Exact signed-shift Grover walk on threshold five, initialized at one site.
    B=(t>=5)&(t!=9);D=B.sum(1)
    rows=[]
    for start in [int(np.flatnonzero(sel==s)[0]) for s in [False,True]]:
        psi=np.zeros_like(t,dtype=float);psi[start]=B[start]/np.sqrt(D[start])
        reach=np.eye(len(B),dtype=bool)[start];p=[]
        for k in range(9):
            prob=(psi*psi).sum(1)
            assert abs(sum(prob)-1)<1e-10 and not prob[~reach].any()
            p.append(dict(return_mass=prob[start],isolated_class=prob[sel].sum()))
            psi=(2*psi.sum(1)[:,None]*B/D[:,None]-psi).T
            reach|=reach@B
        rows.append(p)
    return dict(shells=out,walk=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))
