"""Autonomous CSG precursor draws realized online by hidden causal cursor exchanges."""
from pathlib import Path
import numpy as np,math,json
from itertools import combinations
rng=np.random.default_rng(20270106)

class CursorExchange:
    def __init__(self):
        self.last={};self.past=[];self.parents=[];self.events=[]
        self.cursor=[];self.visible=[];self.vpast=[];self.F=0;self.cost=[]
    def fresh(self):
        x=self.F;self.F+=1;return x
    def event(self,i,j):
        assert i!=j
        pp={self.last[x] for x in (i,j) if x in self.last}
        p=0
        for x in pp:p|=self.past[x]|(1<<x)
        self.parents.append([x for x in pp if not any(self.past[y]>>x&1 for y in pp)])
        n=len(self.events);self.events.append((i,j));self.past.append(p);self.last[i]=self.last[j]=n
        return n
    def birth(self,S):
        n=len(self.cursor);before=len(self.events)
        assert all(0<=i<n for i in S)
        # split client from persistent parent cursor; no data-copy assertion.
        clients=[]
        for i in S:
            x=self.fresh();self.event(self.cursor[i],x);clients.append(x)
        if clients:
            a=clients[0]
            for b in clients[1:]:self.event(a,b)
        else:a=self.fresh()
        c=self.fresh();j=self.event(a,c);self.visible.append(j);self.cursor.append(c)
        # independent target order computed from drawn subset only (not used in event rule)
        p=0
        for i in S:p|=self.vpast[i]|1<<i
        pp=sum(1<<k for k,x in enumerate(self.visible[:-1]) if (self.past[j]>>x)&1)
        assert pp==p
        self.vpast.append(p)
        self.cost.append(len(self.events)-before)
        assert self.cost[-1]==(2*len(S) if S else 1)
    def check(self):
        children=np.zeros(len(self.events),dtype=int)
        for pp in self.parents:
            assert len(pp)<=2
            for p in pp:children[p]+=1
        assert max(children)<=2

def run(t,N,kind):
    C=CursorExchange();total=0
    for n in range(N):
        if kind=='geometric':S=np.flatnonzero(rng.random(n)<t)
        else:
            ks=np.arange(min(len(t)-1,n)+1);w=np.array([math.comb(n,int(k))*t[k] for k in ks],float);w/=sum(w)
            k=int(rng.choice(ks,p=w));S=rng.choice(n,k,replace=False) if k else []
        C.birth([int(i) for i in S]);total+=len(S)
    C.check()
    micro=len(C.events);return dict(kind=kind,t=t,N=N,micro_events=micro,fresh_factors=C.F,total_selected_parents=total,
                                    max_hidden_per_observed=max(C.cost)-1,retention=N/micro,
                                    global_order_fraction=sum(x.bit_count() for x in C.vpast)/(N*(N-1)/2))

def exact_small():
    # Exhaust all possible subset choices for 5 births (2^10).
    # Every ordered event history has precise causal projection, even redundant selected ancestors.
    count=0;maxmicro=0
    for mask in range(1<<10):
        C=CursorExchange();at=0
        for n in range(5):
            S=[i for i in range(n) if mask>>(at+i)&1];at+=n;C.birth(S)
        C.check();maxmicro=max(maxmicro,len(C.events));count+=1
    return dict(histories=count,max_microevents=maxmicro)
if __name__=='__main__':
    rows=[]
    for t,kind in [((1,1),'bounded'),((1,2,1),'bounded'),((1,1,1,1),'bounded'),(.05,'geometric'),(.2,'geometric')]:
      for N in (64,256,512):
        for _ in range(4):rows.append(run(t,N,kind))
    # analytic expected count sum; P(empty) and E k
    expect=[]
    for N in (64,256,512,2048,8192):
      for p in (.05,.2):
        E=p*N*(N-1)+(1-(1-p)**N)/p
        expect.append(dict(N=N,p=p,expected_micro_events=E,retention_ratio_N_over_expected_micro=N/E))
    out=dict(exact=exact_small(),autonomous_growth=rows,geometric_expected_cost=expect)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',out['exact'],len(rows))
