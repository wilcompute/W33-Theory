"""Exceptional autonomous causal event histories and exact cut-balance criterion."""
import itertools,json,math
from fractions import Fraction as F
from collections import Counter,deque
import numpy as np
import sympy as sp
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply


def ideal_data(pred):
    R=len(pred);full=(1<<R)-1
    seen={0};todo=[0];edges=[]
    while todo:
        I=todo.pop()
        for e,p in enumerate(pred):
            b=1<<e
            if I&b or I&p!=p:continue
            K=I|b;edges.append((I,K,e))
            if K not in seen:seen.add(K);todo.append(K)
    states=sorted(seen,key=lambda x:(x.bit_count(),x))
    return states,edges

def transitive(pred):
    return all((pred[j]&p)==pred[j] for p in pred for j in range(len(pred)) if p>>j&1)

def cut(pred,states=None,edges=None,full_detail=True):
    R=len(pred)
    if states is None:states,edges=ideal_data(pred)
    ix={I:i for i,I in enumerate(states)};rows=[[] for I in states];num=[0]*R;den=[0]*R
    for I,K,e in edges:
        rows[ix[I]].append((e,1));rows[ix[K]].append((e,-1));den[e]+=1
    rank=[I.bit_count() for I in states];d=len(states)
    for I,r in zip(states,rank):
        h=R-2*r
        for e in range(R):
            if not I>>e&1:num[e]+=h
    c=tuple(F(n,d) for n,d in zip(num,den))
    residual=[sum(s*c[e] for e,s in row)-(R-2*r) for row,r in zip(rows,rank)]
    profile=[rank.count(i) for i in range(R+1)]
    positive=all(x>0 for x in c);drift=all(x==0 for x in residual);good=positive and drift
    out=dict(events=R,histories=d,rank_profile=profile,rank_symmetric=profile==profile[::-1],
             positive_weights=positive,exact_rank_drift=drift,works=good,max_drift_error=str(max(map(abs,residual),default=F(0))))
    if full_detail:
        out.update(pred=pred,edge_count=len(edges),weights_squared=list(map(str,c)),cut_numerators=num,cut_denominators=den,
                   bad_history_count=sum(x!=0 for x in residual))
    return out,c

def chain_flow(pred,states=None,edges=None):
    R=len(pred)
    if states is None:states,edges=ideal_data(pred)
    out={I:[] for I in states};ins={I:[] for I in states}
    for I,J,e in edges:out[I].append((J,e));ins[J].append((I,e))
    a={0:1};b={states[-1]:1}
    for I in states[1:]:a[I]=sum(a[J] for J,e in ins[I])
    for I in reversed(states[:-1]):b[I]=sum(b[J] for J,e in out[I])
    Z=a[states[-1]];assert b[0]==Z
    # exact integer flow marginals and rank probabilities
    rank_mass=[0]*(R+1)
    for I in states:
        p=a[I]*b[I];rank_mass[I.bit_count()]+=p
        if out[I]:assert sum(a[I]*b[J] for J,e in out[I])==p
        if ins[I]:assert sum(a[J]*b[I] for J,e in ins[I])==p
    assert rank_mass==[Z]*(R+1)
    h=[];out_rates={I:F(0) for I in states}
    pi={I:F(math.comb(R,I.bit_count())*a[I]*b[I],(1<<R)*Z) for I in states}
    assert sum(pi.values())==1
    for I,J,e in edges:
        r=I.bit_count();kf=F((R-r)*b[J],b[I]);kr=F((r+1)*a[I],a[J])
        assert pi[I]*kf==pi[J]*kr
        out_rates[I]+=kf;out_rates[J]+=kr
        h.append(kf*kr)
    assert all(qq==R for qq in out_rates.values())
    return a,b,Z,h

def repair(pred):
    states,edges=ideal_data(pred);R=len(pred);D=len(states);ix={I:i for i,I in enumerate(states)}
    a,b,Z,h=chain_flow(pred,states,edges);cutdata,c=cut(pred,states,edges)
    if cutdata['works']:assert all(hh==c[e] for hh,(I,J,e) in zip(h,edges))
    hmax=math.sqrt(float(max(h)));g=1/hmax;A=np.zeros((D,D))
    variation={}
    for hh,(I,J,e) in zip(h,edges):
        u,v=ix[I],ix[J];A[v,u]=A[u,v]=math.sqrt(float(hh))*g
        variation.setdefault(e,set()).add(hh)
    G=np.zeros((D,R+1))
    for k,I in enumerate(states):G[k,I.bit_count()]=math.sqrt(a[I]*b[I]/Z)
    target=np.diag(g*np.sqrt(np.arange(1,R+1)*np.arange(R,0,-1)),1)
    target+=target.T
    inv=float(np.max(abs(A@G-G@target)));assert inv<1e-10
    gram=float(np.max(abs(G.T@G-np.eye(R+1))));assert gram<1e-10
    E=np.tril(A,-1)/g;F0=E.T
    fullres=float(np.max(abs(F0@E-E@F0-np.diag([R-2*I.bit_count() for I in states]))))
    root=np.array([math.sqrt(math.comb(R,I.bit_count())*a[I]*b[I]/((1<<R)*Z)) for I in states])
    positive_H=R*np.eye(D)-A/g
    rootres=float(np.max(abs(positive_H@root)))
    evals=np.linalg.eigvalsh(positive_H);assert abs(evals[0])<1e-9 and evals[1]>0
    assert rootres<1e-9
    v=G[:,0];T=math.pi/(2*g)
    times=np.linspace(0,2*T,17);V=expm_multiply(-1j*coo_matrix(A).tocsr(),v,start=0,stop=2*T,num=17)
    profile=[]
    for t,p in zip(times,V):
        obs=abs(G.T@p)**2;z=np.sin(g*t)**2
        expected=np.array([math.comb(R,i)*z**i*(1-z)**(R-i) for i in range(R+1)])
        profile.append(float(max(abs(obs-expected))))
    end=float(abs(V[8,-1]-(-1j)**R));ret=float(abs(V[-1,0]-(-1)**R))
    assert max(end,ret,max(profile))<1e-8
    output=dict(events=R,dimension=D,complete_histories=str(Z),edge_count=len(edges),
                normalized_transfer_time=T,exact_rank_flow_marginal=True,exact_detailed_balance=True,exact_total_exit_rate=R,stationary_ground_residual=rootres,unnormalized_gap=float(evals[1]),
                invariant_subspace_dimension=R+1,orthogonality_residual=gram,intertwining_residual=inv,
                full_operator_commutator_residual=fullres,max_rank_probability_residual=max(profile),
                transfer_residual=end,return_residual=ret,
                min_weight_squared=str(min(h)),max_weight_squared=str(max(h)),
                varying_events=sum(len(x)>1 for x in variation.values()),max_weights_per_event=max(map(len,variation.values())),
                cut_weights_valid=cutdata['works'],weights_squared_by_edge=[str(x) for x in h])
    if not cutdata['works']:
        B=np.zeros((D,D))
        chmax=math.sqrt(float(max(c)))
        for I,J,e in edges:B[ix[I],ix[J]]=B[ix[J],ix[I]]=math.sqrt(float(c[e]))/chmax
        Tc=math.pi*chmax/2
        p=expm_multiply(-1j*Tc*coo_matrix(B).tocsr(),v)
        scan=expm_multiply(-1j*coo_matrix(B).tocsr(),v,start=0,stop=4*Tc,num=401)
        output.update(cut_endpoint_probability=float(abs(p[-1])**2),cut_max_scanned_probability=float(max(abs(scan[:,-1])**2)))
    return output

def covers(pred):
    out=[]
    for i,p in enumerate(pred):
        for j in range(len(pred)):
            if not p>>j&1:continue
            if any(k!=j and (p>>k&1) and (pred[k]>>j&1) for k in range(len(pred))):continue
            out.append((j,i))
    return out

def isomorphic(p,q):
    n=len(p)
    if len(q)!=n:return False
    def sig(pred,i):
        return (pred[i].bit_count(),sum(x>>i&1 for x in pred))
    poss={i:[j for j in range(n) if sig(p,i)==sig(q,j)] for i in range(n)}
    order=sorted(range(n),key=lambda i:len(poss[i]));mapping={}
    def go():
        if len(mapping)==n:return True
        i=order[len(mapping)]
        for j in poss[i]:
            if j in mapping.values():continue
            if any(((p[i]>>a&1)!=(q[j]>>b&1) or (p[a]>>i&1)!=(q[b]>>j&1)) for a,b in mapping.items()):continue
            mapping[i]=j
            if go():return True
            del mapping[i]
        return False
    return go()

def lift(pred):
    I,_=ideal_data(pred)
    return [sum(1<<k for k,x in enumerate(I) if x!=j and x&j==x) for j in I]

def dynamics(pred):
    states,edges=ideal_data(pred);data,c=cut(pred,states,edges)
    if not data['works']:return data
    ix={v:i for i,v in enumerate(states)};R=len(pred);dimension=len(states)
    # Exact offdiagonal [F,E] contributions: each contains product sqrt(c_e c_f).
    # Store integer coefficients keyed by sorted unordered pair of events.
    outgoing=[[] for _ in states];incoming=[[] for _ in states]
    for a,b,e in edges:
        outgoing[ix[a]].append((ix[b],e));incoming[ix[b]].append((ix[a],e))
    for i in range(dimension):
        terms=Counter()
        for k,e in outgoing[i]:
            for j,f in incoming[k]:
                if j!=i:terms[(j,min(e,f),max(e,f))]+=1
        for k,e in incoming[i]:
            for j,f in outgoing[k]:
                if j!=i:terms[(j,min(e,f),max(e,f))]-=1
        assert all(v==0 for v in terms.values())
    hmax=math.sqrt(float(max(c)))
    a=[];ii=[];jj=[]
    for I,K,e in edges:
        ii.extend((ix[I],ix[K]));jj.extend((ix[K],ix[I]));a.extend((math.sqrt(float(c[e]))/hmax,)*2)
    A=coo_matrix((a,(ii,jj)),shape=(dimension,)*2).tocsr()
    p=np.zeros(dimension,complex);p[ix[0]]=1
    T=math.pi*hmax/2
    times=np.linspace(0,2*T,17)
    v=expm_multiply(-1j*A,p,start=0,stop=2*T,num=len(times))
    rank=np.array([I.bit_count() for I in states]);maxerr=0
    for u,t in zip(v,times):
        probs=np.bincount(rank,abs(u)**2,minlength=R+1)
        q=np.sin(t/hmax)**2
        expect=[math.comb(R,r)*q**r*(1-q)**(R-r) for r in range(R+1)]
        maxerr=max(maxerr,float(max(abs(probs-expect))))
    err=abs(v[8,ix[(1<<R)-1]]-(-1j)**R)
    ret=abs(v[-1,ix[0]]-(-1)**R)
    assert max(maxerr,err,ret)<3e-9
    # Number of full successful histories from every legal ordering.
    counts={0:1}
    for I in states[1:]:
        counts[I]=sum(counts[states[j]] for j,e in incoming[ix[I]])
    cover=covers(pred)
    data.update(max_exact_offdiag_residual=0,commutator_dimension=dimension,normalized_time=T,max_binomial_residual=maxerr,
                transfer_residual=float(err),return_residual=float(ret),complete_histories=str(counts[(1<<R)-1]),
                max_local_prereqs=max((sum(b==i for a,b in cover) for i in range(R)),default=0),
                max_local_successors=max((sum(a==i for a,b in cover) for i in range(R)),default=0),
                hasse_edges=sorted(cover))
    return data

def cartan(kind,n):
    A=2*np.eye(n,dtype=int)
    if kind=='A':e=[(i,i+1) for i in range(n-1)]
    elif kind=='D':e=[(i,i+1) for i in range(n-2)]+[(n-3,n-1)]
    else:e=[(i,i+1) for i in range(n-2)]+[(2,n-1)]
    for i,j in e:A[i,j]=A[j,i]=-1
    return A

def orbit(A,initial):
    s={tuple(initial)};todo=list(s)
    while todo:
        w=todo.pop()
        for i,k in enumerate(w):
            if not k:continue
            v=tuple(w[j]-k*int(A[j,i]) for j in range(len(w)))
            if v not in s:s.add(v);todo.append(v)
    return s

def minuscule(A,k):
    n=len(A);start=tuple(int(j==k) for j in range(n));weights=orbit(A,start)
    assert max(abs(z) for w in weights for z in w)==1
    # Lowering rank graph, all simple root edges.
    lowers={w:[] for w in weights};uppers={w:[] for w in weights}
    for w in weights:
        for i,a in enumerate(w):
            if a!=1:continue
            v=tuple(w[j]-int(A[j,i]) for j in range(n))
            assert v in weights
            lowers[w].append((v,i));uppers[v].append((w,i))
    states=[start];anc={start:{start}}
    for w in states:
        for v,i in lowers[w]:
            if v not in anc:states.append(v);anc[v]={v}
            anc[v].update(anc[w])
    assert set(states)==weights
    events=[w for w in states if len(uppers[w])==1]
    pred=[sum(1<<j for j,v in enumerate(events) if v!=w and v in anc[w]) for w in events]
    cs=[uppers[w][0][1] for w in events]
    R=len(events)
    wm={w:sum(1<<j for j,v in enumerate(events) if v in anc[w]) for w in states}
    masks,edges=ideal_data(pred)
    assert set(wm.values())==set(masks) and len(masks)==len(weights)
    c=sp.Matrix(A).inv()*sp.ones(n,1)*2
    assert all(x.is_Integer and x>0 for x in c)
    actual=set()
    for w in states:
        for v,i in lowers[w]:
            a,b=wm[w],wm[v];e=(a^b).bit_length()-1
            assert b==a|(1<<e) and cs[e]==i
            actual.add((a,b,e))
    assert actual==set(edges)
    out,cc=cut(pred,masks,edges)
    assert cc==tuple(F(int(c[i])) for i in cs)
    assert R==int(c[k])
    assert out['works']
    return pred,dict(weight_count=len(states),principal_weights_squared=list(map(int,c)),event_color=cs,covers=len(edges),highest_node=k)

def E8_control():
    A=cartan('E',8)
    # Weyl orbit of one simple root, actual 240 roots in Dynkin labels.
    W=orbit(A,tuple(int(x) for x in A[:,0]))
    assert len(W)==240
    Ai=sp.Matrix(A).inv()
    plus={w for w in W if all(x>=0 for x in Ai*sp.Matrix(w))}
    assert len(plus)==120
    highest=next(w for w in plus if all(z>=0 for z in w))
    reached={highest};todo=[highest]
    while todo:
        w=todo.pop()
        for i,x in enumerate(w):
            if x!=1:continue
            v=tuple(w[j]-int(A[j,i]) for j in range(8))
            assert v in W
            if v not in reached:reached.add(v);todo.append(v)
    assert reached==plus and tuple(-x for x in highest) not in reached
    return dict(root_count=240,one_step_reachable=120,highest_height=int(sum(Ai*sp.Matrix(highest))),lowest_reached=False,
                max_abs_Dynkin_label=max(abs(x) for w in W for x in w),simple_root_to_zero_missing=8)

def census():
    counts=[];bad_example=None
    for n in range(1,7):
        pairs=list(itertools.combinations(range(n),2));stats=Counter();min_gap=float("inf")
        for a in range(1<<len(pairs)):
            pred=[0]*n
            for j,(p,q) in enumerate(pairs):
                if a>>j&1:pred[q]|=1<<p
            if not transitive(pred):continue
            stats["naturally_labeled_posets"]+=1
            states,edges=ideal_data(pred)
            data,c=cut(pred,states,edges,full_detail=False)
            _,_,_,hs=chain_flow(pred,states,edges)
            if data['works']:assert all(hh==c[e] for hh,(I,J,e) in zip(hs,edges))
            stats["exact_chain_flow_repairs"]+=1
            ix={I:i for i,I in enumerate(states)};AA=np.zeros((len(states),len(states)))
            for hh,(I,J,e) in zip(hs,edges):AA[ix[I],ix[J]]=AA[ix[J],ix[I]]=math.sqrt(float(hh))
            gap=n-float(np.linalg.eigvalsh(AA)[-2]);min_gap=min(min_gap,gap)
            stats["numeric_gap_two"]+=int(abs(gap-2)<1e-8)
            for k in ("rank_symmetric","positive_weights","exact_rank_drift","works"):
                stats[k]+=int(data[k])
            if data['rank_symmetric'] and not data['works'] and bad_example is None:
                bad_example=cut(pred)[0]
        counts.append(dict(events=n,**stats,min_numeric_gap=min_gap))
    return counts,bad_example

def main():
    # Recursive Pascal -> exceptional sequence.
    rect=[sum(1<<k for k,(a,b) in enumerate(itertools.product(range(2),range(3))) if (a,b)!=(i,j) and a<=i and b<=j) for i,j in itertools.product(range(2),range(3))]
    rec=[];pred=rect
    for k in range(5):
        rec.append(dynamics(pred));pred=lift(pred)
    cases=[]
    for typ,n,k in [('A',4,1),('D',5,4),('E',6,0),('E',6,4),('E',7,5)]:
        pred,info=minuscule(cartan(typ,n),k)
        result=dynamics(pred)
        result.update(info,cartan_type=typ)
        same=next((i for i,r in enumerate(rec) if r['events']==len(pred) and isomorphic(pred,r['pred'])),None)
        result['recursive_level']=same
        if typ=='E' or typ=='D':assert same is not None
        cases.append(result)
    c,bad=census()
    return dict(recursive=rec,root_systems=cases,E8=E8_control(),census=c,rank_symmetric_failure=bad,chain_flow_repair=[repair(r['pred']) for r in rec]+[repair([0,1,1]),repair(bad['pred'])])
if __name__=='__main__':print(json.dumps(main(),indent=2))
