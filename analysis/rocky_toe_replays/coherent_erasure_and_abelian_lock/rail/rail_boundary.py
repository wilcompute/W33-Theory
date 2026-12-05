"""Exact qutrit Pauli fault injection at the physical rail-block boundaries."""
from itertools import product
from collections import Counter
P=3
def plus(u,v):return [(a+b)%3 for a,b in zip(u,v)]
def gate(x,z,k,j,s):
    x,z=x[:],z[:]
    if k=='sum':
        x[j]=(x[j]+s*x[0])%3
        z[0]=(z[0]-s*z[j])%3
    elif k=='fm':
        x[j],z[j]=z[j],(-x[j])%3
    else:raise ValueError(k)
    return x,z
def gz(g,q):
    h,z=gate(g,[0]*3,*q)
    assert z==[0]*3
    return h

def cases(supp):
    for a in list(product(range(3),repeat=2*len(supp)))[1:]:
        w=len(supp);x=[0]*3;z=[0]*3
        for j,e in enumerate(supp):x[e],z[e]=a[j],a[w+j]
        yield x,z

def census():
    prep=[('sum',1,-1),('fm',1,0),('sum',1,1),('sum',2,-1),('fm',2,0),('sum',2,1)]
    predecode=[('sum',1,-1),('sum',2,-1)]
    ops=prep+predecode+[('majority',None,None)]
    counts=Counter();witness={}
    g=[1,1,1]
    for i,(k,j,s) in enumerate(ops):
        if k!='majority':g=gz(g,(k,j,s))
        supp=([0,j] if k=='sum' else [j] if k=='fm' else [0,1,2])
        for xa,za in cases(supp):
            restricted=sum(a*b for a,b in zip(g,za))%3==0
            x,z=xa[:],za[:]
            prep_flag=False
            if i<6:
                for h in prep[i+1:]:x,z=gate(x,z,*h)
                prep_flag=len(set(x))>1
                for h in predecode:x,z=gate(x,z,*h)
            elif i<8:
                for h in predecode[i-5:]:x,z=gate(x,z,*h)
            if i<8:x[0]=(x[0]+(x[1] if x[1]==x[2] else 0))%3
            # This ideal terminal syndrome read distinguishes constant shift relative to 0,
            # and phases in the syndrome-only registers are constant on the occupied branch.
            dec_flag=bool(x[1] or x[2])
            bad=bool(x[0] or z[0])
            mode='prep' if i<6 else 'decode'
            group='gauge' if restricted else 'unrestricted-only'
            for tag,flag in [('decode-only',dec_flag),('prep+decode',dec_flag or prep_flag)]:
                kind='flag' if flag else 'silent-harmful' if bad else 'silent-harmless'
                counts[mode,group,tag,kind]+=1
                if kind=='silent-harmful':witness.setdefault((mode,group,tag),(i,xa,za,x,z))
    return counts,witness

def replay_active_boundary():
    # Augmented code: the retained three-rail block remains the output, with two
    # SAME concatenation blocks for both neighboring logical fluxes disjoint.
    # A single faulty transversal primitive can affect at most one rail per block.
    # Check exactly that ideal vote corrects any resulting joint X shifts; Wilson
    # difference need not be measured to apply the correction if retaining block.
    for a,b,j,x,y in product(range(3),range(3),range(3),range(3),range(3)):
        u,v=[a]*3,[b]*3
        u[j]=(u[j]+x)%3;v[j]=(v[j]+y)%3
        mu=lambda r:r[1] if r[1]==r[2] else r[0]
        assert mu(u)==a and mu(v)==b and (mu(v)-mu(u))%3==(b-a)%3
    # Gauge action offsets on encoded physical target: all rail units shift.
    print('retained-rail X boundary: 243 cases of correlated one-index shifts corrected')
if __name__=='__main__':
    c,w=census()
    for k,v in sorted(c.items()):print(*k,v)
    for k,v in sorted(w.items()):print('witness',k,v)
    replay_active_boundary()

def encoded_transfer():
    # Coordinates: spent source S0..2; destination D0..2; neutral readout R0..2.
    # All link rails transform by the same endpoint shift. The flag extractor
    # adds the X-label of S to R, with F sign chosen so Z_S adds +1.
    G=[1]*6+[0]*3
    def apply(x,z,name,j):
        x,z=x[:],z[:]
        if name=='swap':
            a,b=j,j+3;x[a],x[b]=x[b],x[a];z[a],z[b]=z[b],z[a]
        elif name=='tap':
            x[j]=(x[j]+z[j+6])%3
            x[j+6]=(x[j+6]+z[j])%3
        return x,z
    # Perfect source |a,a,a>, physical fresh |+> on all destinations and
    # |0> flags. Preparation entries below refer *only* to fresh registers.
    jobs=[('prep',j,[j]) for j in range(3,9)]
    jobs += [('swap',j,[j,j+3]) for j in range(3)]
    jobs += [('tap',j,[j,j+6]) for j in range(3)]
    jobs += [('read',j,[j]) for j in range(6,9)]
    stats=Counter(); witness=None
    for k,(name,j,ids) in enumerate(jobs):
        errs=list(product(range(3),repeat=2*len(ids)))[1:]
        if name=='read':errs=[(1,0),(2,0)]
        for p in errs:
            x=[0]*9;z=[0]*9
            for l,u in enumerate(ids):x[u],z[u]=p[l],p[l+len(ids)]
            g=sum(a*b for a,b in zip(G,z))%3==0
            for name1,j1,_ in jobs[k+1:]:
                x,z=apply(x,z,name1,j1)
            assert sum(a*b for a,b in zip(G,z))%3==0 if g else True
            flags=any(x[6:])
            # Correctable X labels are measured only in the mathematical output
            # criterion: the physical destination remains in its code.
            wt=sum(i!=0 for i in x[3:6]);phase=sum(z[3:6])%3
            good=wt<=1 and phase==0
            kind='flag' if flags else 'accepted-clean-or-correctable' if good else 'silent-harmful'
            stats['all',name,kind]+=1
            if g:stats['gauge',name,kind]+=1
            if name=='swap' and not good and not flags:witness=(j,p,x[3:6],z[3:6])
    assert sum(v for (g,n,k),v in stats.items() if g=='gauge' and k=='silent-harmful')==0
    assert sum(v for (g,n,k),v in stats.items() if g=='all' and k=='silent-harmful')>0
    for k,v in sorted(stats.items()):print('protected-transfer',*k,v)
    print('unrestricted transfer witness',witness)

if __name__=='__main__':encoded_transfer()

def dense_preparation():
    # Independent complex-amplitude comparison, including an input with
    # different amplitudes/phases in all three configurations.
    from cmath import exp,pi,sqrt
    keys=list(product(range(3),repeat=3))
    omega=exp(2j*pi/3)
    v=[1/sqrt(3),1j/sqrt(3),-1/sqrt(3)]
    init={k:v[k[0]]/3 for k in keys}
    def prep(a):
        for j in (1,2):
            for sign in (-1,0,1):
                b={k:0j for k in keys}
                for k in keys:
                    q=list(k)
                    if sign:
                        q[j]=(q[j]+sign*q[0])%3;b[tuple(q)]+=a[k]
                    else:
                        for r in range(3):
                            q[j]=r;b[tuple(q)]+=omega**(-r*k[j])*a[k]/sqrt(3)
                a=b
        return a
    a=prep(init)
    assert max(abs(a[k]-(v[k[0]] if len(set(k))==1 else 0)) for k in keys)<1e-12
    print('independent coherent three-rail preparation vector replay passed')

if __name__=='__main__':dense_preparation()
