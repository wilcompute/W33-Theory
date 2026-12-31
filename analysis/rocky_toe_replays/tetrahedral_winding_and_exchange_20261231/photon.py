import numpy as np,itertools,json,math
from pathlib import Path
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh,expm_multiply

def cube():
    xyz=list(itertools.product(range(2),repeat=3));ix={x:i for i,x in enumerate(xyz)}
    edges=[];ex={}
    for x in xyz:
        for j in range(3):
            if x[j]==0:
                y=list(x);y[j]=1;l=len(edges);edges.append((ix[x],ix[tuple(y)]));ex[ix[x],ix[tuple(y)]]=l
    G=np.zeros((8,12),int)
    for l,(x,y) in enumerate(edges):G[x,l]=1;G[y,l]=-1
    path=np.zeros((8,12),int);tree=[]
    for x in xyz[1:]:
        j=max(i for i,v in enumerate(x) if v);z=list(x);z[j]=0
        l=ex[ix[tuple(z)],ix[x]];tree.append(l)
        path[ix[x]]=path[ix[tuple(z)]];path[ix[x],l]+=1
    chords=[l for l in range(12) if l not in tree]
    B=np.empty((12,len(chords)),int)
    for i,l in enumerate(chords):
        x,y=edges[l];B[:,i]=path[x]-path[y];B[l,i]+=1
    assert np.all(G@B==0) and np.array_equal(B[chords,:],np.eye(5))
    pl=[]
    for i,j in itertools.combinations(range(3),2):
        other=3-i-j
        for side in range(2):
            x=[0,0,0];x[other]=side;x1=x.copy();x1[i]=1;x2=x1.copy();x2[j]=1;x3=x.copy();x3[j]=1
            b=np.zeros(12,int)
            for a,c,sgn in [(x,x1,1),(x1,x2,1),(x3,x2,-1),(x,x3,-1)]:b[ex[ix[tuple(a)],ix[tuple(c)]]]=sgn
            assert np.all(G@b==0);pl.append(b[chords])
    paths=[]
    for perm in itertools.permutations(range(3)):
        x=[0,0,0];ps=[]
        for j in perm:
            y=x.copy();y[j]=1;ps.append(ex[ix[tuple(x)],ix[tuple(y)]]);x=y
        paths.append(ps)
    return xyz,edges,G,path,B,chords,pl,paths

def run(M,K,e=1.,h=.4,full=True):
    xyz,edges,G,path,B,chords,pl,paths=cube()
    rows=np.array(list(itertools.product(range(-M,M+1),repeat=5)),int);ix={tuple(z):i for i,z in enumerate(rows)};D=len(rows)
    def shift(d):
        a=[];b=[]
        for i,z in enumerate(rows):
            y=tuple(z+d)
            if y in ix:a.append(ix[y]);b.append(i)
        return sp.csr_matrix((np.ones(len(a)),(a,b)),shape=(D,D))
    Hmag=sp.csr_matrix((D,D))
    for p in pl:
        S=shift(p);Hmag-=K*(S+S.T)/2
    E=rows@B.T
    Hs=[sp.diags(e*np.sum((E+q)**2,axis=1)/2)+Hmag for q in path]
    ground=[]
    for i in [0,1,3,7]:
        if K==0:
            z=Hs[i].diagonal();j=np.argmin(z);v=np.zeros(D);v[j]=1;ground.append((float(z[j]),v))
        else:
            ev,V=eigsh(Hs[i],k=1,which='SA',tol=1e-10,v0=np.ones(D));ground.append((float(ev[0]),V[:,0]))
    psi=ground[0][1];v0=ground[0][0];static=[]
    for (x,(v,p)) in zip([1,3,7],ground[1:]):
        q=G@path[x];lower=e/2*q@np.linalg.pinv(G@G.T)@q;upper=e/2*np.sum(path[x]**2)
        assert lower-1e-7<=v-v0<=upper+1e-7
        static.append(dict(distance=int(sum(xyz[x])),potential=v-v0,coulomb=float(lower),string=float(upper)))
    shifts=[]
    for l,(x,y) in enumerate(edges):
        z=path[x]-path[y];z[l]+=1;d=z[chords];assert np.array_equal(B@d,z);shifts.append(shift(d))
    vs=[]
    for P in paths:
        a=psi.copy()
        for l in P:a=shifts[l]@a
        vs.append(a)
    gram=np.array(vs)@np.array(vs).T;z=sum(vs)
    coefficient=float(np.dot(z,z)/36)
    # Pair loop geometry and direct compact Wilson comparator (open cutoff differs at boundaries).
    dpath=[]
    for P in paths:
        b=np.zeros(12,int);b[P]=1;dpath.append((b-path[7])[chords])
    bylen={4:[],6:[]};direct={4:[],6:[]};diff=0.
    for i,j in itertools.combinations(range(6),2):
        ell=len(set(paths[i])^set(paths[j]));assert ell in bylen
        bylen[ell].append(float(gram[i,j]))
        w=float(np.dot(psi,shift(dpath[i]-dpath[j])@psi));direct[ell].append(w)
        diff=max(diff,abs(w-gram[i,j]))
    assert len(bylen[4])==6 and len(bylen[6])==9
    # exact leading path probability, finite cutoff path operators may have losses
    assert coefficient<=1.+1e-12
    if K==0:assert abs(coefficient-1/6)<1e-10
    out=dict(M=M,K=K,dimension=D,static=static,coefficient=coefficient,path_gram=gram.tolist(),mean_diag=float(np.trace(gram)/6),mean_offdiag=float((gram.sum()-np.trace(gram))/30),pair_loop_averages={str(k):float(np.mean(v)) for k,v in bylen.items()},direct_wilson_averages={str(k):float(np.mean(v)) for k,v in direct.items()},max_cutoff_gram_error=diff)
    if full:
        blocks=[[None]*8 for _ in range(8)]
        for i in range(8):blocks[i][i]=Hs[i]
        for l,(x,y) in enumerate(edges):blocks[y][x]=-h*shifts[l];blocks[x][y]=-h*shifts[l].T
        H=sp.bmat(blocks,format='csr');start=np.zeros(8*D,complex);start[:D]=psi
        times=[]
        for s in (.1,.05,.025):
            zz=expm_multiply(-1j*s*H,start)[7*D:];prob=np.vdot(zz,zz).real
            rate=prob/(h*s)**6;fid=abs(np.vdot(z,zz))**2/(np.vdot(z,z).real*prob)
            times.append(dict(time=s,prob=float(prob),scaled=float(rate),conditional_fidelity=float(fid)))
        assert abs(times[-1]['scaled']-coefficient)<.02
        assert times[-1]['conditional_fidelity']>.95
        out['exact_dynamics']=times
    # gauge-invariant Wilson fluctuation frequency first moment in actual neutral vacuum
    W=shift(pl[0]);vec=W@psi;vec-=np.vdot(psi,vec)*psi
    cov=np.vdot(vec,vec).real;fm=np.vdot(vec,(Hs[0]-v0*sp.eye(D))@vec).real
    out.update(wilson_variance=float(cov),wilson_mean_frequency=float(fm/cov))
    return out
if __name__=='__main__':
    out=[run(M,K,full=(M==1 or K in (0.,2.,8.))) for M in (1,2) for K in (0.,.5,2.,8.)]+[run(3,8.,full=False)]
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',len(out))
    for x in out:print(x['M'],x['K'],x['coefficient'],x['mean_diag'],x['mean_offdiag'],x['static'][-1],x.get('exact_dynamics',[None])[-1])
