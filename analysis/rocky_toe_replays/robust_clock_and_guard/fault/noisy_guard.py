"""Pauli injection into real guard hops and two-link rail comparison circuits."""
import importlib.util,sys
from itertools import product
from collections import Counter
import numpy as np

def load(file,name):
    sp=importlib.util.spec_from_file_location(name,file)
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    return m

P=3
BR={}
for w in (2,3):
    a=np.array(list(product(range(P),repeat=2*w))[1:],dtype=np.int16)
    BR[w]=a[:,:w],a[:,w:]

def null(A,V):
    return np.all((V@A.T)%3==0,axis=1)

def reduce_rows(A):
    A=A.copy()%3; j=0; piv=[]
    for k in range(A.shape[1]):
        c=np.flatnonzero(A[j:,k])
        if not len(c):continue
        a=c[0]+j;A[[j,a]]=A[[a,j]];v=A[j]*A[j,k]%3
        A=(A-A[:,k:k+1]*v)%3;A[j]=v
        piv.append(k);j+=1
        if j==len(A):break
    return A[:j],piv

def inside(A,V):
    B,p=reduce_rows(A)
    return np.all((V-V[:,p]@B)%3==0,axis=1)

def line_to_dense(line):
    W=np.zeros(21,dtype=np.int16)
    for e,s in line:W[e]+=s
    return W

def circuit(H,config,arch):
    mask,r,old,new,best=config
    a,b,plan=best
    two=[H.links(a),H.links(b)]
    F=np.array(new,dtype=np.int16)
    erased=np.flatnonzero(np.all(F%3==0,axis=0))
    w=np.array([line_to_dense(x) for x in two])
    guard=[g for g in [(1,0),(0,1),(1,1),(1,-1)] if np.all((np.array(g)@w[:,erased])%3!=0)]
    assert len(guard)==1 and len(erased)==3
    def reverse(line):return [(e,-s) for e,s in line[::-1]]
    g=[span if sign==1 else reverse(span) for span,sign in zip(two,guard[0])]
    guard=g[0]+g[1]
    assert len(guard)==12 and np.count_nonzero(line_to_dense(guard)%3)==11
    guards={'before':1,'after':1,'bracket':2,'repeat-reverse':2,'rail':1,'rail+checks':1}[arch]
    extra=(6 if arch=='rail+checks' else 0)
    rails=arch.startswith('rail')
    K=2+guards+extra
    data=27 if rails else 21
    N=data+3*K
    edge=list(H.edges)
    raillist={}
    if rails:
        for j,e in enumerate(erased):
            k=21+2*j
            edge.extend([H.edges[e]]*2)
            raillist[e]=(k,k+1)
    roots=[r]*(2+guards)
    if extra:
        roots.extend([H.edges[e][0] for e in erased for _ in range(2)])
    I=np.eye(N,dtype=np.int16)
    M=np.arange(data,data+K)
    R=np.arange(data+K,data+2*K)
    O=np.arange(data+2*K,N)
    pos=roots.copy()
    def gauge():
        q=np.zeros((14,N),dtype=np.int16)
        for e,(u,v) in enumerate(edge):q[u,e]=-1;q[v,e]=1
        for i in range(K):q[pos[i],M[i]]=1;q[roots[i],R[i]]=1
        return q
    xs=[];zs=[];where=[]
    def hop(i,e,s,tag):
        u,v=edge[e] if s==1 else edge[e][::-1]
        assert pos[i]==u
        gx=gauge();X=I.copy();X[M[i],e]=s;Y=I.copy();Y[e,M[i]]=-s
        pos[i]=v
        assert np.array_equal((gx@X.T)%3,gauge()%3)
        assert np.array_equal((X@Y.T)%3,I)
        xs.append(X);zs.append(Y);where.append((tag,i,(e,int(M[i])),gauge()))
    def finish(i,tag):
        assert pos[i]==roots[i]
        m,ref,o=M[i],R[i],O[i]
        x=I.copy();x[m,m]=0;x[m,ref]=1;x[m,o]=-1;x[o,m]=1;x[o,ref]=-1
        y=I.copy();y[m,m]=1;y[m,o]=1;y[m,ref]=0;y[o,m]=-1;y[o,ref]=1;y[o,o]=0
        assert np.array_equal((x@y)%3,I)
        assert np.array_equal((gauge()@x.T)%3,gauge()%3)
        xs.append(x);zs.append(y.T);where.append((tag,i,(int(m),int(ref),int(o)),gauge()))
    def read_guard(i,line):
        for e,s in line:hop(i,e,s,'guard-hop')
        finish(i,'guard-write')
    if arch in ('before','bracket'):read_guard(2,guard)
    ii=[0,0]
    for la in plan:
        for i,on in enumerate(la):
            if on:
                e,s=two[i][ii[i]];ii[i]+=1;hop(i,e,s,'main-hop')
    finish(0,'main-write');finish(1,'main-write')
    if arch in ('after','rail','rail+checks'):read_guard(2,guard)
    if arch in ('bracket','repeat-reverse'):
        if arch=='repeat-reverse':read_guard(2,guard)
        read_guard(3,reverse(guard))
    if extra:
        i=3
        for e in erased:
            for partner in raillist[e]:
                # Equality of same-oriented duplicate links is the neutral two-hop loop.
                hop(i,e,1,'check-hop')
                hop(i,partner,-1,'check-hop')
                finish(i,'check-write');i+=1
        assert i==K
    Xn,Zn=I.copy(),I.copy()
    events=[]
    for loc,x,z in reversed(list(zip(where,xs,zs))):
        events.append((loc,Xn,Zn));Xn=Xn@x%3;Zn=Zn@z%3
    assert np.array_equal((Xn.T@Zn)%3,I)
    X=gauge();X[:,21:]=0
    X=np.vstack((X,I[M]+I[R]))
    B=I[M]-I[R]
    Pn=np.pad(F,((0,0),(0,N-21)))
    Po=np.pad(np.array(old,dtype=np.int16),((0,0),(0,N-21)))
    assert not np.any((X@Po.T)%3)
    report=(X,np.vstack((Pn,B,I[O])),np.vstack((Po,B,I[O])))
    return events,report,erased,raillist,gauge(),data

def scan_one(H,config,arch):
    events,report,erased,raillist,G,data=circuit(H,config,arch)
    X,Zcheck,Zold=report
    totals=Counter();witness={}
    last={}
    for n,(loc,tx,tz) in enumerate(reversed(events)):
        tag,i,S,gg=loc
        if tag.endswith('hop') and S[0] in erased:last[S[0]]=n
    for n,(loc,tx,tz) in enumerate(reversed(events)):
        tag,i,S,gg=loc
        a,b=BR[len(S)];x=a@tx[:,list(S)].T%3;z=b@tz[:,list(S)].T%3
        gauge_ok=null(gg[:,list(S)],b)
        assert np.array_equal(gauge_ok,null(G,z))
        raw=x.copy()
        if raillist:
            for e,(u,v) in raillist.items():
                # Transfer Z to logical (sum) and syndrome; X majority correction
                # leaves no logical shift if no more than one rail was touched.
                assert np.all(np.count_nonzero(x[:,[e,u,v]],axis=1)<=1)
                z[:,e]=(z[:,e]+z[:,u]+z[:,v])%3
                z[:,[u,v]]=0
                x[:,[e,u,v]]=0
        miss=null(X,z)&null(Zcheck,x)
        harmless=inside(X,x)&inside(Zold,z)
        assert np.all(~harmless|miss)
        for cls,sel in [('all',np.ones(len(a),bool)),('gauge',gauge_ok)]:
            for kind,f in [('all',sel),('miss-harmful',sel&miss&~harmless),('miss-correctable-rail',sel&miss&harmless&np.any(raw!=x,axis=1)),('flag',sel&~miss)]:
                totals[arch,tag,cls,kind]+=int(f.sum())
        if not raillist and n in last.values():
            # An X fault on the erased link alone, just after its final use.
            j=np.flatnonzero(np.all(a==[1,0],axis=1)&np.all(b==0,axis=1))[0]
            assert miss[j] and not harmless[j] and gauge_ok[j]
            witness[n]=[tag,i,S[0],np.flatnonzero(raw[j]).tolist()]
        if tag=='guard-hop' and 'first-guard' not in witness:
            sel=np.flatnonzero(miss&~harmless&gauge_ok)
            if len(sel):
                j=sel[0]
                witness['first-guard']=[tag,i,S,a[j].tolist(),b[j].tolist(),[(int(k),int(raw[j,k])) for k in np.flatnonzero(raw[j])]]
    return totals,witness

def check_decoder():
    def d(v):
        a,b,c=v;db=(b-a)%3;dc=(c-a)%3
        m=b if b==c else a
        return (m,db,dc)
    seen=set()
    for a,b,c in product(range(3),repeat=3):
        j=d((a,b,c));assert j not in seen;seen.add(j)
        for lam in range(3):assert d(((a+lam)%3,(b+lam)%3,(c+lam)%3))==((j[0]+lam)%3,*j[1:])
    for a,k,e in product(range(3),range(3),range(1,3)):
        v=[a]*3;v[k]=(v[k]+e)%3
        assert d(v)[0]==a and d(v)[1:]!=(0,0)
    print('coherent majority decoder: all 27 basis states permutation/equivariance; all 18 one-rail shifts corrected')

def main(paths):
    H=load(paths[0],'carrier_ref');prior=load(paths[1],'fault_ref')
    configs=list(prior.enumerate_births(H))
    assert len(configs)==224
    check_decoder();result=Counter()
    archs=paths[2:] or ['before','after','bracket','repeat-reverse','rail','rail+checks']
    for ar in archs:
        for n,cfg in enumerate(configs):
            this,wit=scan_one(H,cfg,ar)
            result.update(this)
            if n==0:print('witness',ar,wit,flush=True)
    for k,v in sorted(result.items()):print(*k,v)
    for ar in archs:
        print('summary',ar,{f:sum(v for k,v in result.items() if k[0]==ar and k[2:] == ('all',f)) for f in ('all','miss-harmful','miss-correctable-rail','flag')})
    for ar in archs:
        assert (sum(v for k,v in result.items() if k[0]==ar and k[2:] == ('all','miss-harmful'))==0)==ar.startswith('rail')
if __name__=='__main__':main(sys.argv[1:])
