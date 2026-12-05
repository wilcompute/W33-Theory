"""Exact finite rank certificate for the 11/12-exterior lower-bound refinement."""
from polar_pair import restricted_rank

def attempt(d):
    # A=span e0,e1,e2; B intersects A in dimension d.
    A=7
    B=(1<<d)-1 | ((1<<(3-d))-1)<<3
    normals=[i for i in range(1,32) if i&A and i&B]
    rows=set()
    for w in normals:
        # A check inside W has three top incidences {w,t,w+t}.
        # It avoids both balls iff its restriction to each 3-space
        # has rank 2; otherwise H intersects that center in >=2.
        for t in range(1,32):
            if t==w: continue
            if (t&A) in (0,w&A) or (t&B) in (0,w&B):continue
            rows.add(sum(1<<i for i in (w,t,w^t)))
    mask=sum(1<<w for w in normals)
    assert all((h&mask).bit_count()==3 for h in rows) # all-ones kernel
    rank=restricted_rank(normals,lambda w:[r for r in rows if r>>w&1])
    assert (len(normals),rank)=={1:(25,24),2:(26,25),3:(28,27)}[d]
    return len(normals),rank

if __name__=='__main__':
    for d in (1,2,3):print(d,*attempt(d))
