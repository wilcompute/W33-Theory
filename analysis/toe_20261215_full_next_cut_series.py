"""Complete first correction of charged energy on every unfrozen edge.
Enumerate all cuts <=5 via spanning-tree cut coordinates; all harmonics for N=3^k.
"""
import numpy as np,itertools as it,json,time
from collections import Counter
from toe_20261215_depth_and_exchange import graph
from toe_20261215_star_connected_series import coeff
def cuts(E,marked,adj,L):
    # Root tree, build its fundamental cut masks.
    parent={0:(-1,-1)};order=[0]
    for a in order:
        for b,i in adj[a]:
            if b not in parent:parent[b]=(a,i);order.append(b)
    assert len(order)==80
    sub={a:1<<a for a in order};masks={}
    for a in order[:0:-1]:
        b,i=parent[a];sub[b]|=sub[a]
        s=sub[a];mask=sum(1<<j for j,(u,v) in enumerate(E) if j not in marked and ((s>>u)^(s>>v))&1)
        masks[i]=(s,mask)
    base=list(masks.values());out=[]
    def rec(start,remaining,vs,es):
        if remaining==0:
            if es.bit_count()<=5:
                assert es.bit_count()>=3
                out.append((vs,es))
            return
        for j in range(start,len(base)-remaining+1):
            x,y=base[j];rec(j+1,remaining-1,vs^x,es^y)
    for k in range(1,6):rec(0,k,0,0)
    assert len(set(y for x,y in out))==len(out)
    hist=Counter(y.bit_count() for x,y in out)
    assert hist[3]==6 and hist[4]==74
    out2=[]
    for vbits,ebits in out:
        if vbits.bit_count()>40:vbits^=(1<<80)-1
        vs=[v for v in range(80) if vbits>>v&1]
        s=[i for i in range(160) if ebits>>i&1]
        orient=np.array([1 if vbits>>E[i][0]&1 else -1 for i in s])
        A=L[:,s]*orient
        assert not np.any(A.sum(1))
        out2.append((vs,s,A))
    low=[v for v,a in enumerate(adj) if len(a)==3]
    assert not any(b in low for a in low for b,i in adj[a])
    assert all(len(vs)==1 for vs,s,A in out2 if len(s)<=4)
    return out2,hist
def fhat(N):
    k=np.arange(N);f=np.zeros(N);f[1:]=(-1.)**k[1:]*np.cos(np.pi*k[1:]/N)/(4*N*N*np.sin(np.pi*k[1:]/N)**2);return f
def lead(N,A):
    d=A.shape[1];h=np.arange(1,N);f=fhat(N)
    g=N*N*(1-np.cos(2*np.pi*np.arange(N)/N))
    dp={0:np.ones(N-1)}
    for S in range(1,1<<d):
        v=sum(dp[S^(1<<j)] for j in range(d) if S>>j&1)
        if S!=(1<<d)-1:
            q=A[:,[j for j in range(d) if S>>j&1]].sum(1)
            cnt=Counter(abs(int(t)) for t in q if t)
            gap=sum(n*g[(k*h)%N] for k,n in cnt.items());assert np.all(gap>0)
            v=v/gap
        dp[S]=v
    return float(N*N*(-1)**(d-1)*np.sum(f[h]**d*(np.cos(2*np.pi*h/N)-1)*dp[(1<<d)-1]))
def repeat(N,A):
    d=A.shape[1];assert d in (3,4)
    # Enumerate labeled repeated insertions, divide 2! for double counting.
    ht=np.array([(h,t) for h in range(1,N) for t in range(1,N) if (h-t)%N]);h,t=ht.T;u=(h-t)%N
    f=fhat(N);g=N*N*(1-np.cos(2*np.pi*np.arange(N)/N))
    counts=np.zeros((d,d),int)
    for i,j in it.combinations(range(d),2):
        counts[i,j]=np.count_nonzero((A[:,i]!=0)&(A[:,j]!=0))
    assert np.max(np.count_nonzero(A,axis=1))<=2
    ans=0.
    for r in range(d):
        vals=[h]*d;vals[r]=t;vals.append(u);pos=list(range(d))+[r];dp={0:np.ones(len(h))}
        for S in range(1,1<<(d+1)):
            v=sum(dp[S^(1<<j)] for j in range(d+1) if S>>j&1)
            if S!=(1<<(d+1))-1:
                q=[np.zeros(len(h),int) for j in range(d)]
                for j in range(d+1):
                    if S>>j&1:q[pos[j]]=q[pos[j]]+vals[j]
                gap=sum(counts[i,j]*g[(q[i]-q[j])%N] for i,j in it.combinations(range(d),2));assert np.all(gap>0)
                v=v/gap
            dp[S]=v
        ans+=float(N*N*(-1)**d*np.sum(f[h]**(d-1)*f[t]*f[u]*(np.cos(2*np.pi*h/N)-1)*dp[(1<<(d+1))-1])/2)
    return ans
def main():
    E,M,adj,L=graph();C,hist=cuts(E,M,adj,L);out=[]
    stars=[(vs,s,A) for vs,s,A in C if len(s)<=4]
    for N in [3,9,27,81]:
        vals=[(vs,s,lead(N,A),repeat(N,A) if len(s)<=4 else 0.) for vs,s,A in C]
        # Existing isolated perturbation series is independent control.
        if N<=27:
            for d in [3,4]:
                v=next(v for v,q in enumerate(adj) if len(q)==d)
                c=next((s,A) for vs,s,A in stars if vs==[v]);s,A=c
                cnt=np.zeros((d,d),int)
                for i,j in it.combinations(range(d),2):cnt[i,j]=cnt[j,i]=np.count_nonzero((A[:,i]!=0)&(A[:,j]!=0))
                delta=coeff(N,cnt,1,d+1)-coeff(N,cnt,0,d+1);r=next(q[3] for q in vals if q[0]==[v])
                assert abs(delta[d+1]-r)<max(1e-23,abs(r)*1e-5),(N,d,delta[d+1],r)
        edges=[]
        for i in range(160):
            if i in M:continue
            ss=[q for q in vals if i in q[1]];d=min(len(q[1]) for q in ss)
            leading=sum(q[2] for q in ss if len(q[1])==d)
            nextstar=sum(q[3] for q in ss if len(q[1])==d)
            nextcut=sum(q[2] for q in ss if len(q[1])==d+1)
            edges.append({'edge':i,'d':d,'leading':leading,'repeated':nextstar,'larger_cut':nextcut,'first_correction':nextstar+nextcut})
        summary={}
        for d in [3,4]:
            a=[r for r in edges if r['d']==d]
            summary[d]={'n':len(a),'positive':sum(r['first_correction']>0 for r in a),'negative':sum(r['first_correction']<0 for r in a),'min':min(r['first_correction'] for r in a),'max':max(r['first_correction'] for r in a),'larger_cut_count':sum(r['larger_cut']!=0 for r in a)}
        out.append({'N':N,'summary':summary,'edges':edges})
    return {'cut_histogram':dict(hist),'size5_smaller_sides_histogram':dict(Counter(len(vs) for vs,s,A in C if len(s)==5)),'size5_sides':[vs for vs,s,A in C if len(s)==5],'rows':out,'scope':'full native first correction x^(2d+1) of N² charged-neutral energy, equal-weight magnetic octagons, centered electric energy, x=N²r'}
if __name__=='__main__':print(json.dumps(main(),separators=(',',':')))
