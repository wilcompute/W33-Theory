"""Hamming-code support algebra determines the two switched E8 bracket scales."""
from pathlib import Path
import itertools,collections,json
ns={}
exec(Path(__file__).with_name('e8_graded_contraction.py').read_text().split('B=modes(4);')[0],ns)
R,F,A,frame,add=ns['R'],ns['F'],ns['A'],ns['frame'],ns['add']
def dot(a,b):return sum(a[i]*A[i][j]*b[j] for i in range(8) for j in range(8))
support={}
for v in R-F:
    x=tuple(dot(v,f) for f in frame)
    assert set(x)<={-1,0,1} and sum(y!=0 for y in x)==4
    support[v]=sum(1<<i for i,y in enumerate(x) if y)
hist=collections.Counter(support.values());assert len(hist)==14 and set(hist.values())=={16}
code={0}
for s in hist:code|={s^t for t in list(code)}
assert len(code)==16 and {x.bit_count() for x in code}=={0,4,8}
assert sum((a&b).bit_count()==0 for a,b in itertools.combinations(hist,2))==7
assert sum((a&b).bit_count()==2 for a,b in itertools.combinations(hist,2))==84
cats=collections.Counter()
for a,b in itertools.combinations(sorted(R),2):
    c=add(a,b)
    if c not in R:continue
    t=int(a not in F)+int(b not in F)-int(c not in F)
    if a in F or b in F:assert t==0;cats['frame_complement_to_complement']+=1
    else:
        if support[a]==support[b]:
            assert c in F and t==2;cats['same_tetrad_to_frame']+=1
        else:
            assert c not in F and t==1 and support[c]==support[a]^support[b];cats['different_tetrad_to_complement']+=1
assert cats=={'frame_complement_to_complement':896,'same_tetrad_to_frame':448,'different_tetrad_to_complement':5376}
print(json.dumps({'code_words':sorted(code),'supports':sorted(hist),'counts':cats,'test_pairs':240*239//2,'nonzero_root_sum_brackets':sum(cats.values())},indent=2))
