"""Find actual Mathieu conjugators and bound half-spin multiplicities without lift signs."""
import numpy as np, json, subprocess
from mmgroup import mat24
Q=json.load(open('residual.json'))['quotient']
def cycles(p):
    seen=set();t=[]
    for i in range(24):
        if i in seen:continue
        n=len(seen)
        while i not in seen:
            seen.add(i);i=p[i]-1
        t.append(len(seen)-n)
    return sorted(t)
pairs={}
bound=0
for g,c in Q:
    t=cycles(g)
    if len(t)==24:continue
    # Half-spin trace is half the sum or difference of the two products.
    bound+=((0 if any(x%2==0 for x in t) else 2**(len(t)/2)))/2
    pairs.setdefault(str(t),{})[sum(c)]=g
splits=[x for x in pairs.values() if len(x)>1]
R=[[g,h] for x in splits for g,h in [list(x.values())]]
gen=[[int(v)+1 for v in mat24.m24num_to_perm(i)] for i in [12345,67890,12345678,2345678]]
code="""G:=Group(List(%s,PermList));;Print(Size(G),"\\n");
x:=();;for pair in %s do
 a:=PermList(pair[1]);;b:=PermList(pair[2]);;
 x:=RepresentativeAction(G,a,b);;
 Print(List([1..24],i->i^x),"\\n");
od;QUIT;
"""%(gen,R)
o=subprocess.run(['gap','-q','-b','-x','5000'],input=code,text=True,capture_output=True,check=True)
print(o.stdout,o.stderr[-300:],flush=True)
rows=o.stdout.splitlines()
assert int(rows[0])==244823040
out=[]
for (g,h),d,z in zip(R,splits,rows[1:]):
    p=json.loads(z)
    assert all(p[g[i]-1]==h[p[i]-1] for i in range(24))
    assert list(mat24.m24num_to_perm(mat24.perm_to_m24num([i-1 for i in p])))==[i-1 for i in p]
    out.append(dict(first=g,second=h,cycle=cycles(g),trace=list(d),conjugator=p))
assert len(out)==2
print(bound,(2048-bound)/192)
json.dump(dict(witnesses=out,bound=bound,lower_per_dimension=(2048-bound)/192),open('fusion.json','w'),indent=2)
