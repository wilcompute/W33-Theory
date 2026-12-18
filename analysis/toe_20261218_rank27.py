from toe_20261217_cone20 import *
from pathlib import Path
import subprocess,tempfile,json
p=1009
def rank(M):
    M=M.copy()%p
    r=0
    for col in M.T:
        a=np.flatnonzero(col[r:])
        if not len(a):continue
        i=r+a[0]
        M[[i,r]]=M[[r,i]]
        M[r]=M[r]*pow(int(col[r]),-1,p)%p
        M[r+1:]=(M[r+1:]-col[r+1:,None]*M[r])%p
        r+=1
    return r
def run():
    g=group()
    inc=np.array([[int(i in o) for i in range(40)] for o in O])
    codes=2**np.arange(36)
    lut={x:i for i,x in enumerate(codes@inc)}
    h=np.array([[lut[x] for x in row] for row in codes@inc[g]],np.int16)
    assert len(g)==51840
    verify(h,g,rank)
    dims=molien(g)[:7]
    print(dims,flush=True)
    seen=set()
    blocks=[]
    for c in combinations(range(40),6):
        key=sum(1<<i for i in c)
        if key in seen:continue
        a=h[:,c]
        keys=(np.int64(1)<<a.astype(np.int64)).sum(1)
        z,ix=np.unique(keys,return_index=True)
        seen.update(z.tolist())
        blocks.append(a[ix])
    blocks.sort(key=len)
    ids=[1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 36, 37, 38, 40, 41, 42, 44, 45, 46, 47, 48, 49]
    blocks=[blocks[i] for i in ids]
    count=sum(map(len,blocks))
    print(count,flush=True)
    rng=np.random.default_rng(171)
    C=np.zeros((53,36),dtype=int)
    for row in C:
        row[rng.choice(36,10,replace=False)]=rng.choice([-1,1],10)
        if row.sum()==0:row[np.nonzero(row)[0][0]]*=-1
    matrices=C@F.reshape(36,-1)
    with tempfile.TemporaryDirectory() as tmp:
        src=Path(__file__).with_name("toe_20261218_exact6.cpp")
        exe=Path(tmp)/'minor'
        subprocess.run(['g++','-O3',str(src),'-o',str(exe)],check=True)
        with tempfile.TemporaryFile('w+') as fp:
            print(count,len(blocks),len(C),file=fp)
            for j,b in enumerate(blocks):
                np.savetxt(fp,b,fmt=str(j)+' %d'*6)
            np.savetxt(fp,matrices,fmt='%d')
            fp.seek(0)
            V=np.loadtxt(subprocess.check_output([str(exe)],stdin=fp).splitlines(),dtype=np.int64)
    assert abs(matrices).max()<=90 and max(map(len,blocks))*216*90**6<2**63
    assert sum(dims)==45 and rank(V)==42
    return C,V,ids,g

def certificate(C,V):
    import sympy as sp
    from sympy.polys.matrices import DomainMatrix
    t=C.sum(1).astype(object)
    x=np.sum((C@Y)*C,axis=1).astype(object)
    S=(C@Y).astype(object)
    G=(C@F.reshape(36,-1)).reshape(-1,40,40).astype(object)
    Q=np.trace(G@G@G,axis1=1,axis2=2)
    basis=np.column_stack([V,t**6,t**4*x,x**3])
    assert rank(np.array(basis%1009,dtype=np.int64))==45
    targets=[t**2*(x-30*t**2)*(x-75*t**2),
             2*t**3*Q-9*24**3*x*t**4,
             t**2*((2*S**2+3*t[:,None]*S-90*t[:,None]**2)**2).sum(1)]
    coeff=[]
    for q in targets:
        M=sp.Matrix(np.column_stack([basis,q]).tolist())
        K=DomainMatrix.from_Matrix(M).to_dense().nullspace().to_Matrix()
        assert K.shape==(1,46) and K[0,-1]!=0
        r=-K[0,:45]/K[0,-1]
        assert M[:,:45]*r.T==M[:,45]
        assert r[44]==0 and r[42]+30*r[43]==0
        coeff.append(list(map(str,r)))
        print('last terms',r[42:])
    assert all(z=='0' for a in coeff[:2] for z in a[42:])
    return coeff

def classify(g):
    import sympy as sp
    A=(Y==-6).astype(int)
    assert np.array_equal(Y,27*np.eye(36,dtype=int)+3-9*A)
    Q=sp.Matrix(A+3*np.eye(36,dtype=int))
    L,piv=Q.row_join(sp.ones(36,1)*8).rref()
    free=sorted(set(range(36))-set(piv))
    assert len(free)==20
    Z=np.array(6*L[:len(piv),:],int)
    assert sp.Matrix(Z.tolist())==6*L[:len(piv),:]
    out=[]
    for n in range(0,2**len(free),8192):
        X0=np.zeros((8192,36),int)
        X0[:,free]=(np.arange(n,n+8192)[:,None]>>np.arange(len(free)))&1
        T=Z[:,-1]-X0@Z[:,:-1].T
        ok=np.all((T==0)|(T==6),axis=1)
        X0[:,piv]=T//6
        out.extend(X0[ok])
    W=np.array(out)
    assert len(W)==3699 and np.all(W.sum(1)==16)
    assert not (W@D%4).any()
    H=P-(W@D).reshape(-1,40,40)//4
    mask=np.all(H@H==72*H,axis=(1,2))
    W,H=W[mask],H[mask]
    assert len(W)==27 and not (B@H).any()
    assert np.all(H[:,adj==4]==9) and np.all(H[:,adj==1]==-3)
    orbit=np.unique(W[0,g],axis=0)
    assert set(map(tuple,orbit))==set(map(tuple,W))
    labels=[]
    for T in H:
        groups=sorted(set(tuple(np.where(r==9)[0]) for r in T))
        assert len(groups)==10 and all(len(c)==4 for c in groups)
        sets=[tuple(i for i,r in enumerate(groups) if set(r)&set(c)) for c in lines]
        assert len(set(sets))==5 and all(sets.count(c)==8 for c in sets)
        lab=[tuple(i for i,c in enumerate(sorted(set(sets))) if j in c) for j in range(10)]
        assert sorted(lab)==list(combinations(range(5),2))
        pairs=[next(lab[j] for j,c in enumerate(groups) if i in c) for i in range(40)]
        assert np.array_equal(T,[[9 if a==b else -3 if set(a)&set(b) else 3 for a in pairs] for b in pairs])
        labels.append(pairs)
    J=(W@W.T==8).astype(int)
    assert np.array_equal(J@J,5*np.eye(27,dtype=int)-4*J+5)
    # Exhibit a double six, and check every incidence via the del Pezzo intersection form.
    six=next(c for c in combinations(range(27),6) if not J[np.ix_(c,c)].any())
    div=[]
    for i in range(27):
        if i in six:div.append([0]+[int(j==i) for j in six])
        else:
            a=J[i,list(six)]
            assert a.sum() in (2,5)
            div.append([1 if a.sum()==2 else 2]+(-a).tolist())
    assert len(set(map(tuple,div)))==27
    assert np.array_equal(np.array(div)@np.diag([1]+[-1]*6)@np.array(div).T,J-np.eye(27))
    return dict(weights=W.tolist(),site_pairs=labels,divisors=div)
if __name__=='__main__':
    C,V,ids,g=run()
    results=dict(ids=ids,coeff=certificate(C,V),**classify(g))
    Path(__file__).with_suffix('.json').write_text(json.dumps(results,separators=(',',':'))+'\n')
