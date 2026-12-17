"""Hypercharge and normal modes of continuous A2+A1 flats."""
from pathlib import Path
from collections import Counter
from itertools import permutations,product
import json,numpy as np
import sympy as s
d=json.loads(Path(__file__).with_name('toe_20261217_phase_flats.json').read_text())
b=json.loads(Path(__file__).with_name('toe_20261217_cubic_oscillator.json').read_text())
L=b['lines']
A=np.array([[int(i in t) for i in range(27)] for t in L])
R=np.array([[int(i in g[:3])-int(i in g[3:]) for i in range(45)] for g in b['grids']])
def multiplets(flat):
    pool=[{j} for j in range(27)]
    for k in flat:
        for w in d['roots'][k]:
            i,j=divmod(w,27)
            x,y=[next(g for g in pool if a in g) for a in (i,j)]
            if x!=y:x.update(y);pool.remove(y)
    return sorted([sorted(t) for t in pool],key=lambda x:-len(x))
def phases(flat):
    rows=sorted(set(sum([d['grids'][k] for k in flat],[])))
    Z=np.vstack([A.T,R[rows]])
    N=np.linalg.svd(Z,full_matrices=False)[2][-3:].T
    f=np.rint(100000*R@N).astype(int)
    counts=Counter()
    for i,z in enumerate(f):
        if np.any(z):counts[tuple(z if z[np.flatnonzero(z)[0]]>0 else -z)]+=1
    F=np.array([z for z,v in counts.items() if v==12])
    assert F.shape==(3,3)
    for flips in product([-1,1],repeat=3):
        U=np.rint(30*N@np.linalg.inv(F*100000**-1)*np.array(flips)).astype(int)
        if np.any(Z@U) or np.any((R@U)%30):continue
        W=(R@U)//30
        if np.array_equal(U.T@U,900*np.eye(3,dtype=int)-180*np.ones((3,3),int)):break
    else:raise AssertionError()
    assert Counter(map(tuple,abs(W)))==Counter({(0,0,0):66,(1,0,0):12,(0,1,0):12,(0,0,1):12,(1,1,0):6,(1,0,1):6,(0,1,1):6})
    assert all(abs(sum(row))<=1 for row in W)
    # Every extra root demands an equality. Each equality alone adds one root pair.
    forced=[]
    for ids in d['grids']:
        B=W[ids]
        if not np.any(B):continue
        assert np.any(abs(B).sum(1)==2)
        if np.linalg.matrix_rank(B)==1:forced.append(tuple(abs(B[np.flatnonzero(abs(B).sum(1))[0]])))
    assert sorted(forced)==[(0,1,1),(1,0,1),(1,1,0)]
    return U

def projection(U,Y):
    # Each Q component has two candidate D,L contractions. Eliminate massive partners.
    s0=json_signs
    neutral=set(np.flatnonzero(Y==0))
    m={}
    for k,t in enumerate(L):
        if neutral.intersection(t):
            light=next(j for j in t if Y[j] in (2,-3))
            heavy=next(j for j in t if Y[j] in (-2,3))
            m[light]=(heavy,k,next(iter(neutral.intersection(t))))
    assert len(m)==10 and len(set(a for a,b,c in m.values()))==5
    gaps=[]
    for q in np.flatnonzero(Y==1):
        terms=[]
        for k,t in enumerate(L):
            if q not in t or not any(Y[i]==2 for i in t):continue
            other=[]
            for i in t:
                if i==q:continue
                j,= [v for v in m if v!=i and m[v][0]==m[i][0]]
                other.append((m[j][1],m[j][2],1 if i<j else -1))
            (a,r,h),(b,s,l)=other
            assert {r,s}==neutral
            terms.append((U[k]+U[a]+U[b],s0[k]*s0[a]*s0[b]*h*l))
        (x,u),(y,v)=terms
        assert u==-v
        gap=abs(x-y)
        assert sorted(gap)==[0,30,30]
        gaps.append(tuple(gap//30))
    assert len(set(gaps))==1
    return gaps[0]
raw=json.loads(Path(__file__).with_name('toe_20261216_cubic_memory.json').read_text())
json_signs=[v for t,v in zip(raw['blocks'],raw['signs']) if 27 in t]

def main():
    weights=np.array([[1,*t,*u,*v] for t,u,v in product(sorted(set(permutations([-4,2,2,-2]))),
              sorted(set(permutations([-3,-3,3]))),sorted(set(permutations([0,0,6]))))])
    charges=[]
    maps=[]
    diffs=[]
    for flat in d['sm']:
        m=multiplets(flat)
        assert list(map(len,m))==[6,3,3,3,3,2,2,2,1,1,1]
        ix=np.array([next(k for k,t in enumerate(m) if j in t) for j in range(27)])
        Y=weights[:,ix]
        V=Y[np.all(Y@A.T==0,axis=1)]
        assert np.all((V**3).sum(1)==0) and np.all((V**2).sum(1)==180)
        charges.append(V.tolist())
        U=phases(flat)
        maps.append(U.tolist())
        diffs.append([list(map(int,projection(U,y))) for y in V])
        assert len(set(map(tuple,diffs[-1])))==3
        assert all(np.linalg.matrix_rank(np.vstack([A,np.array([np.eye(27)[g[0]]-np.eye(27)[j] for g in m for j in g[1:]]),np.eye(27)[y==0]]))==26 for y in V)
    print(Counter(map(len,charges)),len({tuple(x) for v in charges for x in v}))
    return dict(charges=charges,phase_lifts_times_30=maps,gaps=diffs)
def compact(data):
    fields=[]
    for key,values in data.items():
        entries=',\n'.join(json.dumps(v,separators=(',',':')) for v in values)
        fields.append(json.dumps(key)+': [\n'+entries+'\n]')
    return '{\n'+',\n'.join(fields)+'\n}'

if __name__=='__main__':
    data=main()
    Path(__file__).with_suffix('.json').write_text(compact(data)+'\n')
