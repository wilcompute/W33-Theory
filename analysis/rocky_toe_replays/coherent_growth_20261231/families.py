"""E6 -> SO(10) x U(1) -> SU(5) x U(1)^2 charge and texture audit."""
from itertools import product

# dimensions, psi, chi and SU5 twice the Dynkin index
branch = dict(T=(10,1,-1,3),F=(5,1,3,1),N=(1,1,-5,0),
              U=(5,-2,2,1),D=(5,-2,-2,1),S=(1,4,0,0))

def test():
    out = []
    for a,b in product(range(3),repeat=2):
        if a==b==0:
            continue
        q = {k:(a*v[1]+b*v[2]+1)%3-1 for k,v in branch.items()}
        def charge(s):
            return sum(q[i] for i in s)%3
        def minimum(s):
            c = sum(q[i]**3*branch[i][0] for i in s)
            m = sum(q[i]*branch[i][3] for i in s)
            return next(g for g in range(1,10) if g*c%9==g*m%3==0)
        assert minimum('TFNUDS')==1
        assert all(charge(s)==0 for s in ['TTU','TFD','FNU','UDS'])
        # Off-diagonal NS plus bare Majoranas possible?
        out.append(dict(generator=[a,b],charges=q,minimum=[minimum(s) for s in ['TF','TFN','TFNS','TFNUDS']],
                        allowed=[s for s in ['NN','NS','SS','UD','TTTF','FUFU'] if charge(s)==0]))
    # Nonzero same-sign charged 15 forces b=0, hence N also charged.
    same = [z for z in out if z['charges']['T']==z['charges']['F']!=0]
    assert len(same)==2 and all(z['charges']['N']!=0 for z in same)
    # Check all residual charges admitting heavy UD mass and same-sign light 15.
    assert not any('UD' in z['allowed'] for z in same)
    solutions = set()
    for charges in product(range(3),repeat=6):
        assignment = dict(zip(branch,charges))
        if all(sum(assignment[v] for v in term)%3==0 for term in ('TTU','TFD','FNU','UDS')):
            solutions.add(charges)
    scan = {tuple(row['charges'][k]%3 for k in branch) for row in out}
    assert solutions==scan|{(0,)*6}
    # Let the generator vary across three copies; permit either bar5 to stay light.
    # Test full-rank invariant masses via multiset matching of allowed charges.
    from collections import Counter
    mass_ok = 0
    survivors = []
    for triple in product(sorted(solutions),repeat=3):
        heavy = Counter((-r[3])%3 for r in triple)
        bars = Counter(r[j] for r in triple for j in (1,4))
        if heavy-bars:
            continue
        mass_ok += 1
        light = bars-heavy
        if all(r[0] for r in triple) and light[0]==0:
            survivors.append([triple,dict(light)])
    assert mass_ok==431 and len(survivors)==6
    for triple,light in survivors:
        assert all(len(set(r))==1 for r in triple)
        assert sorted(Counter(r[0] for r in triple).values())==[1,2]
    return dict(scan=out,assignments=len(solutions)**3,heavy_pairs=mass_ok,all_light_charged=survivors)

def neutral():
    # Positive majority. Three active LH states, four + sterile, two - sterile.
    import numpy as np
    rng = np.random.default_rng(13180)
    rows = []
    for _ in range(10):
        H = rng.normal(size=(2,4))+1j*rng.normal(size=(2,4))
        y = .001*(rng.normal(size=(3,4))+1j*rng.normal(size=(3,4)))
        A = np.vstack((y,H))
        M = np.block([[np.zeros((5,5)),A],[A.T,np.zeros((4,4))]])
        s = np.linalg.svd(M,compute_uv=False)
        assert s[-1]<1.e-12 and s[-2]>1.e-7
        assert np.allclose(s[0:8:2],s[1:8:2])
        assert s[3]>.05 and s[4]<.01
        rows.append([float(s[-1]),float(s[-2]),float(s[-4])])
    return rows

if __name__=='__main__':
    print(test(),neutral())
