"""Relate the continuous families, discrete triads, and quantum check collisions."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import combinations
import json

def read(name):return json.loads(Path(__file__).with_name(name).read_text())
def run():
    flat=read('toe_20261217_phase_flats.json')
    cubic=read('toe_20261217_cubic_oscillator.json')
    triads=read('toe_20261217_thermal_roots.json')['triads']
    memory=read('toe_20261217_grid_memory.json')
    g=cubic['grids']
    lines=cubic['lines']
    sites=[tuple(sorted({i for t in grid for i in lines[t]})) for grid in g]
    assert len(set(sites))==120
    fibers=defaultdict(list)
    for j in range(120):
        fibers[tuple((w>>j)&1 for w in memory['X'][:40])].append(j)
    assert len(fibers)==40
    triad_map={tuple(sorted(sites.index(tuple(v)) for v in triple)):k for k,triple in triads.items()}
    assert set(triad_map)==set(map(tuple,fibers.values()))
    roots={}
    for fiber,k in triad_map.items():
        sets=[]
        for j in fiber:
            bad={i for i,h in enumerate(g) if len(set(h)&set(g[j]))%2}
            sets.append(tuple(i for i,v in enumerate(flat['grids']) if bad.isdisjoint(v)))
        assert len(set(sets))==1 and len(sets[0])==9
        roots[k]=set(sets[0])
    families=[]
    for f in flat['sm']:
        k,=[k for k,r in roots.items() if set(f)<=r]
        families.append(k)
    print(Counter(Counter(families).values()))
    assert set(Counter(families).values())=={18}
    # Each grid has six lines and all triads together cover every grid.
    assert sorted(i for fiber in triad_map for i in fiber)==list(range(120))
    return dict(family_to_triad=families,triad_to_grid={k:list(a) for a,k in triad_map.items()})
if __name__=='__main__':
    data=run()
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
