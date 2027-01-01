"""Local token tape realization of reciprocal history clock; exact locality no-go."""
import itertools,json,math
from collections import deque
from fractions import Fraction as F
import numpy as np
from scipy.sparse import coo_matrix,csr_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.sparse.csgraph import connected_components
from scipy.linalg import eigh

def ideals(pred):
    R=len(pred);seen={0};todo=[0];edges=[]
    while todo:
        I=todo.pop()
        for e,p in enumerate(pred):
            if I>>e&1 or I&p!=p:continue
            J=I|1<<e;edges.append((I,J,e))
            if J not in seen:seen.add(J);todo.append(J)
    return sorted(seen,key=lambda z:(z.bit_count(),z)),edges

def lift(pred):
    I,_=ideals(pred)
    return [sum(1<<k for k,x in enumerate(I) if x!=j and x&j==x) for j in I]

def pathcounts(pred):
    s,e=ideals(pred);ins={I:[] for I in s};out={I:[] for I in s}
    for I,J,k in e:ins[J].append(I);out[I].append(J)
    a={0:1};b={s[-1]:1}
    for I in s[1:]:a[I]=sum(a[J] for J in ins[I])
    for I in s[-2::-1]:b[I]=sum(b[J] for J in out[I])
    return s,e,a,b

def covers(pred):
    return {(j,i) for i,p in enumerate(pred) for j in range(len(pred)) if p>>j&1
            and not any(k!=j and p>>k&1 and pred[k]>>j&1 for k in range(len(pred)))}

def extensions(pred):
    R=len(pred);cover=covers(pred);q=[];I=0
    while len(q)<R:
        e=next(e for e,p in enumerate(pred) if not I>>e&1 and I&p==p)
        q.append(e);I|=1<<e
    start=tuple(q);seen={start};todo=[start]
    while todo:
        s=todo.pop()
        for j in range(R-1):
            a,b=s[j:j+2]
            if (a,b) in cover or (b,a) in cover:continue
            # Adjacent tokens in legal extension: if comparable, relation must be a cover.
            assert not (pred[b]>>a&1 or pred[a]>>b&1)
            t=list(s);t[j],t[j+1]=b,a;t=tuple(t)
            if t not in seen:seen.add(t);todo.append(t)
    rows=sorted(seen)
    # Each state is legal; construction reads only cover predicate on adjacent tokens.
    for s in rows:
        I=0
        for e in s:
            assert I&pred[e]==pred[e];I|=1<<e
    return rows

def tape(pred):
    R=len(pred);g=1/R;sig=extensions(pred);Z=len(sig);cover=covers(pred);D=Z*(R+1)
    s,e,aa,bb=pathcounts(pred);assert aa[s[-1]]==Z
    ix={z:i for i,z in enumerate(sig)}
    ii=[];jj=[];ww=[];vi=[];vj=[];vw=[];Dg={}
    adj_swap_edges=0;rank_swap_checks=0
    for k,p in enumerate(sig):
        pref=0
        for r in range(R+1):
            i=k*(R+1)+r;Dg.setdefault(pref,[]).append(i)
            for j in range(R-1):
                if j==r-1:continue # one cut marker physically interrupts adjacency
                a,b=p[j:j+2]
                if (a,b) in cover or (b,a) in cover:continue
                t=list(p);t[j],t[j+1]=b,a;t=tuple(t)
                u=ix[t]*(R+1)+r;rank_swap_checks+=1
                if i<u:
                    ii.extend((i,u,i,u));jj.extend((i,u,u,i));ww.extend((1.,1.,-1.,-1.));adj_swap_edges+=1
            if r<R:
                w=math.sqrt((r+1)*(R-r))
                vi.extend((i,i+1));vj.extend((i+1,i));vw.extend((w,w))
                pref|=1<<p[r]
    H0=coo_matrix((ww,(ii,jj)),shape=(D,D)).tocsr()
    V=coo_matrix((vw,(vi,vj)),shape=(D,D)).tocsr()*g
    H0.eliminate_zeros()
    off=H0.copy();off.setdiag(0);off.eliminate_zeros()
    nc,labels=connected_components(off)
    assert nc==len(s)
    B=np.zeros((D,len(s)));G=np.zeros((D,R+1));delta=math.inf;block_delta={}
    for j,I in enumerate(s):
        inds=Dg[I];assert len(inds)==aa[I]*bb[I]
        assert len(set(labels[inds]))==1
        B[inds,j]=1/math.sqrt(len(inds))
        G[inds,I.bit_count()]=1/math.sqrt(Z)
        if len(inds)>1:
            ev=np.linalg.eigvalsh(H0[inds][:,inds].toarray())
            assert abs(ev[0])<1e-9 and ev[1]>0
            delta=min(delta,ev[1]);block_delta[I]=float(ev[1])
    gap_bound=F(2,(R*R)//4)
    if np.isfinite(delta):assert delta+1e-10>=gap_bound
    e0=float(np.max(abs(H0@B)));e1=float(np.max(abs(B.T@B-np.eye(len(s)))))
    target=np.zeros((len(s),len(s)));sj={I:j for j,I in enumerate(s)}
    for I,J,k in e:
        r=I.bit_count()
        h=math.sqrt(float(F((r+1)*(R-r)*aa[I]*bb[J],bb[I]*aa[J])))*g
        target[sj[I],sj[J]]=target[sj[J],sj[I]]=h
    projected=B.T@(V@B)
    res=float(np.max(abs(projected-target)));assert res<1e-11
    chain=np.diag(g*np.sqrt(np.arange(1,R+1)*np.arange(R,0,-1)),1);chain+=chain.T
    rankres=float(np.max(abs(V@G-G@chain)))
    assert max(rankres,e0,e1)<1e-11
    # Exact-rank transfer in full physical tape, any penalty; no projection.
    T=math.pi/(2*g);init=G[:,0];end=G[:,-1];full=[]
    for de in [0.,1.,4.]:
        H=de*H0+V
        # 5 checkpoints include final transfer and full recurrence.
        X=expm_multiply(-1j*H,init,start=0,stop=2*T,num=5)
        residual=0.
        for t,u in zip(np.linspace(0,2*T,5),X):
            p=abs(G.T@u)**2;z=np.sin(g*t)**2
            theory=np.array([math.comb(R,j)*z**j*(1-z)**(R-j) for j in range(R+1)])
            residual=max(residual,float(max(abs(p-theory))))
        tr=float(abs(np.vdot(end,X[2])-(-1j)**R));rr=float(abs(np.vdot(init,X[-1])-(-1)**R))
        assert max(tr,rr,residual)<2e-9
        full.append(dict(penalty=de,transfer_residual=tr,return_residual=rr,max_rank_probability_residual=residual))
    # Counterexample initial individual ideal not a rank-uniform state.
    # Select block with largest leakage under V (nontrivial Zeno control).
    leaknorm=np.linalg.norm(V@B-B@projected,axis=0)
    k=int(np.argmax(leaknorm));v=B[:,k];t=1.0
    y=B@expm_multiply(-1j*t*csr_matrix(projected),np.eye(len(s))[:,k])
    branch=[]
    # Norm of V is gR=1. Q absorbing gap is Delta*delta -1.
    for de in [0.,2.,8.,32.,128.] if np.isfinite(delta) else [0.]:
        u=expm_multiply(-1j*t*(de*H0+V),v)
        q=float(np.linalg.norm(u-B@(B.T@u)))
        err=float(np.linalg.norm(u-y))
        bnd=None
        if np.isfinite(delta) and de*delta>1:
            c=de*delta-1
            bnd=(2+2*t)/c + (2*t+t*t)/c
            assert err<=bnd+1e-10
        branch.append(dict(penalty=de,time=t,full_projected_error=err,leakage_norm=q,analytic_error_upper=bnd))
    return dict(events=R,extensions=Z,history_dimension=len(s),tape_dimension=D,
                local_alphabet_size=R+1,particles_adjacent_swap_checks=rank_swap_checks,
                adjacent_swap_edges=adj_swap_edges,marker_edges=Z*R,ground_blocks=nc,
                penalty_gap=float(delta) if np.isfinite(delta) else None,penalty_gap_analytic_lower=str(gap_bound),H0_ground_residual=e0,
                block_orthonormality_residual=e1,local_projection_residual=res,uniform_rank_invariance_residual=rankres,
                physical_max_marker_hop=float(max(V.data)),time=T,full_rank_replay=full,
                test_ideal=s[k],test_ideal_norm_coupling=float(leaknorm[k]),zeno_branch=branch,
                pred=pred)

def discrete_marker(pred):
    sig=extensions(pred);R=len(pred)
    MR,ML=R,R+1
    def layer(tape,parity):
        a=list(tape)
        for j in range(parity,R,2):
            u,v=a[j:j+2]
            if u==MR and v<R:a[j],a[j+1]=v,ML
            elif v==ML and u<R:a[j],a[j+1]=MR,u
        return tuple(ML if x==MR else MR if x==ML else x for x in a)
    steps=2*R+2
    for sigma in sig:
        a=(MR,)+sigma
        for t in range(steps):
            v=layer(a,t&1)
            # The proper inverse is flip then the same involutive disjoint swaps.
            w=tuple(ML if x==MR else MR if x==ML else x for x in v);x=list(w)
            for j in range(t&1,R,2):
                u,z=x[j:j+2]
                if u==MR and z<R:x[j],x[j+1]=z,ML
                elif z==ML and u<R:x[j],x[j+1]=MR,u
            assert tuple(x)==a
            a=v
            assert tuple(x for x in a if x<R)==sigma
            now=t+1
            rank=min(now,2*R+1-now) if now<=2*R+1 else 0
            assert next(j for j,x in enumerate(a) if x>=R)==rank
        assert a==(MR,)+sigma
    return dict(events=R,extensions=len(sig),forward_layers=R,round_trip_layers=steps,
                inverse_checks=len(sig)*steps,clock_local_alphabet=R+2,uniform_bond_gate=True)

def preparation(pred):
    # Marker held at left endpoint. Local diagonal mismatch field selects one valid extension.
    sig=extensions(pred);Z=len(sig);R=len(pred);idx={x:i for i,x in enumerate(sig)};cov=covers(pred)
    L=np.zeros((Z,Z))
    for i,p in enumerate(sig):
        for j in range(R-1):
            a,b=p[j:j+2]
            if (a,b) in cov or (b,a) in cov:continue
            t=list(p);t[j],t[j+1]=b,a;t=tuple(t);k=idx[t]
            L[i,k]=-1;L[i,i]+=1
    q=sig[0];P=np.diag([sum(a!=b for a,b in zip(p,q)) for p in sig])
    gaps=[]
    for s in np.linspace(0,1,101):
        vals=np.linalg.eigvalsh((1-s)*P+s*L)
        gaps.append(float(vals[1]-vals[0]))
    # Midpoint piecewise-constant controls. Local preparation only; not autonomous drive.
    rows=[]
    for T,K in [(12.,384),(48.,768),(96.,1536),(96.,3072)]:
        v=np.zeros(Z,complex);v[0]=1
        for i in range(K):
            s=(i+.5)/K;A=(1-s)*P+s*L;vals,V=eigh(A)
            v=V@(np.exp(-1j*T/K*vals)*(V.T@v))
        rows.append(dict(T=T,steps=K,uniform_state_fidelity=float(abs(sum(v)/math.sqrt(Z))**2)))
    return dict(events=R,extensions=Z,minimum_sampled_gap=min(gaps),gap_at_one=gaps[-1],gap_samples=len(gaps),preparation=rows)

def no_go(d,replay=False):
    L=3*d;m=L;a=1;b=2*d
    R=L+1+2*m;r=L+m
    # event e is main terminal (index L), other chains begin after v_a or v_b.
    pred=[(1<<j)-1 for j in range(L+1)]
    for start in (a,b):
        base=len(pred)
        for j in range(m):
            pred.append((1<<start)-1|(((1<<j)-1)<<base))
    ea=L;I0=(1<<L)-1|(((1<<m)-1)<<(L+1))
    I1=(1<<L)-1|(((1<<m)-1)<<(L+1+m))
    assert I0.bit_count()==I1.bit_count()==r
    c0=F((r+1)*(L+1-a),L+1-a+m);c1=F((r+1)*(L+1-b),L+1-b+m)
    cov={(j,j+1) for j in range(L)}
    for start,base in [(a,L+1),(b,L+1+m)]:
        cov.add((start-1,base));cov.update((j,j+1) for j in range(base,base+m-1))
    G={i:set() for i in range(R)}
    for u,v in cov:G[u].add(v);G[v].add(u)
    assert max(map(len,G.values()))==3
    ball={ea};front={ea}
    for _ in range(d):front={v for u in front for v in G[u]}-ball;ball.update(front)
    assert all((I0>>i&1)==(I1>>i&1) for i in ball)
    assert (I0&pred[ea])==pred[ea]==(I1&pred[ea])
    if replay:
        s,e,aa,bb=pathcounts(pred)
        for I,c in [(I0,c0),(I1,c1)]:
            J=I|1<<ea
            exact=F((r+1)*(R-r)*aa[I]*bb[J],bb[I]*aa[J])
            assert exact==c
    return dict(radius=d,events=R,rank=r,ball_size=len(ball),same_local_configuration=True,max_Hasse_degree=3,
                squared_weights=[str(c0),str(c1)],ratio=str(c0/c1),minimax_squared_relative_error=float(abs(c0-c1)/(c0+c1)),
                minimax_amplitude_relative_error=float((math.sqrt(float(c0))-math.sqrt(float(c1)))/(math.sqrt(float(c0))+math.sqrt(float(c1)))),exact_path_replay=replay)

def main():
    rect=[sum(1<<k for k,(a,b) in enumerate(itertools.product(range(2),range(3))) if (a,b)!=(i,j) and a<=i and b<=j) for i,j in itertools.product(range(2),range(3))]
    seq=[rect]
    for k in range(4):seq.append(lift(seq[-1]))
    cases=[([0,1,3,7],"chain4"),([0,0,0,0],"antichain4"),([0,1,1],"V3"),([0,0,3,1],"N4"),
           (seq[0],"Ferrers"),(seq[1],"D5"),(seq[2],"E6")]
    rows=[dict(name=name,**tape(p)) for p,name in cases]
    capacity=[]
    for p in seq:
        s,e,a,b=pathcounts(p);Z=a[s[-1]]
        capacity.append(dict(events=len(p),histories=len(s),extensions=str(Z),
                             exact_tape_dimension=str(Z*(len(p)+1))))
    return dict(tape=rows,discrete_marker=[dict(name=name,**discrete_marker(p)) for p,name in cases],locality=[no_go(r,r<=4) for r in [1,2,3,4,8,16,32,64,128,256]],
                preparation=preparation(seq[2]),recursive_tape_resources=capacity)
if __name__=='__main__':print(json.dumps(main(),indent=2))
