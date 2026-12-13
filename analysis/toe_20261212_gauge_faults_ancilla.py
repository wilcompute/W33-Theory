"""Gauge conversion with idle/correction faults, verified ancilla encoder, low-weight decoder."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_repeated_gauge_fix_faults.py').read_text(encoding='utf-8').split('print(json.dumps')[0])
from collections import defaultdict
def expanded(direction):
    fix=[(0,z) for z in gz] if direction=='to_RM' else [(x,0) for x in gx]
    conjugate=[(x,0) for x in gx] if direction=='to_RM' else [(0,z) for z in gz]
    checks=center+fix;S=span(checks);good={xor(s,e) for s in S for e in all_single}
    decoder={}
    for e in all_single:decoder.setdefault(syndrome(e,center),e)
    def correction(s):
        e=decoder[s&2047];t=(s^syndrome(e,checks))>>11
        for i,g in enumerate(conjugate):
            if (t>>i)&1:e=xor(e,g)
        return e
    records=set();cnt=exact=0
    for base in span(conjugate):
      for r in range(4):
       for i in range(15): # between checks including start/end of round
        for fault in all_single[1:]:
         e=base;prev=None;history=[]
         for rr in range(4):
          s=0
          for ii in range(15):
           if (rr,ii)==(r,i):e=xor(e,fault)
           if ii<14:s|=comm(e,checks[ii])<<ii
          history.append(s)
          if prev==s:
           out=xor(e,correction(s));assert out in good
           cnt+=1;exact+=out in S;records.add(tuple(history));break
          prev=s
         else:raise AssertionError('no termination')
    # Fault at product correction location, modeled as one post-local Pauli.
    corrections=0
    for base in span(conjugate):
        s=syndrome(base,checks);out=xor(base,correction(s));assert out in S
        c=correction(s)
        for i in range(15):
            if (c[0]|c[1])>>i&1:
                for p in (1,2,3):
                    e=((1<<i) if p&1 else 0,(1<<i) if p&2 else 0)
                    assert xor(out,e) in good;corrections+=1
    # Exact low-weight logical decoder with weight priority, then maximum count.
    logicalX=(127,0);logicalZ=(0,7)
    assert all(not comm(l,g) for l in [logicalX,logicalZ] for g in checks)
    def cls(e):return comm(e,logicalX)+2*comm(e,logicalZ)
    table=defaultdict(lambda:[Counter(),Counter(),Counter()]);examples={}
    for w in range(3):
        for pos in combinations(range(15),w):
            for p in product((1,2,3),repeat=w):
                e=(mask(i for i,v in zip(pos,p) if v&1),mask(i for i,v in zip(pos,p) if v&2))
                s=syndrome(e,checks);c=cls(e);table[s][w][c]+=1;examples[s,c]=e
    fail=[0]*3
    for s,ws in table.items():
        candidates=list(range(4))
        for w in range(3):
            m=max(ws[w][c] for c in candidates);candidates=[c for c in candidates if ws[w][c]==m]
        c=candidates[0]
        for w in range(3):fail[w]+=sum(ws[w].values())-ws[w][c]
    assert fail[:2]==[0,0]
    return dict(direction=direction,idle_fault_classes=cnt,idle_exact=exact,idle_contained=cnt-exact,
                correction_location_faults=corrections,distinct_idle_syndrome_transcripts=len(records),
                minimum_logical_failures_by_weight=fail,weight2_total=945,decoder_syndromes=len(table))
def ancilla():
    rows=[(z>>7)&255 for z in XA[3:]];assert len(rows)==4
    # Systematic row echelon form; prepare uniform superposition of row span.
    piv=[];G=rows.copy()
    for k in range(4):
        p=next(i for i in range(8) if any((r>>i)&1 for r in G[k:]))
        j=next(j for j in range(k,4) if (G[j]>>p)&1)
        G[k],G[j]=G[j],G[k];piv.append(p)
        for j in range(4):
            if j!=k and (G[j]>>p)&1:G[j]^=G[k]
    gates=[('reset',(i,)) for i in range(8)]+[('H',(p,)) for p in piv]
    gates += [('CX',(p,i)) for p,g in zip(piv,G) for i in range(8) if i not in piv and (g>>i)&1]
    checks=[(r,0) for r in rows]+[(0,r) for r in rows]
    S=span(checks);assert len(S)==256 and all(not comm(a,b) for a,b in combinations(checks,2))
    # Verify ideal preparation stabilizer propagation.
    def propagate(e,gs):
        x,z=e
        for op,qs in gs:
            i=qs[0]
            if op=='H':
                if ((x^z)>>i)&1:x^=1<<i;z^=1<<i
            elif op=='CX':
                j=qs[1]
                if (x>>i)&1:x^=1<<j
                if (z>>j)&1:z^=1<<i
        return x,z
    assert span([propagate((0,1<<i),gates) for i in range(8)])==S
    dec={}
    for w in range(9):
        for pos in combinations(range(8),w):
            for p in product((1,2,3),repeat=w):
                e=(mask(i for i,v in zip(pos,p) if v&1),mask(i for i,v in zip(pos,p) if v&2));dec.setdefault(syndrome(e,checks),e)
        if len(dec)==256:break
    assert len(dec)==256
    prep=0;maxw=0
    for loc,(op,qs) in enumerate(gates):
        for p in product(range(4),repeat=len(qs)):
            if not any(p):continue
            e=(mask(i for i,v in zip(qs,p) if v&1),mask(i for i,v in zip(qs,p) if v&2))
            e=propagate(e,gates[loc+1:]);maxw=max(maxw,weight(e))
            assert xor(e,dec[syndrome(e,checks)]) in S;prep+=1
    good={xor(s,e) for s in S for e in [(0,0)]+[((1<<i) if p&1 else 0,(1<<i) if p&2 else 0) for i in range(8) for p in (1,2,3)]}
    verify=0
    for i,c in enumerate(checks):
        supp=[k for k in range(8) if (c[0]|c[1])>>k&1]
        ev,_=cache[len(supp)]
        for (x,z),flip in ev:
            xx=mask(j for k,j in enumerate(supp) if x>>k&1);zz=mask(j for k,j in enumerate(supp) if z>>k&1)
            f=(zz,xx) if c[1] else (xx,zz)
            for r in range(4):
                e=(0,0);prev=None
                for rr in range(4):
                    s=0
                    for ii,g in enumerate(checks):
                        bit=comm(e,g)
                        if (rr,ii)==(r,i):bit^=flip;e=xor(e,f)
                        s|=bit<<ii
                    if s==prev:
                        assert xor(e,dec[s]) in good;verify+=1;break
                    prev=s
                else:raise AssertionError('ancilla syndrome not repeated')
    return dict(encoder_CNOT=sum(op=='CX' for op,q in gates),encoder_H=4,prep_fault_cases=prep,max_raw_propagated_weight=maxw,
                verification_fault_classes=verify,all_single_faults_contained=True)
if __name__=='__main__':
 print(json.dumps(dict(conversions=[expanded(d) for d in ['to_RM','to_Steane']],verified_ancilla=ancilla(),
    scope='single independent fault in preparation or extraction or idle or correction; no simultaneous faults; no fully autonomous controller; weight2 decoder bound only for independent data errors'),indent=2))
