"""Exact finite spin-1/2 thin periodic quotients of degree-seven doubled cubic graph."""
import numpy as np,itertools as it,json
from pathlib import Path
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh_tridiagonal
from odd_cubic import D,loops,sg
def enumerate_configs(shape,target,targets_B=None):
    coords=list(it.product(*(range(l)for l in shape)));idx={x:i for i,x in enumerate(coords)}
    N=len(coords); ends=np.array([[idx[tuple((np.array(x)+d)%shape)]for d in D]for x in coords])
    need=np.array([target]*N if targets_B is None else targets_B)
    opts=[]
    for x in range(N):
        opt=[]
        for inds in it.combinations(range(7),target):
            opt.append((sum(1<<i for i in inds),np.bincount(ends[x,list(inds)],minlength=N)))
        opts.append(opt)
    tail=np.zeros((N+1,N),int)
    for x in reversed(range(N)):tail[x]=tail[x+1]+np.bincount(ends[x],minlength=N)
    ans=[]
    def go(x,mas,c):
        if x==N:
            ans.append(mas);return
        for s,b in opts[x]:
            d=c-b
            if np.all(d>=0) and np.all(d<=tail[x+1]):go(x+1,mas|(s<<(7*x)),d)
    go(0,0,need)
    return sorted(ans),coords,idx,ends
def poles(H,b,e,steps=60):
    norm=np.linalg.norm(b)
    if norm<1e-12:return {}
    v=b/norm;old=np.zeros_like(v);Q=np.zeros((len(b),steps),complex);aaa=[];bbb=[];beta=0
    Hs=H.astype(complex)
    for j in range(steps):
        Q[:,j]=v;w=Hs@v-beta*old
        a=np.vdot(v,w).real;w-=a*v
        for _ in range(2):w-=Q[:,:j+1]@(Q[:,:j+1].conj().T@w)
        aaa.append(a);beta=np.linalg.norm(w)
        if beta<1e-10 or j==steps-1:break
        bbb.append(beta);old=v;v=w/beta
    ev,U=eigh_tridiagonal(aaa,bbb)
    weights=abs(U[0])**2
    nonzero=[(float(x-e),float(y))for x,y in zip(ev,weights)if y>1e-5]
    fs=np.vdot(b,H@b-e*b).real
    return dict(variance=float(norm**2),f_sum=float(fs),first_poles=nonzero[:4])
def run(shape):
    states,coords,idx,ends=enumerate_configs(shape,3)
    N=len(coords);n=len(states);ind={s:i for i,s in enumerate(states)}
    # Keep all plaquette terms in finite quotient with multiplicity, as obtained by periodic quotient.
    masks=[]
    for x in coords:
        for edges in loops:
            plus=minus=0
            for y,i,a in edges:
                p=7*idx[tuple((np.array(x)+y)%shape)]+i
                if a==1:plus|=1<<p
                else:minus|=1<<p
            if plus.bit_count()!=2 or minus.bit_count()!=2 or plus&minus:continue
            masks.append((plus,minus))
    rows=[];cols=[]
    for i,s in enumerate(states):
        for p,m in masks:
            if ((s&p)==p and (s&m)==0)or((s&m)==m and (s&p)==0):
                rows.append(ind[s^(p|m)]);cols.append(i)
    H=coo_matrix((-np.ones(len(rows)),(rows,cols)),shape=(n,n)).tocsr()
    assert not(H-H.T).nnz
    e,g=eigsh(H,k=1,which='SA',v0=np.ones(n),tol=1e-12)
    e=float(e[0]);g=g[:,0]
    assert np.linalg.norm(H@g-e*g)<1e-8
    # measure electric transverse E signs in two directions.
    obs=[]
    for qaxis in range(3):
        if shape[qaxis]<=1:continue
        for daxis in range(3):
            if daxis==qaxis:continue
            coeff=np.exp(2j*np.pi*np.array(coords)[:,qaxis]/shape[qaxis])/np.sqrt(2*N)
            v=np.array([sum(c*(((s>>(7*x+daxis+1))&1)-((s>>(7*x+daxis+4))&1))for x,c in enumerate(coeff))for s in states])
            b=v*g; b-=g*np.vdot(g,b)
            obs.append(dict(qaxis=qaxis,daxis=daxis,**poles(H,b,e)))
    # Total charge transfer matrix norm from filled B, empty A: one allowed hop per empty link, 4N exactly.
    # A marked charge pair per bond distinguishes destinations, except physically parallel links. Electric states differ, always orthogonal for fixed initial s and edge.
    occ=np.zeros(7)
    for s,gx in zip(states,g):
        for x in range(N):
            for d in range(7):occ[d]+=gx**2*((s>>(7*x+d))&1)/N
    assert abs(sum(occ)-3)<1e-9
    from scipy.sparse.csgraph import connected_components
    ncomp,labs=connected_components(H)
    comp=np.bincount(labs)
    # conserved electric winding along each axial direction (cut flux divided by axis length).
    sectors={}
    for si,s in enumerate(states):
        w=tuple(sum(int(((s>>(7*x+i+1))&1)-((s>>(7*x+i+4))&1))for x in range(N))for i in range(3))
        sectors.setdefault(w,[]).append(si)
    # zero and unit winding energies if present
    energies={}
    for w in [(0,0,0)]+[tuple(shape[i] if j==i else 0 for j in range(3))for i in range(3)]:
        ids=sectors.get(w,[])
        if not ids:continue
        h=H[ids,:][:,ids]
        en=float(eigsh(h,k=1,which='SA',v0=np.ones(len(ids)),tol=1e-10,return_eigenvectors=False)[0]) if len(ids)>1 else float(h[0,0])
        energies[str(w)]=dict(states=len(ids),energy=en)

    return dict(shape=shape,states=n,ring_entries=H.nnz,plaquette_terms=len(masks),components=ncomp,largest_component=int(max(comp)),ground=e,probes=obs,occupancy=occ.tolist(),allowed_charge_hops=4*N,winding_energies=energies)
if __name__=='__main__':
 out=dict(scope='exact thin periodic quotients, no thermodynamic photon claim',controls=[run(s)for s in [(2,1,1),(3,1,1),(2,2,1),(4,1,1)]])
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
 for c in out['controls']:print(c['shape'],c['states'],c['components'],c['ground'],[(p['qaxis'],p['daxis'],p.get('first_poles',[[]])[0])for p in c['probes']])
