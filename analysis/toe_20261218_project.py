"""Exact invariant characters over the entire Monster frame family."""
from toe_20261218_frames import frames,mask,S,np,Counter,Path,json
from math import comb
chars=mask(range(8192))
lam=2*(chars@mask(S).T%2).sum(1)
print(Counter(map(int,lam)))
def bits(x):return int.from_bytes(np.packbits(x).tobytes(),'big')
boxes=[[bits(v==0) for v in (chars@mask(np.ravel(f)).T%2).reshape(8192,105,16).sum(2).T] for f in frames]
frequencies={int(l):bits(lam==l) for l in np.unique(lam)}
hist=Counter()
for a in boxes[0]:
 for b in boxes[1]:
    ab=a&b
    for c in boxes[2]:
        t=ab&c;n=t.bit_count()
        s=sum((336-l)*(t&v).bit_count() for l,v in frequencies.items())
        assert s%n==0
        hist[14-n.bit_length(),s//n]+=1
assert sum(hist.values())==105**3
def project(k,m):
    N=1<<k
    # J, 2A and 2B coefficients at conformal weights 0,1,2,3,4
    J=[1,0,196884,21493760,864299970]
    A=[1,0,4372,96256,1240002]
    B=[1,0,276,-2048,11202]
    v=[j+m*a+(N-1-m)*b for j,a,b in zip(J,A,B)]
    assert all(x%N==0 for x in v)
    return [x//N for x in v]
table=[dict(rank=k,axes=m,number=n,invariants=project(k,m)) for (k,m),n in sorted(hist.items())]
print(len(table),table[:3],table[-2:])
data=json.loads(Path(__file__).with_name('toe_20261218_frame_codes.json').read_text())
restrict=[]
for f in data['rank7']:
    h={0}
    for x in f:h|={x^y for y in h}
    active=sorted(set(S)&h)
    v=336-lam
    weights=Counter(map(int,len(active)-2*(chars@mask(active).T%2).sum(1)))
    restrict.append({str(a):n//64 for a,n in weights.items()})
print(restrict[0],len(set(map(lambda x:str(sorted(x.items())),restrict))))
assert all(x==restrict[0] for x in restrict)
# d_s for continuous-time graph diffusion with normalized jump rate one
t=np.geomspace(.001,100,1000)
heat=np.exp(-np.outer(t,lam/336))
ds=2*t*(heat@(lam/336))/heat.sum(1)
loss={}
for label,item in data['distribution'].items():
    w={int(k):v for k,v in item['weight'].items()}
    def dual(j):
        return sum(n*sum((-1)**i*comb(k,i)*comb(48-k,j-i) for i in range(j+1)) for k,n in w.items())//sum(w.values())
    assert dual(4)>0 and dual(5)==0 and min(k for k in w if k)>5
    loss[label]=dual(4)
print(min(loss.values()),max(loss.values()),ds.max())
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(table=table,rank7_character_sums=restrict[0],spectrum=Counter(map(int,lam)),heat_peak=float(ds.max()),time=float(t[ds.argmax()]),loss4=loss),indent=1)+'\n')
