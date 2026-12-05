"""Activate the rank-six orbit by adding physical one-contact neighborhoods."""
from orbit_activation import table,vectors,rank
from paired_activation import null,pr
import json

def main():
    V,O,A,B=table(); S=O[0]; idx={v:i for i,v in enumerate(V[3])}
    R=sum(1<<idx[v] for v in S); full=(1<<len(V[3]))-1
    balls=[sum(1<<i for i,w in enumerate(V[3]) if (v&w).bit_count()>=4) for v in S]
    assert len(set(n.bit_count() for n in balls))==1
    def columns(rows):
        out=[0]*len(V[3])
        for i,r in enumerate(rows):
            for j in vectors(r):out[j]|=1<<i
        return out
    ca,cb=columns(A),columns(B)
    def measure(T):
        Z=null(ca,list(vectors(T)));X=null(cb,list(vectors(T)))
        z=len(Z)-589+rank(B, full^T) if Z else 0
        x=len(X)-589+rank(A, full^T) if X else 0
        return [T.bit_count(),len(Z),len(X),z,x,pr(X,Z)]
    out=dict(keys=['coordinates','Z_kernel','X_kernel','Z_logical','X_logical','pairing_rank'],
             one_port=measure(R|balls[0]),
             two_ports=[(i,measure(R|balls[0]|balls[i])) for i in range(1,32)])
    adj_offsets=[i for i in range(1,32) if (S[0]&S[i]).bit_count()==4]
    assert adj_offsets==[i for i,m in out["two_ports"] if m[-1]]==[1,5,6]
    out["contact_offsets_positive_half"]=adj_offsets
    out["one_port_without_remote_orbit"]=measure(balls[0])
    out["adjacent_two_ports_without_remote_orbit"]=measure(balls[0]|balls[1])
    out["adjacent_two_ports_without_any_propagation"]=measure((balls[0]|balls[1])&~R)
    consecutive=[];r=R
    for k,b in enumerate(balls,1):
        r|=b;m=measure(r)
        consecutive.append((k,m))
        if m[-1]:break
    out['consecutive_ports_until_first_pair']=consecutive
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
