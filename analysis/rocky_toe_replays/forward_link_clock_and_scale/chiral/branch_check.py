"""Check completed guarded grids against the magnetic congruence."""
import argparse, math, re
from pathlib import Path
from mpmath import iv
iv.dps=40
p=argparse.ArgumentParser()
p.add_argument('charge',type=int,choices=(-4,6));a=p.parse_args()
q=a.charge
file,sz,step,expected_rank,alias={-4:("q-4_restart.txt",40,4,60,"1.261643074563"),
                                  6:("q6_checker.txt",34,8,70,"3.324125998939")}[q]
s=Path(file).read_text()
rows=re.findall(r'^([0-9]+) .* rank_range (\S+) (\S+) rank_radius (\S+)$',s,re.M)
assert [int(r[0]) for r in rows]==list(range(sz)),len(rows)
assert all(max(abs(float(lo)-expected_rank),abs(float(hi)-expected_rank))+float(e)<.5
           for _,lo,hi,e in rows),"rank disk is not decisive"
assert (-(pow(q//math.gcd(q,16),-1,step))*(expected_rank//math.gcd(q,16)))%step==step-1
f=[l.split() for l in s.splitlines() if l.startswith('FULL ')]
assert len(f)==1
_,qq,nx,ny,mean,rad,maxrad=f[0]
assert (int(qq),int(nx),int(ny))==(q,sz,sz)
# A tiny upward allowance covers complex-string conversion and printed radius.
cen=complex(mean)
radius=iv.mpf(alias)+iv.mpf(rad)+iv.mpf(abs(cen+1))+iv.mpf('1e-12')
assert radius.b<step
print(q,"rank",expected_rank,"branch modulus",step,"radius about −1 <",math.nextafter(float(radius.b),math.inf),"C=-1")
