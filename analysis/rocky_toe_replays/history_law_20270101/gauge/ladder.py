"""Compact SU2 gauge + two fundamental hard-core fermions, shared plaquette strips."""
import itertools as it,json
from pathlib import Path
from functools import lru_cache
from collections import deque
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply,eigsh
from cg import Graph,singlets,corner
ROOT=Path(__file__).parent
@lru_cache(None)
def C(ki,li,i,j):
    mat,r,_=corner(ki,li,i,j)
    return mat,r

def make_graph(L):
    n=L+1
    loops=[[i,i+1,n+i+1,n+i] for i in range(L)]
    return Graph(loops,{v for v in range(2*n) if ((v//n)+(v%n))%2==0})

def configurations(g):
    m=len(g.edges);n=g.n
    cyc=[sum(1<<e for e in pe) for pe in g.pe]
    cycles=[0]
    for c in cyc:cycles+= [v^c for v in cycles]
    # choose a spanning tree; path parity solves center Gauss for a pair
    adj=[[]for _ in range(n)];tree=[[]for _ in range(n)];seen={0};q=deque([0])
    for l,(u,v) in enumerate(g.edges):adj[u].append((v,l));adj[v].append((u,l))
    while q:
        u=q.popleft()
        for v,l in adj[u]:
            if v not in seen:seen.add(v);q.append(v);tree[u].append((v,l));tree[v].append((u,l))
    assert len(seen)==n
    occ={}
    for a,b in it.combinations(range(n),2):
        q=deque([(a,0)]);seen={a};path=None
        while q:
            v,p=q.popleft()
            if v==b:path=p;break
            for w,l in tree[v]:
                if w not in seen:seen.add(w);q.append((w,p^(1<<l)))
        assert path is not None
        for c in cycles:
            e=tuple((path^c)>>j&1 for j in range(m));assert e not in occ
            assert (a,b)==tuple(i for i in range(n) if sum(e[k] for k in g.neigh[i])%2)
            occ[e]=(a,b)
    return occ

def matrices(L):
    g=make_graph(L);n=g.n;E=g.edges;occ=configurations(g)
    strings=[tuple(k for k,(u,v) in enumerate(E) if k<l and (a in (u,v) or b in (u,v))) for l,(a,b) in enumerate(E)]
    def labels(e,v):return tuple(e[l] for l in g.neigh[v])+(int(v in occ[e]),)
    basis=[];groups={}
    for e,ns in occ.items():
        ds=[singlets(labels(e,v)).shape[1] for v in range(n)]
        for a in it.product(*[range(d) for d in ds]):
            groups.setdefault(e,[]).append(len(basis));basis.append((e,a))
    dim=len(basis);m=len(E)
    RR=[[],[]];CC=[[],[]];VV=[[],[]];EE=[[],[]];trans={e:[]for e in occ};gauss=0.;counts=[0,0]
    for e,ns in occ.items():
        for typ in (0,1):
            if typ==0:
                seq=[]
                for l,(u,v) in enumerate(E):
                    if u not in ns or v in ns:continue
                    f=list(e);f[l]^=1;f=tuple(f)
                    ref=2*sum(min(u,v)<x<max(u,v) for x in ns)%4
                    enc=(3+2*sum(e[k] for k in strings[l]))%4
                    cs={u:(g.neigh[u].index(l),len(g.neigh[u])),v:(g.neigh[v].index(l),len(g.neigh[v]))}
                    seq.append((f,ref,enc,cs))
            else:
                seq=[]
                for p,face in enumerate(g.loops):
                    edges=[]
                    for u,v in zip(face,face[1:]+face[:1]):
                        if (u,v) in E:edges.append((E.index((u,v)),1))
                        else:edges.append((E.index((v,u)),-1))
                    f=list(e);phase=len(edges)%4
                    for l,sgn in reversed(edges):
                        phase=(phase+(2 if sgn<0 else 0)+2*sum(f[k] for k in strings[l]))%4
                        f[l]^=1
                    f=tuple(f)
                    if e>f:continue
                    seq.append((f,0,phase,g.pc[p]))
            for f,ref,enc,cs in seq:
                assert f in groups
                d=(enc-ref)%4;trans[e].append((f,d));trans[f].append((e,-d%4))
                Cs={}
                for u,(i,j) in cs.items():
                    mat,r=C(labels(e,u),labels(f,u),i,j)
                    Cs[u]=mat*2**.25 if typ==0 else mat;gauss=max(gauss,r)
                for i in groups[e]:
                    for j in groups[f]:
                        a=basis[i][1];b=basis[j][1];z=1.
                        for u in range(n):z*=Cs[u][b[u],a[u]] if u in cs else int(a[u]==b[u])
                        if abs(z)<1e-12:continue
                        counts[typ]+=1;RR[typ]+=[j,i];CC[typ]+=[i,j];VV[typ]+=[(1j)**ref*z,(-1j)**ref*z];EE[typ]+=[(1j)**enc*z,(-1j)**enc*z]
    phase={}
    for e in occ:
        if e in phase:continue
        phase[e]=0;q=deque([e])
        while q:
            u=q.popleft()
            for v,d in trans[u]:
                z=(phase[u]+d)%4
                if v not in phase:phase[v]=z;q.append(v)
                else:assert phase[v]==z
    H=[sparse.csr_matrix((VV[k],(RR[k],CC[k])),shape=(dim,dim)) for k in (0,1)]
    Henc=[sparse.csr_matrix((EE[k],(RR[k],CC[k])),shape=(dim,dim)) for k in (0,1)]
    z=np.array([(1j)**phase[e] for e,a in basis]);Z=sparse.diags(z)
    err=max(max(abs((K-Z@V@Z.conj().T).data),default=0) for K,V in zip(Henc,H));assert err<1e-10
    diag=np.array([.75*sum(e) for e,a in basis]);E0=sparse.diags(diag)
    # Start nearest-neighbor pair at the first vertical rung, minimal flux string.
    v0=L+1;e0=tuple(int((u,v)==(0,v0) or (v,u)==(0,v0)) for u,v in E)
    assert occ[e0]==(0,v0);assert len(groups[e0])==1
    x=np.zeros(dim,complex);x[groups[e0][0]]=1
    displacement=np.array([sum(v%(L+1) for v in occ[e]) for e,a in basis],float)
    # local field/charge correlation and exact current operators
    near=np.array([sum(e[k] for k,(u,v) in enumerate(E) if u%(L+1)<=1 and v%(L+1)<=1) for e,a in basis],float)
    Nfar=np.array([sum(v%(L+1)>=2 for v in occ[e]) for e,a in basis],float)
    out=[]
    for t,B,Ecouple in ((.45,.38,.52),(0,.38,.52),(.45,0,.52),(.45,.38,.12)):
        h=Ecouple*E0-t*H[0]-B*H[1]
        sol=expm_multiply(-1j*h,x,start=0,stop=2,num=5,endpoint=True,traceA=-1j*h.diagonal().sum())
        rec=[]
        for y in sol:
            p=abs(y)**2;assert abs(p.sum()-1)<1e-10
            dd=float(np.dot(p,displacement));ne=float(np.dot(p,near))
            rec.append([dd,float(np.dot(p,diag)),float(np.vdot(y,H[1]@y).real),float(np.dot(p,Nfar)),float(np.dot(p,near*displacement)-ne*dd)])
        out.append(dict(t=t,B=B,electric=Ecouple,times=rec))
    # A neutral field (magnetic) cannot alter total matter occupations; matter hops can alter flux.
    def comm_diag(op,d):
        M=op.tocoo();v=M.data*(d[M.row]-d[M.col])
        return float(np.linalg.norm(v)),float(max(abs(v),default=0))
    mag_charge=comm_diag(H[1],displacement);matter_flux=comm_diag(H[0],diag);mag_flux=comm_diag(H[1],diag)
    assert mag_charge==(0.,0.) and matter_flux[1]>0
    assert max(abs(t[0]) for t in out[1]['times'])<1e-9
    return dict(plaquettes=L,sites=n,physical_dim=dim,parity_configs=len(occ),hopping_magnetic_nonzero_entries=counts,gauge_projection_residual=gauss,phase_intertwiner_residual=float(err),magnetic_charge_commutator=mag_charge,matter_flux_commutator=matter_flux,magnetic_flux_commutator=mag_flux,trajectories=out)

if __name__=='__main__':
    rows=[]
    for L in (2,3,4,5,6):
        r=matrices(L);rows.append(r);print(L,r['physical_dim'],flush=True)
    (ROOT/'ladder.json').write_text(json.dumps(rows,indent=2)+'\n')
