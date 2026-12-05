"""Exact Pauli propagation for the gauge-preserving seven-layer Heawood readout.
python fault_census.py ../../gauge_carriers_and_3d_membranes/heawood_carriers.py
"""
from collections import Counter
from itertools import product,combinations
import importlib.util,sys
import numpy as np
P=3
NN=27
M=[21,22];R=[23,24];O=[25,26]
I=np.eye(NN,dtype=np.int16)

def reduce_rows(A):
    A=np.asarray(A,dtype=np.int16).reshape(-1,NN).copy()%3
    j=0;piv=[]
    for k in range(NN):
        c=np.flatnonzero(A[j:,k])
        if not len(c):continue
        a=c[0]+j;A[[j,a]]=A[[a,j]];p=A[j]*A[j,k]%3
        A=(A-A[:,k:k+1]*p)%3; A[j]=p
        j+=1;piv.append(k)
        if j==len(A):break
    return A[:j],piv

def inside(A,V):
    B,pivs=reduce_rows(A)
    return np.all((V-V[:,pivs]@B)%3==0,axis=1)

def null(A,V):
    return np.all((V@np.array(A,dtype=np.int16).T)%3==0,axis=1)

def gauge(H,pos,root):
    g=np.zeros((NN,14),dtype=np.int16)
    for e,(u,v) in enumerate(H.edges):g[e,u]=-1;g[e,v]=1
    for i in range(2):g[M[i],pos[i]]=1;g[R[i],root]=1
    return g.T

def pad_rows(a):
    return np.pad(np.asarray(a,dtype=np.int16),((0,0),(0,NN-21)))

def enumerate_births(H):
    for b in range(1<<14):
        fs=H.faces(b)
        if len(fs)!=7:continue
        for r in range(14):
            new=H.faces(b^(1<<r))
            if len(new)!=5:continue
            missing=[w for z,w in fs if not any(z==u for u,_ in new)]
            best=None
            for x,y in combinations(missing,2):
                for i,j in product(range(2),repeat=2):
                    a,c=H.rooted(x,r,i),H.rooted(y,r,j)
                    if len(set(e for e,s in H.links(a)+H.links(c)))!=11:continue
                    plan=H.schedule(a,c)
                    if best is None or len(plan)<len(best[2]):best=(a,c,plan)
            assert len(best[2])==7
            yield b,r,[z for z,w in fs],[z for z,w in new],best

def make_events(H,r,best):
    a,c,plan=best;lines=[H.links(a),H.links(c)];walks=[a,c]
    tick=[0,0];pos=[r,r];gate=[];at=[]
    for layer,moves in enumerate(plan,1):
        for i,on in enumerate(moves):
            if not on:continue
            e,s=lines[i][tick[i]]
            x=I.copy();x[M[i],e]=s
            y=I.copy();y[M[i],e]=-s
            assert np.array_equal((x@y)%3,I)
            old=gauge(H,pos,r);tick[i]+=1;pos[i]=walks[i][tick[i]]
            assert np.array_equal((old@x.T)%3,gauge(H,pos,r)%3)
            gate.append((x,y));at.append(('hop',layer,i,[e,M[i]],gauge(H,pos,r),e,s))
    for i in range(2):
        m,ref,o=M[i],R[i],O[i]
        x=I.copy();x[m,m]=0;x[m,ref]=1;x[m,o]=-1;x[o,m]=1;x[o,ref]=-1
        y=I.copy();y[m,m]=1;y[m,o]=1;y[m,ref]=0;y[o,m]=-1;y[o,ref]=1;y[o,o]=0
        assert np.array_equal((x@y)%3,I)
        assert np.array_equal((gauge(H,pos,r)@x.T)%3,gauge(H,pos,r)%3)
        gate.append((x,y));at.append(('extract',8+i,i,[m,ref,o],gauge(H,pos,r),None,None))
    nxt=I.copy();dual=I.copy();events=[]
    for g,ev in reversed(list(zip(gate,at))):
        events.append((ev,nxt,dual));nxt=nxt@g[0]%3;dual=dual@g[1].T%3
    assert np.array_equal((nxt.T@dual)%3,I)
    W=[]
    for line in lines:
        w=np.zeros(NN,dtype=np.int16)
        for e,s in line:w[e]+=s
        W.append(w)
    assert np.array_equal(nxt[O,:21]%3,np.array(W)[:,:21]%3)
    return list(reversed(events)),np.array(W)

def make_checks(H,r,old,new,W):
    g=gauge(H,[r,r],r)
    GX=g[:,:].copy();GX[:,21:]=0
    X=np.vstack((GX,I[M[0]]+I[R[0]],I[M[1]]+I[R[1]]))
    B=np.array([I[M[0]]-I[R[0]],I[M[1]]-I[R[1]]])
    Znew=pad_rows(new);Zold=pad_rows(old)
    assert not np.any((X@Znew.T)%3) and not np.any((X@Zold.T)%3)
    E=np.vstack((I[O[0]]-W[0],I[O[1]]-W[1]))
    assert len(reduce_rows(np.vstack((Znew,W)))[1])==len(reduce_rows(Zold)[1])==6
    cols=np.flatnonzero(np.all(Znew[:,:21]%3==0,axis=0))
    guard=[c for c in [(1,0),(0,1),(1,1),(1,2)] if np.all((np.array(c)@W[:,cols])%3!=0)]
    return X,Znew,Zold,B,E,cols,guard

NS={}
for w in (2,3):
    A=np.array(list(product(range(3),repeat=2*w))[1:],dtype=np.int16)
    NS[w]=(A[:,:w],A[:,w:])

def scan(H,configs):
    totals=Counter();checks=Counter(); witness={}
    for b,r,old,new,best in configs:
        events,W=make_events(H,r,best);X,Znew,Zold,B,E,cols,guard=make_checks(H,r,old,new,W)
        assert len(guard)==1
        gc=np.array(guard[0],dtype=np.int16);gc[gc==2]=-1
        assert np.count_nonzero(gc@W%3)==11 and np.count_nonzero(gc)==2
        assert np.count_nonzero(gc@W==2)+np.count_nonzero(gc@W==-2)==1
        checks[len(cols),tuple(np.array(guard[0])@W[:,cols]%3)]+=1
        positive=int(np.sum(np.any(W[:,cols]%3,axis=0)))
        assert positive==len(cols)
        variants={
            'baseline':np.vstack((Znew,B)),
            'consistency':np.vstack((Znew,B,E)),
            'known-old-full':np.vstack((Zold,B,I[O])),
            'known-old-1guard':np.vstack((Znew,B,I[O],np.array(guard[0])@W))
        }
        Ztrue={'baseline':variants['consistency'],'consistency':variants['consistency'],
               'known-old-full':variants['known-old-full'],'known-old-1guard':variants['known-old-full']}
        for (tag,t,i,S,g,e,s),xu,zu in events:
            c,d=NS[len(S)];a=c@xu[:,S].T%3; z=d@zu[:,S].T%3
            gauge_ok=null(g[:,S],d);xx=null(X,z)
            assert np.array_equal(gauge_ok,null(gauge(H,[r,r],r),z))
            xtriv=inside(X,a)
            for name,zz in variants.items():
                invisible=xx&null(zz,a)
                harmless=xtriv&inside(Ztrue[name],z)
                assert np.all(~harmless|invisible)
                for label,subset in [('gauge',gauge_ok),('unconstrained-only',~gauge_ok)]:
                    key=(tag,name,label)
                    totals[key+('total',)]+=int(subset.sum())
                    totals[key+('flagged',)]+=int((subset&~invisible).sum())
                    totals[key+('harmless',)]+=int((subset&invisible&harmless).sum())
                    totals[key+('silent-bad',)]+=int((subset&invisible&~harmless).sum())
                # Include a concrete shifted-data-plus-carrier branch with all output
                # consistency checks satisfied, and any bare-carrier false transcript.
                for case,mask in [
                    ('false-transcript',gauge_ok&invisible&~harmless&~null(E,a)),
                    ('data-and-transcript',gauge_ok&invisible&~harmless&np.any(a[:,:21],axis=1)&null(E,a)),
                    ('pure-phase',gauge_ok&invisible&~harmless&np.any(z!=0,axis=1)&~np.any(a,axis=1))
                ]:
                    if case in witness or not np.any(mask):continue
                    j=np.flatnonzero(mask)[0]
                    coords=lambda v:[(int(k),int(v[k])) for k in np.flatnonzero(v)]
                    witness[case]=(b,r,tag,t,i,S,c[j].tolist(),d[j].tolist(),coords(a[j]),coords(z[j]))
    return totals,checks,witness

def encoded_output_postwrite():
    # CSS [[4,2,2]]_3: |b1,b2> -> sum_t |t,t+b1,t+b1+b2,t+b2>/sqrt(3).
    # Unlike computational-basis repetition, this code checks both shifts and phases.
    xs=np.ones(4,dtype=int)
    zs=np.array([1,-1,1,-1])
    assert xs@zs%3==0
    out=set()
    for t,b,c in product(range(3),repeat=3):
        w=np.array([t,t+b,t+b+c,t+c])%3
        assert zs@w%3==0
        assert tuple(w) not in out
        out.add(tuple(w))
    assert len(out)==27
    for i,a,b in product(range(4),range(3),range(3)):
        if a or b:assert (a*zs[i]%3,b*xs[i]%3)!=(0,0)
    assert np.array([0,1,1,0])@zs%3==0 # Weight-two logical X.
    print('post-write [[4,2,2]]_3 neutral output code flags all',4*8,'single-output Paulis')

def main(path):
    spec=importlib.util.spec_from_file_location('heawood_ref',path);H=importlib.util.module_from_spec(spec);spec.loader.exec_module(H)
    cs=list(enumerate_births(H));assert len(cs)==224
    totals,checks,witness=scan(H,cs)
    for k,v in sorted(totals.items()):print(*k,v)
    print('guard pattern',dict(checks))
    for k,v in witness.items():print('witness',k,v)
    encoded_output_postwrite()
    assert all(not v for k,v in totals.items() if k[1].startswith('known-old') and k[-1]=='silent-bad')
if __name__=='__main__':main(sys.argv[1])
