from itertools import product
from collections import Counter

S=[[int(i//3==j) for i in range(9)] for j in range(3)]+[[i%3 for i in range(9)]]
l=[(i//3)*(i%3)%3 for i in range(9)]
Z=[0]*9
X=[v+Z for v in S]+[Z+v for v in S]+[l+l]
G=[v+Z for v in S]+[Z+v for v in S]+[l+[(-x)%3 for x in l]]
dot=lambda u,v:sum(a*b for a,b in zip(u,v))%3
assert all(dot(x,z)==0 for x in X for z in G)
def rref(rows):
    rows=[r.copy() for r in rows]; piv=[]
    for j in range(len(rows[0])):
        idx=next((i for i in range(len(piv),len(rows)) if rows[i][j]),None)
        if idx is None: continue
        k=len(piv); rows[k],rows[idx]=rows[idx],rows[k]
        rows[k]=[(x*rows[k][j])%3 for x in rows[k]]
        for i in range(len(rows)):
            if i!=k: rows[i]=[(a-rows[i][j]*b)%3 for a,b in zip(rows[i],rows[k])]
        piv.append(j)
    return rows,piv
A,piv=rref(X)
assert len(piv)==len(rref(G)[1])==9
prog=[]; checks=[]; q=18
def gate(stage,op,i,j=-1,k=1): prog.append((stage,op,i,j,k))
for j in range(18): gate('raw','prep',j)
for j in piv: gate('raw','F',j)
for i,r in zip(piv,A):
    for j,k in enumerate(r):
        if k and j!=i: gate('raw','SUM',i,j,k)
for typ,rows in [('X',X),('Z',G)]:
    for row in rows:
        support=[(i,k) for i,k in enumerate(row) if k]
        m=len(support); cats=list(range(q,q+m)); q+=m
        flags=list(range(q,q+m-1)); q+=m-1
        for i in cats: gate('cat','prep',i)
        gate('cat','F',cats[0])
        for i in cats[1:]: gate('cat','SUM',cats[0],i)
        for i,j,v in zip(cats,cats[1:],flags):
            gate('flag','prep',v)
            gate('flag','SUM',i,v)
            gate('flag','SUM',j,v,2)
            gate('flag','M',v)
        for c,(i,k) in zip(cats,support):
            gate('touch','SUM' if typ=='X' else 'CP',c,i,k)
        for i in cats:
            gate('readout','Fi',i)
            gate('readout','M',i)
        checks.append((cats,flags))

def syndrome(x,z):
    # Minus signs in commutator convention are immaterial for coset comparisons.
    return tuple(dot(z,a) for a in X)+tuple(dot(x,a) for a in G)
single=set()
for i in range(18):
    for a,b in product(range(3),repeat=2):
        x=[0]*18; z=[0]*18
        x[i]=a;z[i]=b
        single.add(syndrome(x,z))
assert len(single)==145
zero=(0,)*18
cnt=Counter(); faults=Counter()
for n,(stage,op,i,j,k) in enumerate(prog):
    wires=[i] if j<0 else [i,j]
    es=list(product(range(3),repeat=2*len(wires)))[1:]
    if op=='M': es=[(1,0),(2,0)]
    for e in es:
        x=[0]*q;z=[0]*q
        for p,w in enumerate(wires): x[w],z[w]=e[2*p:2*p+2]
        for _,o,a,b,c in prog[n+1:]:
            if o=='SUM':
                x[b]=(x[b]+c*x[a])%3;z[a]=(z[a]-c*z[b])%3
            elif o=='CP':
                z[a]=(z[a]+c*x[b])%3;z[b]=(z[b]+c*x[a])%3
            elif o=='F': x[a],z[a]=(-z[a])%3,x[a]
            elif o=='Fi': x[a],z[a]=z[a],(-x[a])%3
        valid=all(not any(x[v] for v in flags) and sum(x[c] for c in cats)%3==0
                  for cats,flags in checks)
        syn=syndrome(x,z)
        outcome='reject' if not valid else 'exact' if syn==zero else 'single' if syn in single else 'violate'
        cnt[stage,outcome]+=1
        faults[stage]+=1
assert sum(cnt[s,'violate'] for s in faults)==0 and cnt['raw','single']==0 and cnt['cat','single']==0
print('data qutrits, total including fresh ancillas, locations, faults:',18,q,len(prog),sum(faults.values()))
for s in sorted(faults): print(s,faults[s],*(cnt[s,t] for t in ('reject','exact','single','violate')))
print('total',*(sum(cnt[s,t] for s in faults) for t in ('reject','exact','single','violate')))

# Sharp scoped two-fault witness: final check measures Z factors and any
# data-only Z after each of these two touches commutes with all remaining gates.
w=(4,13)
assert all(any(stage=='touch' and op=='CP' and j==g
               for stage,op,i,j,k in prog[-24:]) for g in w)
x=[0]*18;z=[0]*18
for g in w: z[g]=1
assert syndrome(x,z) not in single
print('Two accepted data-Z faults outside any weight-one coset:',w)

