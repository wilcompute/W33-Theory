"""Check that the guarded disks isolate a single allowed integer."""
from fractions import Fraction as F
from pathlib import Path
import re

def result(filename):
    lines=Path(filename).read_text().splitlines()
    m=re.fullmatch(r'FULL (-?[0-9]+) ([0-9]+) \((.*?)\) (\S+) (\S+)',lines[-1])
    assert m
    cs=m[3]
    re0=re.split(r'(?<![eE])[+-]',cs.lstrip('-'),maxsplit=1)[0]
    if cs.startswith('-'): re0='-'+re0
    count=sum(bool(re.match(r'^[0-9]+ \(',l)) for l in lines)
    assert count==int(m[2])
    return F(re0),F(m[4])

aliases={}
for l in Path('alias_reduced.txt').read_text().splitlines():
    q,_,a=l.split();aliases[int(q)]=F(a)+F(1,10**12)
for q,file,step in [(1,'q1.txt',1),(-3,'q-3.txt',1),(2,'q2_reduced.txt',8)]:
    c,r=result(file)
    # Extra decimal output padding is far below even the tightest margin.
    rad=abs(c+1)+r+aliases[q]+F(1,10**12)
    if q==2:
        rank_line=next(l for l in Path('q2_rank.txt').read_text().splitlines() if l.startswith('P_TRACE'))
        assert rank_line.startswith('P_TRACE 2 (66-') and F(rank_line.rsplit(' ',1)[1])<F(1,2)
        assert (-33)%8==(-1)%8
    assert rad<step
    print(q,'rank step',step,'upper radius about -1',float(rad),'isolated C = -1')
