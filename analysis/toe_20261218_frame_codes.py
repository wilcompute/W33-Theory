"""Exhaustive frame distribution from Boolean character weight masks."""
from toe_20261218_frames import frames,core,mask,r2,Path,Counter,np,json,itertools
chars=mask(range(8192))
W=[]
for family in frames:
    values=(chars@mask(np.ravel(family)).T%2).reshape(8192,105,16).sum(2)
    assert ((values-values[:,0,None])%8==0).all()
    W.append(values)
assert not ((sum(t[:,0] for t in W)%8).any())
def bits(x):return int.from_bytes(np.packbits(x).tobytes(),'big')
def bins(x):return [bits(x==i) for i in (0,4,8)]
hist=Counter();low=[];example={}
boxes=[[bins(x) for x in t.T] for t in W]
for i,(a0,a4,a8) in enumerate(boxes[0]):
    for j,(b0,b4,b8) in enumerate(boxes[1]):
        d0=a0&b0; d4=(a0&b4)|(a4&b0); d8=(a8&b0)|(a4&b4)|(a0&b8)
        for k,(c0,c4,c8) in enumerate(boxes[2]):
            z=(d0&c0).bit_count()
            n8=((d8&c0)|(d4&c4)|(d0&c8)).bit_count()//z
            key=(14-z.bit_length(),n8)
            hist[key]+=1
            example.setdefault(key,(i,j,k))
            if key[0]==7:low.append((i,j,k))
assert sum(hist.values())==105**3
def cols(ids):return sum([f[i] for i,f in zip(ids,frames)],[])
enumerators={}
for key,ids in example.items():
    x=cols(ids)
    words=np.unique(chars@mask(x).T%2,axis=0)
    w=Counter(map(int,words.sum(1)))
    assert len(words)==1<<key[0] and w[8]==key[1] and w[48]==1
    enumerators[str(key)]=dict(count=hist[key],weight=w,example=x)
print(len(hist),len(low),hist[13,18])
print(Counter(len(set(cols(i))&set(cols(j))) for i,j in itertools.combinations(low,2)))
print(Counter(len(set(cols(i))&set(core)) for i in low))
print('distinct',len(set(sum(map(cols,low),[]))))
# At rank seven, the three disjoint weight-16 supports define affine blocks.
for ids in low:
    W=np.unique(chars@mask(cols(ids)).T%2,axis=0)
    blocks=W[W.sum(1)==16]
    assert blocks.shape==(3,48) and (blocks.sum(0)==1).all()
    span0=mask(range(8))[:,:3]@blocks%2
    linear=[]
    for x in W:
        if not np.any((span0==x).all(1)):
            linear.append(x)
            span0=np.vstack([span0,span0^x])
    assert len(linear)==4
    for b in blocks:assert len(set(map(tuple,np.array(linear)[:,b==1].T)))==16
assert len(low)==7
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(distribution=enumerators,rank7=list(map(cols,low))),indent=1)+'\n')
