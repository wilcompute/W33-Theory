"""SU2 CG-corner factorization on multivalent graphs, with directed flag relay."""
import itertools as it, math, json
from functools import lru_cache
from pathlib import Path
import numpy as np
import scipy.linalg as la
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh
ROOT=Path(__file__).parent

def kron_all(items):
    m=np.array([[1.]])
    for a in items:m=np.kron(m,a)
    return m
@lru_cache(None)
def singlets(ks):
    ds=[k+1 for k in ks];size=math.prod(ds)
    z=np.zeros(size);jp=np.zeros((size,size))
    for i,k in enumerate(ks):
        m=k/2-np.arange(k+1)
        Jp=np.diag(np.sqrt((k/2-m[1:])*(k/2+m[1:]+1)),1)
        jp+=kron_all([Jp if j==i else np.eye(d) for j,d in enumerate(ds)])
        z+=np.diag(kron_all([np.diag(m) if j==i else np.eye(d) for j,d in enumerate(ds)]))
    zero=np.flatnonzero(abs(z)<1e-12)
    if not len(zero):return np.empty((size,0))
    ker=la.null_space(jp[:,zero]);Q=np.zeros((size,ker.shape[1]));Q[zero,:]=ker
    # Deterministic orthonormal basis from projector columns.
    P=Q@Q.T;out=[]
    for j in range(size):
        v=P[:,j].copy()
        for w in out:v-=w*np.dot(w,v)
        if np.linalg.norm(v)>1e-9:out.append(v/np.linalg.norm(v))
    return np.column_stack(out) if out else np.empty((size,0))

def A(k,l,a):
    if abs(k-l)!=1:return np.zeros((l+1,k+1))
    u=np.zeros((l+1,k+1));d=k+1
    for b in range(k+1):
        m=k/2-b;mp=m+a/2;bp=round(l/2-mp)
        if not 0<=bp<=l:continue
        if l==k+1:
            coeff=math.sqrt((k/2+a*m+1)/d)
        else:
            coeff=-a*math.sqrt(max(0,(k/2-a*m)/d))
        u[bp,b]=coeff*(d/(l+1))**.25
    return u

def corner(ks,ls,i,j):
    if any(k!=l for v,(k,l) in enumerate(zip(ks,ls)) if v not in (i,j)):return None
    if abs(ks[i]-ls[i])!=1 or abs(ks[j]-ls[j])!=1:return None
    out=sum(a*kron_all([A(k,l,a) if v==i else A(k,l,-a) if v==j else np.eye(k+1) for v,(k,l) in enumerate(zip(ks,ls))]) for a in (1,-1))
    Q=singlets(ks);R=singlets(ls)
    C=R.T@out@Q
    err=np.linalg.norm(out@Q-R@C)
    assert err<1e-9
    back=sum(a*kron_all([A(l,k,a) if v==i else A(l,k,-a) if v==j else np.eye(k+1) for v,(k,l) in enumerate(zip(ks,ls))]) for a in (1,-1))
    sign=(ls[i]-ks[i])*(ls[j]-ks[j])
    adjerr=np.linalg.norm(back.T-sign*out)
    assert adjerr<1e-9
    return C,err,adjerr

class Graph:
    def __init__(self,loops,part):
        self.loops=loops; self.n=max(max(x) for x in loops)+1
        und=sorted({tuple(sorted((x,y))) for lp in loops for x,y in zip(lp,lp[1:]+lp[:1])})
        self.edges=[(u,v) if u in part else (v,u) for u,v in und]; assert all(u in part and v not in part for u,v in self.edges)
        self.neigh=[tuple(i for i,e in enumerate(self.edges) if v in e) for v in range(self.n)]
        self.pc=[];self.pe=[]
        for lp in loops:
            signed=[]
            for u,v in zip(lp,lp[1:]+lp[:1]):
                ed=self.edges.index((u,v)) if (u,v) in self.edges else self.edges.index((v,u))
                signed.append((ed,(u,v) in self.edges))
            self.pe.append(tuple(i for i,_ in signed));cs={}
            for k,v in enumerate(lp):
                x,s=signed[k-1];y,t=signed[k];assert s!=t
                cs[v]=(self.neigh[v].index(x if s else y),self.neigh[v].index(y if s else x))
            self.pc.append(cs)
    def phys(self,K):
        out=[]
        for ks in it.product(range(K+1),repeat=len(self.edges)):
            js=[tuple(ks[e] for e in es) for es in self.neigh]
            dim=[singlets(k).shape[1] for k in js]
            for a in it.product(*[range(d) for d in dim]):out.append((ks,a))
        return out
    def wilson(self,K):
        basis=self.phys(K);W=[];signbad=0;rs=0;ar=0;badnorm=[]
        for p,cs in enumerate(self.pc):
            w=np.zeros((len(basis),len(basis)));wrong=np.zeros_like(w)
            for i,(ks,aa) in enumerate(basis):
                for j,(ls,bb) in enumerate(basis):
                    if any(abs(a-b)!=1 if e in self.pe[p] else a!=b for e,(a,b) in enumerate(zip(ks,ls))):continue
                    t=1.;phase=1j**0
                    for v,es in enumerate(self.neigh):
                        l=tuple(ls[e] for e in es);k=tuple(ks[e] for e in es)
                        if v not in cs:t*=int(aa[v]==bb[v]);continue
                        a,b=cs[v];C,r,d=corner(k,l,a,b);rs=max(rs,r);ar=max(ar,d)
                        t*=C[bb[v],aa[v]]
                        if (l[a]-k[a])*(l[b]-k[b])==-1:phase*=1j
                    assert abs(phase.imag)<1e-9
                    w[j,i]=t;wrong[j,i]=t*phase.real
                    if abs(t)>1e-9 and phase.real==-1:signbad+=1
            assert np.max(abs(w-w.T))<1e-9 and np.max(abs(wrong-wrong.T))<1e-9
            W.append(w);badnorm.append(float(np.linalg.norm(w-wrong)))
        return basis,W,dict(sign_flipped_entries=signbad,naive_hermitian_corner_difference_norms=badnorm,max_local_Gauss_residual=rs,max_adjoint_sign_residual=ar)

def symD(U,k):
    S=np.zeros((2**k,k+1))
    for n in range(2**k):
        b=n.bit_count();S[n,b]=1/math.sqrt(math.comb(k,b))
    return math.sqrt(k+1)*S.T@kron_all([U]*k)@S

def randomU(rng):
    a,b,c,d=rng.normal(size=4);n=math.sqrt(a*a+b*b+c*c+d*d)
    return np.array([[a+1j*b,c+1j*d],[-c+1j*d,a-1j*b]])/n

def values(g,bs,Us):
    # Evaluation of actual normalized spin network polynomials.
    W=[[symD(U,k) for k in range(max(max(k) for k,_ in bs)+1)] for U in Us]
    vals=[]
    for ks,aa in bs:
        terms=[]
        for e,((u,v),k) in enumerate(zip(g.edges,ks)):terms.extend((W[e][k],[2*e,2*e+1]))
        for v,es in enumerate(g.neigh):
            labels=[2*e+(g.edges[e][1]==v) for e in es]
            k=tuple(ks[e] for e in es)
            t=singlets(k)[:,aa[v]].reshape(tuple(x+1 for x in k))
            terms.extend((t,labels))
        vals.append(np.einsum(*terms,[],optimize='greedy'))
    return np.array(vals)

def check_graph(g,name):
    b,W,diag=g.wilson(2)
    b0=[i for i,(k,a) in enumerate(b) if max(k)<=1]
    rng=np.random.default_rng(173)
    err=0.
    for s in range(12):
        Us=[randomU(rng) for _ in g.edges];val=values(g,b,Us)
        for p,lp in enumerate(g.loops):
            U=np.eye(2,dtype=complex)
            for u,v in zip(lp,lp[1:]+lp[:1]):
                if (u,v) in g.edges:U=U@Us[g.edges.index((u,v))]
                else:U=U@Us[g.edges.index((v,u))].conj().T
            tr=np.trace(U)
            # Incoming k<=1 implies the product has no spin beyond cutoff 2.
            err=max(err,float(np.max(abs(val@W[p][:,b0]-tr*val[b0]))))
    assert err<1e-8,(name,err)
    # In shared-vertex graph, compare different intertwiners at same edge labels.
    mixes=sum(abs(w[i,j])>1e-9 for w in W for i,(k,a) in enumerate(b) for j,(l,bb) in enumerate(b) if any(s!=t for s,t in zip(a,bb)))
    return dict(graph=name,spin_network_dimension=len(b),fundamental_inputs=len(b0),max_vertex_singlet_multiplicity=max(singlets(tuple(k[e] for e in es)).shape[1] for k,_ in b for es in g.neigh),max_pointwise_Wilson_residual=err,intertwiner_label_changing_entries=int(mixes),**diag)

def relay(g,base):
    # j=0,1/2; degree<=3 yields unique singlets, so per invariant base sector
    # 8 flags uniquely determine half-link labels.
    flags=[(p,v) for p,lp in enumerate(g.loops) for v in lp];nf=len(flags);dim=2**nf
    bit=lambda s,p,v:(s>>flags.index((p,v)))&1
    def ks(s,v):
        return tuple(base[e]^sum(bit(s,p,v) for p,lp in enumerate(g.loops) if v in lp and e in g.pe[p])%2 for e in g.neigh[v])
    D=[];H=np.zeros((dim,dim));caches={}
    for s in range(dim):
        fcost=sum(bit(s,p,u)!=bit(s,p,v) for p,lp in enumerate(g.loops) for u,v in zip(lp,lp[1:]+lp[:1]))
        lcost=sum(ks(s,u)[g.neigh[u].index(e)]!=ks(s,v)[g.neigh[v].index(e)] for e,(u,v) in enumerate(g.edges))
        D.append((fcost+lcost)/2)
        for j,(p,v) in enumerate(flags):
            t=s^(1<<j);a,b=g.pc[p][v];ki=ks(s,v);li=ks(t,v)
            assert singlets(ki).shape[1]==1 and singlets(li).shape[1]==1
            key=(ki,li,a,b)
            if key not in caches:caches[key]=corner(ki,li,a,b)[0][0,0]
            # Forward flag applies C. Reverse flag uses C†, independently of naive adjoint sign.
            if bit(s,p,v)==0:H[t,s]=caches[key]
            else:
                key=(li,ki,a,b)
                if key not in caches:caches[key]=corner(li,ki,a,b)[0][0,0]
                H[t,s]=caches[key]
    D=np.array(D);P=np.flatnonzero(D==0);Q=np.flatnonzero(D>0);assert len(P)==4
    assert np.max(abs(H-H.T))<1e-10
    # At every ground state, a one corner defect has cost Delta=2. Counterterm diagonal in flags/half labels.
    assert all(D[s^(1<<j)]==2 for s in P for j in range(nf))
    D2=np.sum(H**2,axis=0)/2
    V=H[np.ix_(P,Q)];B=H[np.ix_(Q,Q)];R=1/D[Q]
    assert np.max(abs(np.diag(D2[P])-((V*R)@V.T)))<1e-10
    T=(V*(R**2*D2[Q]))@V.T - (V*R)@B@np.diag(R)@B@(V.T*R[:,None])
    exact=np.zeros_like(T)
    allphys,w,_=g.wilson(1)
    for i,s in enumerate(P):
        k=tuple(ks(s,u)[g.neigh[u].index(e)] for e,(u,v) in enumerate(g.edges));ii=allphys.index((k,(0,)*g.n))
        for p,lp in enumerate(g.loops):
            t=s^sum(1<<flags.index((p,v)) for v in lp);j=list(P).index(t)
            l=tuple(ks(t,u)[g.neigh[u].index(e)] for e,(u,v) in enumerate(g.edges));jj=allphys.index((l,(0,)*g.n))
            exact[j,i]=-2.5*w[p][jj,ii]
    assert np.max(abs(T-np.diag(np.diag(T))-exact))<1e-10
    # Explicit local-cluster D4 decomposition. Disconnected two-corner terms must cancel.
    clerr=0.;cluster_res=0.;pair_count=0;remote=0
    for i,s in enumerate(P):
        cl={}
        for a in range(nf):
            t=s^(1<<a)
            for b in range(nf):
                u=t^(1<<b)
                k=tuple(sorted((a,b)))
                cl[k]=cl.get(k,0)+H[t,s]**2*H[u,t]**2/(D[t]**2*2)
        # All return flag paths only visit <=2 corners. Query the actual mismatch denominators.
        for a,b,c in it.product(range(nf),repeat=3):
            t=s^(1<<a);u=t^(1<<b);v=u^(1<<c)
            if not D[t] or not D[u] or not D[v]:continue
            diff=int(s^v)
            if diff.bit_count()!=1:continue
            d=diff.bit_length()-1
            k=tuple(sorted(set((a,b,c,d))))
            assert len(k)<=2
            cl[(k[0],k[-1])]-=H[t,s]*H[u,t]*H[v,u]*H[s,v]/(D[t]*D[u]*D[v])
        clerr=max(clerr,abs(sum(cl.values())-T[i,i]))
        for (a,b),x in cl.items():
            p,v=flags[a];q,u=flags[b]
            if v!=u and (v,u) not in g.edges and (u,v) not in g.edges:
                remote+=1;cluster_res=max(cluster_res,abs(x))
            if abs(x)>1e-10:pair_count+=1
    assert clerr<1e-9 and cluster_res<1e-9,(clerr,cluster_res)
    D4=np.zeros(dim);D4[P]=-np.diag(T)
    # Only ground values used for ED control; off-ground arbitrary local extension impacts >=6 order.
    # ED no assertion on high-energy locality of the arbitrary zero extension.
    vals=la.eigvalsh(exact)
    out=[]
    for h in (.06,.035,.02):
        mat=diags(D+h*h*D2+h**4*D4)-h*csr_matrix(H)
        ev=np.sort(eigsh(mat,k=len(P),which='SA',tol=1e-12,return_eigenvectors=False))
        out.append(dict(h=h,max_scaled_error=float(np.max(abs(ev/h**4-vals)))))
    return dict(base=base,ambient_dim=dim,ground_dim=len(P),fourth_order_offdiag_error=float(np.max(abs(T-np.diag(np.diag(T))-exact))),diagonal_counterterm=np.diag(T).tolist(),disconnected_pair_cancel_max=cluster_res,disconnected_pair_controls=remote,cluster_decomposition_error=clerr,nonzero_cluster_count=pair_count,physical_effective_spectrum=vals.tolist(),finite_h_ED=out)

def relay_bias(g):
    flags=[(p,v) for p,lp in enumerate(g.loops) for v in lp];nf=len(flags);dim=2**nf
    bit=lambda s,p,v:(s>>flags.index((p,v)))&1
    def ks(s,v):
        return tuple(sum(bit(s,p,v) for p,lp in enumerate(g.loops) if v in lp and e in g.pe[p])%2 for e in g.neigh[v])
    spin_cost=np.array([sum(ks(s,u)[g.neigh[u].index(e)]!=ks(s,v)[g.neigh[v].index(e)] for e,(u,v) in enumerate(g.edges))/2 for s in range(dim)])
    flag_cost=np.array([sum(bit(s,p,u)!=bit(s,p,v) for p,lp in enumerate(g.loops) for u,v in zip(lp,lp[1:]+lp[:1]))/2 for s in range(dim)])
    # x=spin half-label parity pattern; y=independent direction flags.
    # x basis exhausts all local even singlets at j<=1/2 on this graph.
    c_for=[]
    for x in range(dim):
        cs=[]
        for j,(p,v) in enumerate(flags):
            t=x^(1<<j);a,b=g.pc[p][v];ki=ks(x,v);li=ks(t,v)
            cs.append(float(corner(ki,li,a,b)[0][0,0]))
        c_for.append(cs)
    c_for=np.array(c_for)
    def energy(s):x,y=s;return spin_cost[x]+flag_cost[y]
    lam=.8; a=2.5*lam**4/(.5**3); b=2.5
    assert a>2*b
    @lru_cache(None)
    def transitions(s):
        x,y=s;out=[]
        for j in range(nf):
            t=x^(1<<j);u=y^(1<<j)
            out.append(((x,u),lam))
            out.append(((t,u),c_for[x,j] if not (y>>j)&1 else c_for[t,j]))
        return tuple(out)
    def d2(s):
        tr=transitions(s);return sum(v*v/(1 if i%2==0 else 2) for i,(_,v) in enumerate(tr))
    # all 16 ground states, independent physical spin and flag patterns
    X=np.flatnonzero(spin_cost==0);Y=np.flatnonzero(flag_cost==0);P=list(it.product(map(int,X),map(int,Y)));idx={x:i for i,x in enumerate(P)}
    assert len(P)==16
    T=np.zeros((16,16));mixed_paths=0;pure_paths=0;cg_paths=0;bad_count=0;cluster_err=0.;disconnected_err=0.;disconnected_count=0
    for i,s in enumerate(P):
        # h² term cancels, h⁴ Schur term with local diagonal D2.
        tr0=transitions(s);clusters={}
        assert abs(sum(v*v/energy(t) for t,v in tr0)-d2(s))<1e-10
        for move0,(t,z0) in enumerate(tr0):
            et=energy(t);assert et>0
            T[i,i]+=z0*z0*d2(t)/et**2
            for move1,(_,zz) in enumerate(transitions(t)):
                key=tuple(sorted((move0//2,move1//2)))
                clusters[key]=clusters.get(key,0.)+z0*z0*zz*zz/(et**2*(1 if move1%2==0 else 2))
            for move1,(u,z1) in enumerate(transitions(t)):
                eu=energy(u)
                if eu==0:continue
                for move2,(v,z2) in enumerate(transitions(u)):
                    ev=energy(v)
                    if ev==0:continue
                    for move3,(f,z3) in enumerate(transitions(v)):
                        if f not in idx:continue
                        j=idx[f];amp=z0*z1*z2*z3
                        T[j,i]-=amp/(et*eu*ev)
                        if f==s:
                            key=tuple(sorted({k//2 for k in (move0,move1,move2,move3)}))
                            assert len(key)<=2
                            key=(key[0],key[-1])
                            clusters[key]=clusters.get(key,0.)-amp/(et*eu*ev)
                        if f[1]!=s[1] and abs(amp)>1e-12:
                            moves=(move0,move1,move2,move3);n=sum(k%2 for k in moves)
                            if n==0:pure_paths+=1
                            elif n==4:cg_paths+=1
                            else:mixed_paths+=1
                            plaques={flags[k//2][0] for k in moves}
                            if len(plaques)!=1:bad_count+=1
        cluster_err=max(cluster_err,abs(sum(clusters.values())-T[i,i]))
        for (u,v),val in clusters.items():
            p,a0=flags[u];q,b0=flags[v]
            if a0!=b0 and (a0,b0) not in g.edges and (b0,a0) not in g.edges:
                disconnected_count+=1;disconnected_err=max(disconnected_err,abs(val))
    assert cluster_err<1e-8 and disconnected_err<1e-8
    allphys,w,_=g.wilson(1);exact=np.zeros_like(T)
    for i,(x,y) in enumerate(P):
        sx=tuple(ks(x,u)[g.neigh[u].index(e)] for e,(u,v) in enumerate(g.edges));ii=allphys.index((sx,(0,)*g.n))
        for p,lp in enumerate(g.loops):
            flip=sum(1<<flags.index((p,v)) for v in lp)
            j=idx[(x,y^flip)];exact[j,i]-=a
            z=x^flip
            sz=tuple(ks(z,u)[g.neigh[u].index(e)] for e,(u,v) in enumerate(g.edges));jj=allphys.index((sz,(0,)*g.n))
            j=idx[(z,y^flip)];exact[j,i]-=b*w[p][jj,ii]
    err=np.max(abs(T-np.diag(np.diag(T))-exact))
    assert err<1e-9 and mixed_paths==bad_count==0
    # Compare flag-X eigensectors exactly. Basis physical matrices can be noncommuting.
    sector={}
    for z in it.product((1,-1),repeat=2):
        H=-sum(s*(a*np.eye(len(allphys))+b*ww) for s,ww in zip(z,w))
        sector[str(z)]=la.eigvalsh(H).tolist()
    gap=min(v[0]-sector[str((1,1))][0] for k,v in sector.items() if k!=str((1,1)))
    assert gap>=2*(a-2*b)-1e-10
    return dict(ambient_dimension=dim*dim,ground_dimension=len(P),mixed_forward_histories=mixed_paths,CG_uniform_histories=cg_paths,flag_uniform_histories=pure_paths,wrong_plaquette_histories=bad_count,fourth_order_offdiag_error=float(err),a=a,b=b,flag_sector_spectra=sector,flag_sector_gap=gap,rigorous_gap_lower=2*(a-2*b),shared_plaquette_commutator_norm=float(np.linalg.norm(w[0]@w[1]-w[1]@w[0])),disconnected_pair_cancel_max=disconnected_err,disconnected_pair_controls=disconnected_count,cluster_decomposition_error=cluster_err)

if __name__=='__main__':
    ladder=Graph([[0,1,4,3],[1,2,5,4]],{0,2,4})
    bow=Graph([[0,1,2,3],[0,4,5,6]],{0,2,5})
    result={'CG_and_Wilson':[check_graph(ladder,'adjacent_shared_link'),check_graph(bow,'shared_four_valent_vertex')], 'directed_flag_relays':[relay(ladder,k) for k,a in ladder.phys(1)], 'biased_flag_relay':relay_bias(ladder)}
    print(json.dumps(result,indent=2))
    (ROOT/'multivalent.json').write_text(json.dumps(result,indent=2)+'\n')
