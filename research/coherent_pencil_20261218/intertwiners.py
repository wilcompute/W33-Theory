"""Decode signed monomial actions on the entire Monster coordinate frame."""
from mmgroup import MM,MMV,AutPL
import numpy as np,json
from collections import Counter
V=MMV(3)
n=196884
idx=np.arange(n)
def action(g):
    def apply(a):return (V('V',a.astype(np.uint8))*g).as_bytes().astype(int)
    s=apply(np.ones(n))
    assert np.all(s!=0)
    p=sum((apply(idx//3**i%3)*s%3)*3**i for i in range(12))
    assert np.array_equal(np.sort(p),idx)
    x=np.random.default_rng(71).integers(3,size=n)
    assert np.array_equal(apply(x),s*x[p]%3)
    return p,s
t=json.load(open('twists.json'))['39_support']['(1, 1)']
gens=[action(MM(AutPL(c,g))) for g,c in t['generators']]
fixed=np.ones(n,bool)
for k in json.load(open('residual.json'))['K']:
    p,s=action(MM(AutPL(k,0)))
    assert np.array_equal(p,idx)
    fixed&=s==1
assert fixed.sum()==24852
from collections import defaultdict
short=[];coords={}
def analyze(lo,hi):
    todo=set(idx[lo:hi][fixed[lo:hi]])
    out=Counter();seeds=[]
    while todo:
        a=min(todo);q=[a];sign={a:1};ok=True
        for x in q:
            for p,s in gens:
                y=p[x];u=sign[x]*s[x]%3
                if y not in sign:q.append(y);sign[y]=u
                elif sign[y]!=u:ok=False
        assert sign.keys()<=todo
        todo.difference_update(q)
        out[len(q),ok]+=1
        if len(q)<192:
            coords[a]=q
            pos={x:i for i,x in enumerate(q)}
            short.append((int(a),np.array([[pos[p[x]] for x in q] for p,s in gens]),np.array([[s[x] for x in q] for p,s in gens])))
        if len(q)==192:
            assert ok
            seeds.append(int(a))
    return dict(hist={str(k):v for k,v in out.items()},invariants=sum(v for (_,ok),v in out.items() if ok),free=len(seeds),seeds=seeds)
r={name:analyze(a,b) for name,a,b in [('A',0,300),('BCTX',300,98580),('YZ',98580,n)]}
# Traverse the same quotient words on every signed orbit.
perms=[np.array(AutPL(c,g).perm) for g,c in t['generators']]
words=[(np.arange(24),-1,-1)];seen={tuple(words[0][0])}
for j,(p,_,_) in enumerate(words):
    for i,g in enumerate(perms):
        k=g[p]
        if tuple(k) not in seen:words.append((k,j,i));seen.add(tuple(k))
assert len(words)==192

import subprocess,tempfile,os
used=set(sum(json.load(open('packing.json'))['groups'],[]))
short=[x for x in short if x[0] not in used]
coord=np.array(sum([coords[x[0]] for x in short],[]))
assert len(coord)==7188 and len(set(coord))==7188
diag=np.flatnonzero(coord<24)
assert len(diag)==24
loc={tuple(p):i for i,(p,_,_) in enumerate(words)}
edges=np.array([[loc[tuple(g[w])] for g in perms] for w,_,_ in words])
# Encode a sparse signed permutation representation in the given order.
positions={x:i for i,x in enumerate(coord)}
P=np.array([[positions[y] for y in p[coord]] for p,s in gens])
S=np.array([3-2*s[coord] for p,s in gens])
def construct(seed):
    rng=np.random.default_rng(seed)
    R=rng.integers(-2,3,(24,len(coord)),dtype=np.int16)
    R[:,diag[-1]]-=R[:,diag].sum(axis=1).astype(np.int16)
    T=np.empty((192,24,len(coord)),dtype=np.int16);T[0]=R
    for j,(_,a,i) in enumerate(words[1:],1):
        T[j][:,P[i]]=T[a]*S[i]
    for i in range(len(gens)):
        for a in range(192):
            assert np.array_equal(T[edges[a,i]][:,P[i]],T[a]*S[i])
    assert not T[:,:,diag].sum(2).any()
    return T.reshape(-1,len(coord))
def rank(T):
    with tempfile.NamedTemporaryFile(mode='w') as f:
        for row in T%5:f.write(bytes(row.astype('uint8')+48).decode()+'\n')
        f.flush()
        gap='''f:=InputTextFile("%s");;
digits:="01234";; vals:=List([0..4],i->i*Z(5)^0);;
rows:=[];;
for j in [1..4608] do
 s:=Chomp(ReadLine(f));;
 v:=List(s,x->vals[Position(digits,x)]);;
 ConvertToVectorRep(v,5);;
 Add(rows,v);
od;
Print("RANK ",RankMatDestructive(rows),"\\n");QUIT;'''%f.name
        r=subprocess.run(['gap','-q','-b'],input=gap,text=True,capture_output=True,timeout=240)
        print(r.stdout[-240:],r.stderr[-320:],flush=True)
        return int(r.stdout.split('RANK ')[1].split()[0])
for seed in range(421,430):
    print(seed,flush=True)
    k=rank(construct(seed))
    if k==4608:break
assert k==4608
json.dump(dict(seed=seed,rank=k,prime=5,remaining=7187-k,excluded=sorted(used),word_tree=[(a,i) for _,a,i in words]),open('intertwiners.json','w'),indent=2)
