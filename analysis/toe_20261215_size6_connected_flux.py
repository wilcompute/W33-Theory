"""Complete size<=6 cut census, linked two-star harmonic kernel and leading mixed charge law."""
import numpy as np,itertools as it,json,subprocess,tempfile
from pathlib import Path
from collections import Counter
from toe_20261215_depth_and_exchange import graph
from toe_20261215_full_next_cut_series import fhat
P=Path(__file__).parent
def census(E,M,adj):
    par={0:(-1,-1)};order=[0]
    for a in order:
        for b,i in adj[a]:
            if b not in par:par[b]=(a,i);order.append(b)
    sub={a:1<<a for a in order};base=[]
    for a in order[:0:-1]:
        b,i=par[a];sub[b]|=sub[a];s=sub[a]
        mask=sum(1<<j for j,(u,v) in enumerate(E) if j not in M and ((s>>u)^(s>>v))&1)
        base.append((s,mask))
    split=lambda x:[(x>>(64*k))%2**64 for k in range(3)]
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'cuts';subprocess.run(['g++','-O3','-std=c++17',str(P/'toe_20261215_cut_census6.cpp'),'-o',str(exe)],check=True)
        inp=str(len(base))+'\n'+'\n'.join(' '.join(map(str,split(s)+split(e))) for s,e in base)+'\n'
        r=subprocess.run([str(exe)],input=inp,text=True,capture_output=True,check=True)
    cuts=[];checked=list(map(int,r.stderr.split()))
    from math import comb
    assert checked==[comb(79,k) for k in range(1,7)]
    for l in r.stdout.splitlines():
        d,*a=map(int,l.split());v=sum(x<<(64*k) for k,x in enumerate(a[:3]));e=sum(x<<(64*k) for k,x in enumerate(a[3:]))
        if v.bit_count()>40:v^=(1<<80)-1
        V=[k for k in range(80) if v>>k&1];S=[k for k in range(160) if e>>k&1]
        assert len(S)==d;cuts.append((V,S))
    assert len(set(tuple(s) for v,s in cuts))==len(cuts)
    return cuts,checked
def kernels(N,A,B):
    """For each nonzero harmonic pair h,k, complete 6th order connected
    coefficient from two disjoint stars including self-energy derivative.
    A and B each have three signed arms, columns sum zero."""
    H,K=np.meshgrid(np.arange(1,N),np.arange(1,N),indexing='ij')
    h=H.ravel();k=K.ravel();g=N*N*(1-np.cos(2*np.pi*np.arange(N)/N))
    def gap(a,b):
        c=Counter(zip(map(int,a),map(int,b)))
        return sum(n*g[(x*h+y*k)%N] for (x,y),n in c.items() if x or y)
    D={};P0={0:np.ones(len(h),dtype=np.longdouble)};D3=[]
    # sums over 3 permutations, plus derivative sum of reciprocal gaps.
    for U,isA in [(A,True),(B,False)]:
        v=np.zeros(len(h),dtype=np.longdouble);vp=v.copy()
        for perm in it.permutations(range(3)):
            a=U[:,perm[0]];b=a+U[:,perm[1]];z=np.zeros(len(a),int)
            x=gap(a,z) if isA else gap(z,a);y=gap(b,z) if isA else gap(z,b)
            w=1/(x.astype(np.longdouble)*y)
            v+=w;vp+=w*(1/x+1/y)
        D3.append((v,vp))
    # Full DP with closed partial words excluded.
    for S in range(1,64):
        if S in [7,56]:P0[S]=np.zeros(len(h));continue
        z=sum(P0[S^(1<<j)] for j in range(6) if S>>j&1)
        if S!=63:
            a=A[:,[j for j in range(3) if S>>j&1]].sum(1);b=B[:,[j for j in range(3) if S>>(j+3)&1]].sum(1)
            x=gap(a,b);assert np.all(x>0)
            z=z/x
        P0[S]=z
    v,vp=D3[0];w,wp=D3[1];conn=-P0[63]+vp*w+v*wp
    f=fhat(N).astype(np.longdouble)
    amp=N*N*f[h]**3*f[k]**3*conn
    # Cross difference of charged backgrounds for signed net charges +1,+/-1.
    Z=np.exp(2j*np.pi*h/N)-1;W=np.exp(2j*np.pi*k/N)-1
    mixed=[float(np.sum(amp*np.real(Z*W))),float(np.sum(amp*np.real(Z*W.conj())))]
    return mixed,float(np.max(abs(conn))),int(np.count_nonzero((np.count_nonzero(A,axis=1)>0)&(np.count_nonzero(B,axis=1)>0)))
def main():
    E,M,adj,L=graph();C,checked=census(E,M,adj)
    hist=Counter(len(s) for v,s in C);low=[v for v,q in enumerate(adj) if len(q)==3]
    six=[(v,s) for v,s in C if len(s)==6]
    typehist=Counter()
    for v,s in six:
        a=set(v);vis={v[0]};stack=[v[0]]
        while stack:
            x=stack.pop()
            for y,i in adj[x]:
                if y in a and y not in vis:vis.add(y);stack.append(y)
        typehist[(len(v),len(vis)==len(v))]+=1
    # Leading bond contribution for general unit charges, single common star.
    # N3,9,27: factor for common signed orientation vs opposite orientation
    # relative to single unit background; direct harmonic computation.
    from toe_20261215_full_next_cut_series import lead
    def lead_q(N,A,q):
        d=A.shape[1];h=np.arange(1,N);f=fhat(N);g=N*N*(1-np.cos(2*np.pi*np.arange(N)/N));dp={0:np.ones(N-1)}
        for S in range(1,1<<d):
            v=sum(dp[S^(1<<j)] for j in range(d) if S>>j&1)
            if S!=(1<<d)-1:
                y=A[:,[j for j in range(d) if S>>j&1]].sum(1)
                cnt=Counter(abs(int(t)) for t in y if t);gap=sum(n*g[(k*h)%N] for k,n in cnt.items());v=v/gap
            dp[S]=v
        return float(N*N*(-1)**(d-1)*np.sum(f[h]**d*(np.cos(2*np.pi*h*q/N)-1)*dp[(1<<d)-1]))
    def arms(v):
        s=sorted(i for b,i in adj[v]);return s,L[:,s]*np.array([1 if E[i][0]==v else -1 for i in s])
    sample=[]
    for v in [low[0],0]:
        s,A=arms(v)
        for N in [3,9,27,81]:
            a=lead_q(N,A,1);b=lead_q(N,A,2)
            sample.append({'vertex':v,'N':N,'single':a,'same_signed_cross_over_single':b/a-2,'opposite_signed_cross_over_single':-2})
    rows=[]
    for a,b in it.combinations(low,2):
        s,A=arms(a);t,B=arms(b);assert not set(s)&set(t)
        for N in [3,9,27]:
            m,k,o=kernels(N,A,B)
            if o==0:assert k<1e-18
            rows.append({'vertices':[a,b],'N':N,'shared_octagons':o,'cross_equal':m[0],'cross_opposite':m[1],'max_linked_kernel':k})
    return {'cut_histogram':dict(hist),'checked_tree_combinations':checked,'size6_types':[{'side_vertices':a,'connected':b,'count':c} for (a,b),c in sorted(typehist.items())],'size6_sides':[v for v,s in six],'pair_charge_law':sample,'two_star_linked':rows,'scope':'exact cut census and connected sixth-order two-disjoint-star contribution, not all sixth-order edge corrections'}
if __name__=='__main__':print(json.dumps(main(),indent=2))
