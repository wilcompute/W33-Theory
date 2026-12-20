"""Five-dimensional pairing and the minimal ten-dimensional field-count test."""
import numpy as np,json

def run():
    sols=[];target=np.array([1,-3,2])
    for a in range(9):
        for b in range(9):
            for c in range(9):
                v=np.array([a,b,c])
                w=4*v+target
                s=6*v-3*target
                mandatory=np.array([b,a,c])
                if not (w[0]==w[1] and w[2]%2==0 and min(w)>=0 and min(s-mandatory)>=0):continue
                if any((s>0)&(s==mandatory)):continue
                assert (s.sum(),w.sum())==(6*v.sum(),4*v.sum())
                sols.append((int(v.sum()),v.tolist(),w.tolist(),s.tolist()))
    sols.sort()
    assert sols[0][0]==5 and sols[1][0]>5
    _,v,w,s=sols[0]
    # A 5D vector gives two Dirac and five extra scalars in the 10D reduction.
    # With five vectors the first-order kink-paired Dirac count must be odd,
    # so an assignment with each pair of Diracs kept together is impossible.
    assert w[0]%2==1 and w[2]//2%2==1
    return dict(minimal=sols[0],next=sols[1],totals=[sum(v),sum(w),sum(s)],
        extra_scalars=sum(s)-sum(v),kink_dirac=w[0],constant_dirac=w[2]//2,
        local_vacuum_trace=(np.array(s)-2*np.array(w)+2*np.array(v)).tolist())
if __name__=='__main__':print(json.dumps(run(),indent=2))