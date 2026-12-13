"""Repeated verified CSS gauge-fix syndrome extraction: all single Pauli fault classes."""
from itertools import product,combinations
from functools import reduce
import json
from collections import Counter
def mask(xs):return sum(1<<i for i in xs)
def par(x):return x.bit_count()%2
def comm(a,b):return par((a[0]&b[1])^(a[1]&b[0]))
def xor(a,b):return (a[0]^b[0],a[1]^b[1])
def syndrome(e,checks):return sum(comm(e,c)<<i for i,c in enumerate(checks))
def span(gs):
    S={(0,0)}
    for g in gs:S|={xor(g,s) for s in S}
    return S
def weight(e):return (e[0]|e[1]).bit_count()
# All inequivalent circuit faults for verified GHZ measurement of X^n.
# Measurement fault parity is modeled before the corresponding readout.
def events(n):
    cats=list(range(n));ver=list(range(n,2*n-1));data=list(range(2*n-1,3*n-1))
    gates=[('reset',(i,)) for i in cats+ver]+[('H',(0,))]
    gates += [('CX',(0,i)) for i in cats[1:]]
    gates += [('CX',(i,ver[i])) for i in range(n-1)]+[('CX',(i+1,ver[i])) for i in range(n-1)]
    gates += [('readZ',(i,)) for i in ver]+[('CX',(i,j)) for i,j in zip(cats,data)]+[('readX',(i,)) for i in cats]
    out=Counter();rejected=0
    for loc,(op,qs) in enumerate(gates):
        for a in product(range(4),repeat=len(qs)):
            if not any(a):continue
            x=mask(i for i,p in zip(qs,a) if p&1);z=mask(i for i,p in zip(qs,a) if p&2)
            bad=False;flip=0
            for g,q in gates[loc if op.startswith('read') else loc+1:]:
                i=q[0]
                if g=='H':
                    if ((x^z)>>i)&1:x^=1<<i;z^=1<<i
                elif g=='CX':
                    j=q[1]
                    if (x>>i)&1:x^=1<<j
                    if (z>>j)&1:z^=1<<i
                elif g=='readZ':bad|=bool((x>>i)&1)
                elif g=='readX':flip^=(z>>i)&1
            if bad:rejected+=1;continue
            e=(x>>(2*n-1),z>>(2*n-1))
            # GHZ global X error propagates full check, a target stabilizer.
            if weight(e)>1:e=xor(e,((1<<n)-1,0))
            assert weight(e)<=1
            out[e,flip]+=1
    # Basis changes for Z measurements are one-site; covered by local errors
    # before or after measurement, including anticommute parity.
    for i in range(n):
        for p in (1,2,3):
            e=((1<<i) if p&1 else 0,(1<<i) if p&2 else 0)
            out[e,0]+=1;out[e,par(e[1])]+=1
    return out,rejected
V=list(product(range(2),repeat=4))[1:]
XA=[mask(i for i in range(7) if V[i][j]) for j in range(1,4)]+[mask(i for i in range(7,15) if V[i][j]) for j in range(1,4)]+[mask(range(7,15))]
XB=[mask(i for i in range(15) if V[i][j]) for j in range(4)]
gx=[120,102,85];gz=[2191,645,390]
center=[(x,0) for x in XB]+[(0,z) for z in XA]
all_single=[(0,0)]+[((1<<i) if p&1 else 0,(1<<i) if p&2 else 0) for i in range(15) for p in (1,2,3)]
cache={}
for n in {w.bit_count() for w in XB+XA+gx+gz}:cache[n]=events(n)
def run(direction):
    fix=[(0,z) for z in gz] if direction=='to_RM' else [(x,0) for x in gx]
    conjugate=[(x,0) for x in gx] if direction=='to_RM' else [(0,z) for z in gz]
    checks=center+fix
    assert all(not comm(a,b) for a,b in combinations(checks,2))
    S=span(checks);assert len(S)==2**14
    good={xor(s,e) for s in S for e in all_single}
    # Decoder uses common syndrome to remove a representative physical error,
    # then conjugate gauge corrections fix three measured gauge signs.
    decoder={}
    for e in all_single:decoder.setdefault(syndrome(e,center),e)
    def correction(s):
        e=decoder.get(s&2047)
        assert e is not None
        t=(s^syndrome(e,checks))>>11
        for i,g in enumerate(conjugate):
            if (t>>i)&1:e=xor(e,g)
        return e
    def simulate(initial,where=None,event=None):
        e=initial;prev=None
        for r in range(4):
            s=0
            for i,c in enumerate(checks):
                bit=comm(e,c)
                if where==(r,i):
                    f,flip=event;bit^=flip;e=xor(e,f)
                s|=bit<<i
            if s==prev:return xor(e,correction(s)),r+1
            prev=s
        raise AssertionError('no repeated syndrome')
    # All eight random gauge outcomes; a reference gauge state is equivalent
    # to conjugate Pauli errors relative to the + target gauge.
    baselines=list(span(conjugate));count=0;exact=0;maxround=0
    for base in baselines:
        for e in all_single:
            out,r=simulate(xor(base,e));assert out in S
        for i,c in enumerate(checks):
            supp=[j for j in range(15) if (c[0]|c[1])>>j&1]
            isz=bool(c[1]);ev,_=cache[len(supp)]
            for (x,z),flip in ev:
                xx=mask(j for k,j in enumerate(supp) if x>>k&1);zz=mask(j for k,j in enumerate(supp) if z>>k&1)
                f=(zz,xx) if isz else (xx,zz)
                for r in range(4):
                    out,rr=simulate(base,(r,i),(f,flip))
                    assert out in good,(direction,i,r,f,flip,out)
                    count+=1;exact+=out in S;maxround=max(rr,maxround)
    return dict(direction=direction,checks=len(checks),incoming_error_cases=len(baselines)*len(all_single),accepted_fault_classes_times_locations=count,exactly_corrected=exact,contained_residual=count-exact,max_rounds=maxround)
print(json.dumps(dict(switches=[run(d) for d in ['to_RM','to_Steane']],gadget_fault_classes={n:len(v[0]) for n,v in cache.items()},scope='single fault or one incoming error, not both; verified cat retry after rejection, ideal classical decoder and product Pauli correction; no memory faults or autonomous controller'),indent=2))
