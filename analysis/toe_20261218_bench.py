"""Simple Wilson loops, binary observability and sign frustration."""
from toe_20261218_spin_cover import M,edges,np,json,Path
from collections import Counter
L={}
for i,j,p in edges:
    if i<j:
        L[i,j]=M[tuple(p)]
        L[j,i]=L[i,j].conj().T
index={e:k for k,e in enumerate(sorted(e for e in L if e[0]<e[1]))}
def loops(path,n):
    i=path[-1]
    if len(path)==n:
        if path[1]<i and (i,path[0]) in L:yield path
        return
    for j in range(path[0]+1,27):
        if (i,j) in L and j not in path:yield from loops(path+[j],n)
from toe_20261218_triality import mesh,drive,U,Y
from itertools import combinations
def holonomy(p):
    A=np.eye(4)
    for i,j in zip(p,p[1:]+p[:1]):A=L[i,j]@A
    return A
def bits(p):
    return sum(1<<index[min(i,j),max(i,j)] for i,j in zip(p,p[1:]+p[:1]))
def add(B,x,y):
    while x:
        k=x.bit_length()-1
        if k not in B:
            B[k]=x,y
            return True
        a,b=B[k];x^=a;y^=b
    assert not y
    return False
def parity(x):return x.bit_count()%2
def solve(B):
    z=0
    for k,(x,y) in sorted(B.items()):z|=(parity(z&x)^y)<<k
    return z
all4=[p for i in range(27) for p in loops([i],4) if abs(np.trace(holonomy(p)))>.5]
all4.sort(key=lambda p:-round(abs(np.trace(holonomy(p)))))
basis={};panel=[]
for p in all4:
    if add(basis,bits(p),0):panel.append(p)
assert len(panel)==189
p=next(p for i in range(27) for p in loops([i],5) if abs(np.trace(holonomy(p)))>.5)
assert add(basis,bits(p),0)
panel.append(p)
# Map gauge-invariant Windows signs to the present spin lift.
w=json.loads(Path(__file__).with_name('toe_20261218_descent.json').read_text())
W={}
canon=sorted(all4,key=lambda p:(sorted(p),[(0,1,2,3),(0,1,3,2),(0,2,1,3)].index(tuple(sorted(p).index(i) for i in p))))
for p,y in zip(canon,w['signed_squares'],strict=True):
    add(W,bits(p),int(np.trace(holonomy(p)).real*y<0))
z=solve(W)
assert sum(-min(0,round(np.trace(holonomy(p)).real)*(-1)**parity(bits(p)&z)) for p in all4)==w['loss']
# 4 channels in each arm. Uniform random basis probe, phase 0 and pi.
rng=np.random.default_rng(381)
V=.85
N=2048
records=[]
decoded={}
for p in panel:
    t=np.trace(holonomy(p)).real/4
    sign=(-1)**parity(z&bits(p))
    q=(1+V*t*sign)/2
    n0,npi=rng.binomial(N,[q,1-q])
    add(decoded,bits(p),int((n0-npi)*t<0))
    records.append([p,round(t,7),int(n0),int(npi)])
recovered=solve(decoded)
assert all(parity(bits(p)&(z^recovered))==0 for p in all4+panel)
# independent nulls and redundant checks
checks=[next(loops([0],3))]+[p for p in all4 if p not in panel][:10]
assert abs(np.trace(holonomy(checks[0])))<1e-8
def export():
    programs={}
    for i,j in index:programs[f'{i}-{j}']=mesh(L[i,j])
    return programs
if __name__=='__main__':
    import sys
    if '--export' in sys.argv:
        Path('spin_mesh.json').write_text(json.dumps(export()))
    i,j=0,1
    Q=drive(i,j)
    F=np.column_stack([U[i],(Q@U[i]-U[i]/np.sqrt(3))/np.sqrt(2/3)])
    assert np.allclose(F.conj().T@F,np.eye(4))
    out=dict(simulation=True,visibility=V,per_phase=N,union_bound=190*np.exp(-N*(V/4)**2),panel=records,checks=checks,cz=[mesh(F),mesh(Q),mesh(F.conj().T)])
    print(len(export()),out['union_bound'])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
