"""Exact local qutrit-charge repair of degree-7 doubled cube fragmentation.
Requires only Python 3.9+ standard library; emits a deterministic JSON certificate.
"""
import collections as C, itertools as I, math, random, json
from fractions import Fraction as F
from pathlib import Path
D=((0,0,0),(1,0,0),(0,1,0),(0,0,1),(-1,0,0),(0,-1,0),(0,0,-1))
def graph(shape):
    sites=list(I.product(*map(range,shape))); idx={x:i for i,x in enumerate(sites)}; N=len(sites)
    edges=[(idx[x],N+idx[tuple((a+b)%L for a,b,L in zip(x,d,shape))]) for x in sites for d in D]
    return sites,edges
def charges(n,edges,V):
    q=[-3]*(V//2)+[3]*(V//2)
    for b,(u,v) in zip(n,edges):
        q[u]+=b;q[v]-=b
    return q
def stripe(shape,signs,orientation=1):
    sites,_=graph(shape)
    return [0 if i==0 else int(signs[(i-1)%3][x[((i-1)%3+orientation)%3]]==(1 if i<=3 else -1))for x in sites for i in range(7)]
def uniform(shape,s):
    return stripe(shape,[[a]*L for a,L in zip(s,shape)],1) if len(set(shape))==1 else [0 if i==0 else int(s[(i-1)%3]==(1 if i<=3 else -1))for x in graph(shape)[0] for i in range(7)]
def winding(n):
    return [sum(n[i::7])-sum(n[i+3::7])for i in (1,2,3)]
def difference_cycles(n,m,edges,V):
    # Orient changed occupied link A to B, changed empty link B to A.
    out=[[]for _ in range(V)]
    for k,((a,b),x,y) in enumerate(zip(edges,n,m)):
        if x==y:continue
        u,v=(a,b)if x else (b,a)
        out[u].append((v,k))
    answer=[]
    for s in range(V):
        while out[s]:
            trail=[];v=s
            while out[v]:
                w,k=out[v].pop();trail.append((v,w,k));v=w
            assert v==s
            # Split repeated-vertex closed trail to simple closed circuits.
            vert=[s];e=[];pos={s:0}
            for u,v,k in trail:
                assert vert[-1]==u
                e.append(k)
                if v in pos:
                    j=pos[v];answer.append(e[j:])
                    for w in vert[j+1:]:del pos[w]
                    vert=vert[:j+1];e=e[:j]
                else:
                    pos[v]=len(vert);vert.append(v)
            assert not e
    return answer
def convert(n,m,edges,V):
    assert not any(charges(n,edges,V)) and not any(charges(m,edges,V))
    cycles=difference_cycles(n,m,edges,V);q=[0]*V;n=n.copy();steps=0;maxcharge=0;maxbarrier=0;cost=0
    for cyc in cycles:
        for j,k in enumerate(cyc):
            a,b=edges[k];d=1-2*n[k]
            cost-=q[a]**2+q[b]**2;q[a]+=d;q[b]-=d;n[k]^=1;steps+=1
            cost+=q[a]**2+q[b]**2;mc=max(abs(q[a]),abs(q[b]));assert mc<=1
            assert cost==(0 if j==len(cyc)-1 else 2)
            if steps%128==0: assert q==charges(n,edges,V)
            maxcharge=max(maxcharge,mc);maxbarrier=max(maxbarrier,cost)
    assert n==m and not any(q) and q==charges(n,edges,V)
    return dict(cycles=len(cycles),cycle_lengths=dict(C.Counter(map(len,cycles))),steps=steps,endpoint_max=maxcharge,charge_barrier=maxbarrier)
def bfs_charge(n,edges,V,start,exclude):
    out=[[]for _ in range(V)]
    for k,((a,b),x) in enumerate(zip(edges,n)):
        u,v=(a,b)if x else (b,a)
        out[u].append((v,k))
    dist={start:0};prev={};queue=C.deque([start])
    while queue:
        v=queue.popleft()
        for w,k in out[v]:
            if w==exclude or w in dist:continue
            dist[w]=dist[v]+1;prev[w]=(v,k);queue.append(w)
    return dist,prev
def mobile(n,edges,V,start_edge,all_paths=False):
    assert n[start_edge]==1
    a,b=edges[start_edge];dist,prev=bfs_charge(n,edges,V,b,a)
    n0=n.copy();n0[start_edge]=0
    q0=charges(n0,edges,V)
    assert q0[a]==-1 and q0[b]==1
    targets=sorted(dist) if all_paths else sorted(dist)[::max(1,len(dist)//12)]
    for target in targets:
        # Beginning after occupied deletion, use simple directed path of initial graph.
        path=[];v=target
        while v!=b:
            v,k=prev[v];path.append(k)
        q=q0.copy();z=n0.copy()
        for k in reversed(path):
            u,v=edges[k];d=1-2*z[k];q[u]+=d;q[v]-=d;z[k]^=1
            assert sum(t*t for t in q)==2 and q[a]==-1 and max(map(abs,q))<=1
        assert q[target]==1 and q==charges(z,edges,V)
    return dict(available_vertices=V-1,reachable=len(dist),max_hops=max(dist.values()),paths_verified=len(targets))
def local_operator():
    # Full link x 3 x 3 charge space, verify all nonzero entries commute with local Gauss generators.
    states=list(I.product(range(2),range(-1,2),range(-1,2)));trans=[]
    for n,a,b in states:
        d=1-2*n;out=(1-n,a+d,b-d)
        if out in states:
            assert (a-n,b+n)==(out[1]-out[0],out[2]+out[0])
            trans.append(((n,a,b),out))
    assert len(trans)==8 and all((y,x)in trans for x,y in trans)
    return len(trans)
def cycle_coeff(l):
    # Shortest virtual histories of a simple alternating cycle, all and at most one charge pair.
    full=(1<<l)-1;f=[F(0)]*(full+1);g=f.copy();f[0]=F(1);g[0]=F(1)
    for mask in range(1,full):
        # component boundary = charge cost, since endpoints of disjoint changed-edge segments are distinct
        rot=((mask<<1)&full)|(mask>>(l-1));b=(mask^rot).bit_count()
        f[mask]=sum(f[mask^(1<<i)] for i in range(l)if mask>>i&1)/b
        if b==2:g[mask]=sum(g[mask^(1<<i)] for i in range(l)if mask>>i&1)/b
    a=sum(f[full^(1<<i)]for i in range(l));r=sum(g[full^(1<<i)]for i in range(l))
    target=F(math.comb(2*l-2,l-1),2**(l-1))
    assert a==target and r==F(l,2)
    return dict(length=l,all_coeff=str(a),one_pair_coeff=str(r),multi_pair_enhancement=str(a/r))
def small_exhaustive():
    # K_4,4 simple graph with degree 3 and exact initial/final connectivity.
    # 24 complements of perfect matchings. Every pair exact conversion.
    edges=list(I.product(range(4),range(4,8)))
    states=[[int(b!=p[a]+4)for a,b in edges]for p in I.permutations(range(4))]
    maxsteps=maxcyc=0
    for n,m in I.product(states,repeat=2):
        r=convert(n,m,edges,8);maxsteps=max(maxsteps,r["steps"]);maxcyc=max(maxcyc,max(r["cycle_lengths"],default=0))
    return dict(states=len(states),ordered_pairs=len(states)**2,max_steps=maxsteps,max_cycle=maxcyc)
def main():
    rng=random.Random(23009);results=[];random_results=[];winds=[];paths=[]
    for L in (2,4,6,8,12,16):
        shape=(L,)*3;sites,edges=graph(shape);V=2*len(sites)
        s=[[1]*(L//2)+[-1]*(L//2)for i in range(3)];n=stripe(shape,s)
        m=stripe(shape,s,-1);r=convert(n,m,edges,V)
        assert winding(n)==winding(m)==[0]*3
        results.append(dict(L=L,**r))
        # Connecting distinct winding sectors; pure contractible gauge loops cannot do this.
        m=uniform(shape,(1,1,1));r=convert(n,m,edges,V)
        assert winding(m)==[L**3]*3
        winds.append(dict(L=L,initial=winding(n),final=winding(m),**r))
        for sgn in (s, [list(rng.sample(si,len(si)))for si in s]):
            n=stripe(shape,sgn);start=next(i for i,x in enumerate(n)if x)
            p=mobile(n,edges,V,start,all_paths=L<=4)
            paths.append(dict(L=L,kind='block' if sgn is s else 'random',**p))
        if L<=8:
            for j in range(6):
                s1=[rng.sample(si,len(si))for si in s];s2=[rng.sample(si,len(si))for si in s]
                r=convert(stripe(shape,s1,1),stripe(shape,s2,-1),edges,V)
                random_results.append(dict(L=L,trial=j,**r))
    coeffs=[cycle_coeff(l)for l in range(4,17,2)]
    obj=dict(local_Gauss_preserving_transitions=local_operator(),small_exhaustive=small_exhaustive(),stripe_conversion=results,random_conversion=random_results,winding_conversion=winds,charge_paths=paths,cycle_coefficients=coeffs)
    Path(__file__).with_suffix('.json').write_text(json.dumps(obj,indent=2)+'\n')
    print('small exhaustive',obj['small_exhaustive']);print('largest stripe',results[-1]);print('largest winding',winds[-1]);print('paths',paths);print('coefficients',coeffs)
if __name__=='__main__':main()
