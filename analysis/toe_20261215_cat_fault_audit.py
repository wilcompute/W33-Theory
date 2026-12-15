"""Single-location Pauli audit of verified qutrit cat measurements.
Uses optimized check x vectors from previous script. All data checks have eigenvalue 1.
"""
import numpy as np,json,itertools as it
from pathlib import Path
from collections import Counter
P=Path(__file__).parent
def main():
    A=np.array(json.loads((P/'toe_20261215_coherent_stream_gauge_results.json').read_text())['emitter']['adjacency'],dtype=int)%3
    d=json.loads((P/'toe_20261215_w33_hankel_verifier_results.json').read_text())['verifier']
    C=np.array(d['check_x'],dtype=int);out=[]
    # All 160 single physical Pauli syndromes in graph state.
    weight1=set()
    for i in range(20):
        for a,b in it.product(range(3),repeat=2):
            if not(a or b):continue
            e=(-a*A[:,i])%3;e[i]=(e[i]+b)%3;weight1.add(tuple(e))
    for k,h in enumerate(C):
        z=A@h%3;ids=np.flatnonzero((h!=0)|(z!=0));w=len(ids);N=20+w+w-1
        cat=list(range(20,20+w));ver=list(range(20+w,N));ops=[]
        for j in cat+ver:ops.append(('prep',(j,),None))
        ops.append(('F',(cat[0],),None))
        for j in cat[1:]:ops.append(('SUM',(cat[0],j),None))
        # Verify equality all against first cat; Z measurements deferred.
        for j,v in zip(cat[1:],ver):
            ops.append(('SUM',(cat[0],v),None));ops.append(('SUM',(j,v),(2,)))
        for j,i in zip(cat,ids):ops.append(('CP',(j,int(i)),(int(h[i]),int(z[i]))))
        for j in cat:ops.append(('measureX',(j,),None))
        for j in ver:ops.append(('measureZ',(j,),None))
        def prop(x,z,g):
            typ,us,p=g;a=us[0]
            if typ=='F':x[a],z[a]=-z[a]%3,x[a]
            if typ=='SUM':
                b=us[1];q=1 if p is None else p[0];x[b]=(x[b]+q*x[a])%3;z[a]=(z[a]-q*z[b])%3
            if typ=='CP':
                b=us[1];u,v=p;z[a]=(z[a]+v*x[b]-u*z[b])%3;x[b]=(x[b]+u*x[a])%3;z[b]=(z[b]+v*x[a])%3
        count=Counter()
        for l,g in enumerate(ops):
            typ,us,p=g
            if typ.startswith('measure'):faults=[(0,1),(0,2)] if typ=='measureX' else [(1,0),(2,0)]
            else:faults=[q for q in it.product(range(3),repeat=2*len(us)) if any(q)]
            for fault in faults:
                x=np.zeros(N,int);z=np.zeros(N,int)
                for j,a in enumerate(us):x[a],z[a]=fault[2*j:2*j+2]
                for op in ops[l+1:]:prop(x,z,op)
                e=(z[:20]-A@x[:20])%3
                if np.any(x[ver]):count['cat_reject']+=1
                elif z[cat].sum()%3:count['check_reject']+=1
                elif np.any(C[k+1:]@e%3):count['later_check_reject']+=1
                elif not np.any(e):count['accepted_harmless']+=1
                elif tuple(e) in weight1:count['accepted_weight1_equivalent']+=1
                else:raise AssertionError((k,l,g,fault,e))
                # Even before later syndrome checks, conditional on verified cat
                # and current accepted measurement, no high-weight residual.
                if not np.any(x[ver]) and not z[cat].sum()%3:
                    assert not np.any(e) or tuple(e) in weight1
        out.append({'check':k,'weight':int(w),'locations':len(ops),'counts':dict(count)})
    total=Counter()
    for a in out:total.update(a['counts'])
    return {'per_check':out,'totals':dict(total),'fault_cases':sum(total.values()),'scope':'one prep, Fourier, SUM, local controlled Weyl, or classical measurement fault at one location of verifier; ideal resource input, earlier/later checks otherwise ideal; no idles, loss, leakage, or two faults; accepted weight1 errors NOT removed by postselection, correctable using block distance3 with ideal recovery'}
if __name__=='__main__':print(json.dumps(main(),indent=2))
