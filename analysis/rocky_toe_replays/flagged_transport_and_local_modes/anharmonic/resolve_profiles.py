"""Verify that every harmonic collision in the companion Heawood census is a split chain."""
import json
from pathlib import Path
from collections import Counter
import sys
data=Path(sys.argv[1] if len(sys.argv)>1 else "../extra/harmonic_inverse.json")
doc=json.loads(data.read_text())
def label(r):
    z=Counter()
    for l,a,b in r["profile"]:
        z[(l,0)]+=a
        z[(l,1)]+=b
    return +z
def try_split(p,q):
    for (L,b),num in p.items():
        if b or not num or L%3 or L//3<6 or (L//3)%2:continue
        h=p.copy();h[(L,0)]-=1;h[(L//3,0)]+=1;h[(L//3,1)]+=2
        if +h==q:return L//3
    return None
count=0
for b in doc["collisions"]:
    b=sorted(b,key=lambda q:-q["genus"])
    split=[try_split(label(a),label(c)) for a,c in zip(b,b[1:])]
    assert all(split)
    count+=len(split)
    print('genera',[x["genus"] for x in b], 'short ring lengths',split)
assert doc["spectral_classes"]+count==doc["total_unsigned_profiles"]==86
print('all 86 unsigned profiles resolved by harmonic spectrum + positive-quartic slope')
