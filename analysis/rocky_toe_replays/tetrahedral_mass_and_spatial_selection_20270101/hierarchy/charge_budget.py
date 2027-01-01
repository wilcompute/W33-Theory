"""Finite integer record budget enforces the directed odd-power ladder."""
from pathlib import Path
import itertools as it,json
import numpy as np
from tetra_ladders import edges,fano

def test(m):
    # flag charge: B=1, A=0. Grade m*|subset|+stage. Total Q=5m.
    # A and B are hopping sublattices, not an inserted sign of energy.
    Q=5*m;E=edges();B=fano();nmax=Q
    states=list(it.product(range(16),range(6),range(7),range(m)))
    g=lambda v,r:m*v.bit_count()+r
    charge=lambda a,v,r:Q-g(v,r)-a
    for v,e,p,r in states:
        for a in (0,1):
            n=charge(a,v,r);assert 0<=n<=nmax and n+g(v,r)+a==Q
    # Candidate exchange from B to A: matching with grade unchanged; one
    # forward/backward record adjacency with Fano incidence, either direction.
    # Charge rule n'_A = n_B + 1 - (grade'-grade); one local charge unit maximum.
    hist={-1:0,0:0,1:0};admitted={-1:0,0:0,1:0};maxdegree=0
    index={s:i for i,s in enumerate(states)}
    for v,e,p,r in states:
        n=charge(1,v,r);grade=g(v,r);cand=[(v,e,p,r,0)]
        # ordinary stage step / wrap with raising or lowering one subset entry
        if r<m-1:forward=[(v,e,q,r+1)for q in np.flatnonzero(B[:,p])]
        else:
            forward=[(v|(1<<i),e,q,0)for i in range(4)if not v>>i&1 for q in np.flatnonzero(B[:,p])]
        if r>0:back=[(v,e,q,r-1)for q in np.flatnonzero(B[:,p])]
        else:
            back=[(v^(1<<i),e,q,m-1)for i in range(4)if v>>i&1 for q in np.flatnonzero(B[:,p])]
        cand += [(*s,1)for s in forward]+[(*s,-1)for s in back]
        local=0
        for a,b,c,d,dgrade in cand:
            assert (a,b,int(c),d) in index and g(a,d)-grade==dgrade
            hist[dgrade]+=1
            n2=charge(0,a,d);nshift=n2-n
            assert nshift==1-dgrade
            if abs(nshift)<=1:
                admitted[dgrade]+=1;local+=1
                assert dgrade>=0 and g(a,d)+n2==g(v,r)+n+1
            else:assert dgrade==-1 and nshift==2
        maxdegree=max(maxdegree,local)
    assert admitted[-1]==0 and admitted[0]==hist[0] and admitted[1]==hist[1]
    assert hist[-1]==hist[1]
    assert maxdegree==13
    # Both signs of record edges existed before selection, Hermitian conjugates
    # remain present in the accepted Hamiltonian on opposite flag direction.
    return {'m':m,'charge':Q,'reference_charge_levels':nmax+1,'states_in_fixed_charge':2*len(states),
            'candidate_forward_reverse_counts':hist,'admitted_counts':admitted,
            'unit_hops':sum(admitted.values()),'max_outdegree':maxdegree}
def main():
    data={'finite_record_controls':[test(m)for m in (1,2,3,7)],
          'grade':'m*subset_weight+stage','flag_charges':[0,1],'conserved_charge':'grade+flag+reference',
          'primitive_rule':'one record step and at most one reference-charge step; flag reverses on every hop',
          'scope':'supplied local primitive and global conserved integer charge, not a derivation of microscopic conservation'}
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
    print('PASS charge-budget selected directed ladders',data['finite_record_controls'])
if __name__=='__main__':main()
