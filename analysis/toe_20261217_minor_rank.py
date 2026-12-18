from cone20 import *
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
    dims=molien(g)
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
    rand=np.random.default_rng(20)
    for j in range(18):
        blocks.append(h[:,rand.choice(40,12,replace=False)])
    count=sum(map(len,blocks))
    print(len(blocks),sum(map(len,blocks)),flush=True)
    F=np.rint(24*(N@X@N.T)).astype(np.int64)
    rng=np.random.default_rng(171)
    C=rng.integers(p,size=(48,36))
    matrices=(C@F.reshape(36,-1))%p
    with tempfile.TemporaryDirectory() as tmp:
        src=Path(__file__).with_name('minors.cpp')
        exe=Path(tmp)/'minor'
        subprocess.run(['g++','-O3',str(src),'-o',str(exe)],check=True)
        with tempfile.TemporaryFile('w+') as fp:
            print(count,len(blocks),len(C),file=fp)
            for j,b in enumerate(blocks):
                if b.shape[1]==6:b=np.hstack([b,b])
                np.savetxt(fp,b,fmt=str(j)+' %d'*12)
            np.savetxt(fp,matrices,fmt='%d')
            fp.seek(0)
            V=np.loadtxt(subprocess.check_output([str(exe)],stdin=fp).splitlines(),dtype=int)%p
    np.save('sample.npy',V)
    a=rank(V)
    b=rank(np.column_stack([V,(C.sum(1)%p)**6%p]))
    print(a,b)
    return dict(dims=dims.tolist(),orbits=len(blocks),rank=a,augmented=b)
if __name__=='__main__':Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2)+'\n')
