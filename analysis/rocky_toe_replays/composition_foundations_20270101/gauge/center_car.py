"""Reuse SU2 electric center parity for gauge-resolved CAR signs."""
import itertools as it,json
from collections import deque
from pathlib import Path
import numpy as np
from scipy.linalg import eigvalsh
from multivalent import Graph,singlets,corner
P=Path(__file__).parent

def cert(n,E,F):
    strings=[tuple(k for k,(u,v) in enumerate(E) if k<l and (a in (u,v) or b in (u,v))) for l,(a,b) in enumerate(E)]
    states={}
    for e in it.product(range(2),repeat=len(E)):
        occ=tuple(i for i in range(n) if sum(e[k] for k,(u,v) in enumerate(E) if i in (u,v))%2)
        states[e]=occ
    adj={e:[] for e in states};hops={};loops={};nchecks=0
    def add(e,f,d):
        adj[e].append((f,d));adj[f].append((e,(-d)%4))
    for e,occ in states.items():
        for l,(a,b) in enumerate(E):
            if a not in occ or b in occ:continue
            f=list(e);f[l]^=1;f=tuple(f)
            ref=2*sum(min(a,b)<x<max(a,b) for x in occ)%4
            enc=(3+2*sum(e[k] for k in strings[l]))%4
            hops[(e,l)]=(f,ref,enc);add(e,f,(enc-ref)%4)
        for p,face in enumerate(F):
            seq=[]
            for a,b in zip(face,face[1:]+face[:1]):
                if (a,b) in E:seq.append((E.index((a,b)),1))
                else:seq.append((E.index((b,a)),-1))
            f=list(e);phase=len(seq)%4
            for l,sgn in reversed(seq):
                phase=(phase+(2 if sgn<0 else 0)+2*sum(f[k] for k in strings[l]))%4
                f[l]^=1
            f=tuple(f);assert states[f]==occ
            loops[(e,p)]=(f,phase);add(e,f,phase)
    phase={};components=0
    for e in states:
        if e in phase: continue
        phase[e]=0;components+=1;q=deque([e])
        while q:
            u=q.popleft()
            for v,d in adj[u]:
                p=(phase[u]+d)%4;nchecks+=1
                if v not in phase:phase[v]=p;q.append(v)
                else:assert phase[v]==p
    return states,hops,loops,phase,dict(graph_vertices=n,graph_edges=len(E),parity_states=len(states),components=components,matter_shifts=len(hops),magnetic_shifts=len(loops),closed_edge_word_phase_checks=nchecks,phase_inconsistencies=0)

def grid(shape):
    coords=list(it.product(*[range(d) for d in shape]));ix={v:i for i,v in enumerate(coords)};E=[];F=[]
    for v in coords:
        for a in range(len(shape)):
            w=list(v);w[a]+=1
            if w[a]<shape[a]:E.append((ix[v],ix[tuple(w)]))
        for a,b in it.combinations(range(len(shape)),2):
            if v[a]+1>=shape[a] or v[b]+1>=shape[b]:continue
            x=list(v);y=list(v);z=list(v);x[a]+=1;y[a]+=1;y[b]+=1;z[b]+=1
            F.append([ix[v],ix[tuple(x)],ix[tuple(y)],ix[tuple(z)]])
    return len(coords),E,F

def full_ladder(g):
    occ,hops,loops,phase,c=cert(g.n,g.edges,g.loops)
    # Matter basis: last local tensor factor is a fundamental iff occupied.
    def labels(e,v):return tuple(e[l] for l in g.neigh[v])+(int(v in occ[e]),)
    basis=[];groups={}
    for e,ns in occ.items():
        if len(ns)!=2:continue
        ds=[singlets(labels(e,v)).shape[1] for v in range(g.n)]
        for a in it.product(*[range(d) for d in ds]):
            groups.setdefault(e,[]).append(len(basis));basis.append((e,a))
    n=len(basis);H=np.zeros((n,n),complex);K=np.zeros_like(H);cnt=[0,0];mix=0;maxg=0.
    for typ,data in enumerate((hops,loops)):
        for (e,l),tar in data.items():
            if e not in groups:continue
            f=tar[0];ref,enc=(tar[1:]) if typ==0 else (0,tar[1])
            if f not in groups:continue
            # loop table contains both directions so count only lexicographic forward.
            if typ==1 and e>f:continue
            if typ==0:
                u,v=g.edges[l];cs={u:(g.neigh[u].index(l),len(g.neigh[u])),v:(g.neigh[v].index(l),len(g.neigh[v]))}
            else:cs=g.pc[l]
            Cs={}
            for u,(i,j) in cs.items():
                mat,r,_=corner(labels(e,u),labels(f,u),i,j)
                # Matter creation/annihilation should have unit, not CG normalization.
                Cs[u]=mat*2**.25 if typ==0 else mat;maxg=max(maxg,r)
            for i in groups[e]:
                for j in groups[f]:
                    a=basis[i][1];b=basis[j][1]
                    z=1.
                    for u in range(g.n):
                        z*=Cs[u][b[u],a[u]] if u in cs else int(a[u]==b[u])
                    if abs(z)<1e-12:continue
                    cnt[typ]+=1
                    if a!=b:mix+=1
                    H[j,i]+=(1j)**ref*z;H[i,j]+=(-1j)**ref*z
                    K[j,i]+=(1j)**enc*z;K[i,j]+=(-1j)**enc*z
    # Add electric and matter energy (any parity-preserving block commutes with phase).
    d=np.array([.17*sum(e)+.03*sum(occ[e]) for e,a in basis])
    H+=np.diag(d);K+=np.diag(d)
    D=np.array([(1j)**phase[e] for e,a in basis]);err=np.max(abs(K-D[:,None]*H*D[None,:].conj()))
    assert err<1e-10
    spe=np.max(abs(eigvalsh(H)-eigvalsh(K)));assert spe<1e-9
    return dict(full_gauge_invariant_spin_matter_states=n,nonzero_actual_hopping_and_magnetic_entries=cnt,intertwiner_changing_entries=mix,max_local_Gauss_residual=maxg,phase_intertwiner_residual=float(err),spectrum_residual=float(spe))

if __name__=='__main__':
    cases=[]
    for shape in ((2,2),(2,3),(2,2,2)):
        *_,c=cert(*grid(shape));cases.append(c)
    g=Graph([[0,1,4,3],[1,2,5,4]],{0,2,4})
    # orient all edges by bipartite checkerboard; positional CAR sign remains site-major.
    out=dict(parity_graphs=cases,actual_SU2_ladder=full_ladder(g))
    print(json.dumps(out,indent=2));(P/'center_car.json').write_text(json.dumps(out,indent=2)+'\n')
