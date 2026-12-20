"""Test diagonal sign lifts on both the 128-graph and entire 256-seed cloud."""
from transition_net import *
def run():
    y=cloud();w=np.r_[1,1,1,np.full(24,2)]
    t=(y*w)@y.T;z=y[~(t==7).any(1)]
    # Diagonal signs on each spinor coordinate. The two-slot points force the link signs.
    groups={}
    for name,pts in [('boundary',z),('cloud',y)]:
        pairs=[[] for i in range(8)]
        for x in pts:
            link=np.flatnonzero(x[3:11])
            if len(link):pairs[link[0]].append(np.flatnonzero(x[11:]))
        bits=np.arange(65536,dtype=int);good=np.ones(len(bits),bool)
        for p in pairs:
            if not p:continue
            a,b=p[0]
            for i,j in p:
                good&=(((bits>>a)^(bits>>b)^(bits>>i)^(bits>>j))&1)==0
        masks=((bits[good,None]>>np.arange(16))&1).reshape(-1,4,4)
        sectors=[tuple(map(int,q)) for q in masks.sum(2)%2]
        groups[name]=dict(lifts=len(masks),parity=Counter(map(str,sectors)),axis_counts=[len(np.unique(x,axis=0)) for x in masks.transpose(1,0,2)])
    return groups
if __name__=='__main__':print(json.dumps(run(),indent=2))
