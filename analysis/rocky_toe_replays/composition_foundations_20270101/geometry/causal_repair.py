"""Construct arbitrary finite causal orders as induced records of two-factor exchange events."""
import itertools as it,math,json,heapq
from pathlib import Path
import numpy as np
from causal_foundation import poset,full_past,width
rng=np.random.default_rng(520170101)

def closure(n,edges):
    inc=[[] for _ in range(n)]
    for u,v in edges:
        assert u<v
        inc[v].append(u)
    past=[0]*n
    for i,pp in enumerate(inc):
        for j in pp:past[i]|=past[j]|1<<j
    return past

def covers(past):
    out=[]
    for j,S in enumerate(past):
        # inspect latest remaining ancestor; earlier ancestors it covers are removed
        while S:
            i=S.bit_length()-1;out.append((i,j))
            S &= ~((1<<i)|past[i])
    return sorted(out)

def topo(n,edges):
    adj=[[] for _ in range(n)];degree=[0]*n
    for u,v in edges:
        adj[u].append(v);degree[v]+=1
    todo=[u for u,d in enumerate(degree) if d==0];heapq.heapify(todo);order=[]
    while todo:
        u=heapq.heappop(todo);order.append(u)
        for v in adj[u]:
            degree[v]-=1
            if degree[v]==0:heapq.heappush(todo,v)
    assert len(order)==n,'cycle introduced'
    return order

def repair(past):
    n=len(past);ed=covers(past);E=len(ed)
    inc=[[] for i in range(n)];out=[[] for i in range(n)]
    for i,j in ed:inc[j].append(i);out[i].append(j)
    X=[];idx=n
    # allocate source vertices for cover edges, forming binary fanout chains
    o={}
    for i,neighbors in enumerate(out):
        u=i
        for a,j in enumerate(neighbors):
            o[i,j]=u
            if a<len(neighbors)-2:
                X.append((u,idx));u=idx;idx+=1
    # independently allocate destination vertices by reversed binary fanin chain
    ii={}
    for j,neighbors in enumerate(inc):
        v=j
        for a,i in enumerate(neighbors):
            ii[i,j]=v
            if a<len(neighbors)-2:
                X.append((idx,v));v=idx;idx+=1
    X.extend((o[u,v],ii[u,v]) for u,v in ed)
    # Verify auxiliary-count formula
    H=sum(max(0,len(x)-2) for x in inc+out)
    assert idx==n+H
    seq=topo(idx,X)
    pos={u:i for i,u in enumerate(seq)}
    X=sorted((pos[u],pos[v]) for u,v in X)
    exp=closure(idx,X)
    # Order embedding check.
    for i,j in it.product(range(n),repeat=2):
        assert ((past[j]>>i)&1)==((exp[pos[j]]>>pos[i])&1)
    # Decompose each DAG arc as part of a line label: at each event propagate
    # incoming factor IDs to outedges, assign private extra IDs as required.
    inn=[[] for _ in range(idx)];ou=[[] for _ in range(idx)]
    for u,v in X:inn[v].append(u);ou[u].append(v)
    assert max(map(len,inn),default=0)<=2 and max(map(len,ou),default=0)<=2
    track={};factors=0;events=[]
    for v in range(idx):
        lab=[track[u,v] for u in inn[v]]
        assert len(set(lab))==len(lab)
        while len(lab)<2:
            lab.append(factors);factors+=1
        events.append(tuple(lab))
        for label,w in zip(lab,ou[v]):track[v,w]=label
    obs,_=poset(events);assert obs==exp
    # Test operator dependence among all events via pair factor sharing.
    assert obs==full_past(events)
    # lower bound for ANY such embedding: to reach l first retained covers,
    # a binary tree with root and hidden events has at least l-2 hidden nodes.
    maxdegree=max([len(x) for x in inc+out],default=0)
    lo=max(0,maxdegree-2)
    assert H>=lo
    return dict(n=n,cover_edges=E,original_max_cover_degree=maxdegree,hidden_events=H,unavoidable_hidden_lower_bound=lo,
                total_events=idx,factor_tracks=factors,expanded_cover_arcs=len(X),original_width=width(past))

def random_poset(n,p):
    return closure(n,[(i,j) for i in range(n) for j in range(i+1,n) if rng.random()<p])

def minkowski(d,n):
    v=rng.random(n)**(1/d);s=1-rng.random(n)**(1/(d-1))
    u=v*s;t=(v+u)/2;r=(v-u)/2;X=rng.normal(size=(n,d-1));X/=np.linalg.norm(X,axis=1)[:,None];X*=r[:,None]
    t=np.r_[0,t,1];X=np.vstack([np.zeros((1,d-1)),X,np.zeros((1,d-1))]);ix=np.argsort(t);t=t[ix];X=X[ix]
    past=[]
    for j in range(n+2):
        dis=(t[j]-t[:j])**2-np.sum((X[j]-X[:j])**2,axis=1)
        pp=np.flatnonzero(dis>=-1e-14)
        past.append(sum(1<<int(i) for i in pp))
    # Transitivity independent check
    assert closure(n+2,covers(past))==past
    return past

if __name__=='__main__':
    rows=[];tests=0
    # all forward-edge subsets for small DAG n<=5; closure may duplicate posets,
    # still covers every linear-ordered poset of each size.
    for n in range(2,6):
        E=list(it.combinations(range(n),2))
        mx=0;tot=0
        for m in range(1<<len(E)):
            p=closure(n,[x for i,x in enumerate(E) if (m>>i)&1])
            out=repair(p);mx=max(mx,out['hidden_events']);tot+=out['hidden_events'];tests+=1
        rows.append(dict(n=n,complete_forward_dag_census=1<<len(E),max_hidden=mx,mean_hidden=tot/(1<<len(E))))
    rand=[]
    for n in (8,16,32,64):
        for p in (.04,.15,.4,.8):
            for _ in range(8):rand.append(repair(random_poset(n,p)));tests+=1
    mrows=[]
    for d in (2,3,4):
        for n in (50,100,300):
            # 3+1 case can expand, but still finite; arbitrary order exact
            for _ in range(3):
                o=repair(minkowski(d,n));o['spacetime_dimension']=d;mrows.append(o);tests+=1
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(tests=tests,small=rows,random=rand,minkowski=mrows),indent=2)+'\n')
    print('PASS',tests,'binary exchange embeddings; largest expansion',max(r['total_events'] for r in mrows))
