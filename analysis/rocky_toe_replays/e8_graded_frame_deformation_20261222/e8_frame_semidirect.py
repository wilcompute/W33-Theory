"""Actual E8 root-frame Inonu–Wigner graded contraction, chain ranks and gap scaling."""
import numpy as np,collections,itertools,json
from functools import lru_cache
from fractions import Fraction
from pathlib import Path
ns={}
exec(Path(__file__).with_name('e8_graded_contraction.py').read_text().split('B=modes(4);')[0],ns)
R,F,modes,bracket,add,A=ns['R'],ns['F'],ns['modes'],ns['bracket'],ns['add'],ns['A']
def grade(p):return sum(p[0])+31*p[1]
def m(p):return int(p[0] not in F)
M=modes(7);idx={p:i for i,p in enumerate(M)}
@lru_cache(None)
def states(w,lo=0):
    if w==0:return ((),)
    out=[]
    for i in range(lo,len(M)):
        a=grade(M[i])
        if a>w:break
        out.extend((i,)+p for p in states(w-a,i+1))
    return tuple(out)
def wt(p):
    r=[0]*8;n=0
    for i in p:
        a,k=M[i];n+=k
        for j,v in enumerate(a):r[j]+=v
    return tuple(r)+(n,)
@lru_cache(None)
def D(p):
    out=collections.defaultdict(int)
    for i,j in itertools.combinations(range(len(p)),2):
        u,v=M[p[i]],M[p[j]];z,c=bracket(u,v)
        if not c:continue
        k=idx[z]
        if k in p:continue
        exp=m(u)+m(v)-m(z);assert exp>=0
        a=p[:i]+p[i+1:j]+p[j+1:];sgn=(-1)**(i+j+sum(x<k for x in a))
        q=tuple(sorted(a+(k,)));out[(q,exp)]+=sgn*c
    return tuple((q,exp,c) for (q,exp),c in out.items() if c)
def rank(A):
    # exact rational elimination for low-weight root-resolved blocks.
    rows=[list(map(Fraction,row)) for row in A.tolist()]
    n=A.shape[1];r=0
    for j in range(n):
        p=next((i for i in range(r,len(rows)) if rows[i][j]),None)
        if p is None:continue
        rows[p],rows[r]=rows[r],rows[p];a=rows[r][j]
        for i in range(r+1,len(rows)):
            if rows[i][j]:
                b=rows[i][j]/a
                for k in range(j,n):rows[i][k]-=b*rows[r][k]
        r+=1
        if r==len(rows):break
    return r
records=[];nil=0;rankchecks=0;maxsize=0;samples=[]
for w in range(8):
    P=states(w);groups=collections.defaultdict(list)
    for p in P:groups[(wt(p),len(p))].append(p)
    DD={}
    for (k,l),ps in groups.items():
        target=groups.get((k,l-1),[]);ix={p:j for j,p in enumerate(target)}
        C=np.zeros((3,len(target),len(ps)),dtype=np.int64)
        for j,p in enumerate(ps):
            for q,e,c in D(p):C[e,ix[q],j]+=c
        DD[k,l]=C;maxsize=max(maxsize,C.shape[1],C.shape[2])
        # Exact polynomial nilpotence independently on state columns.
        for p in ps:
            c=collections.defaultdict(int)
            for q,e,a in D(p):
                for z,f,b in D(q):c[z,e+f]+=a*b
            assert all(v==0 for v in c.values());nil+=1
    rs={};count={0:[0,0],1:[0,0]}
    for kl,C in DD.items():
        rs[0,kl]=rank(C[0]);rs[1,kl]=rank(C.sum(0));rankchecks+=2
    lifting=[]
    for (k,l),P0 in groups.items():
        C=DD[k,l];B=DD.get((k,l+1),np.zeros((3,len(P0),0),dtype=np.int64))
        for t in (0,1):
            h=len(P0)-rs[t,(k,l)]-rs.get((t,(k,l+1)),0);assert h>=0;count[t][l%2]+=h
        # Each block's spectrum in supplied metric along contraction.
        h0=len(P0)-rs[0,(k,l)]-rs.get((0,(k,l+1)),0)
        h1=len(P0)-rs[1,(k,l)]-rs.get((1,(k,l+1)),0)
        assert h0>=h1
        if h0>h1:
            vals=[]
            for t in (0.1,0.03,0.01,0.003):
                a=C[0]+t*C[1]+t*t*C[2];b=B[0]+t*B[1]+t*t*B[2]
                e=np.linalg.eigvalsh(a.T@a+b@b.T)
                vals.append([t,[float(v) for v in e[h1:h0]]])
            lifting.append({'root_weight':k,'degree':l,'new_zero':h0-h1,'positive_splittings':vals})
    records.append({'W':w,'Fock_dim':len(P),'E8_even_odd':count[1],'semidirect_even_odd':count[0],'index':count[0][0]-count[0][1],'lifting_blocks':len(lifting)})
    assert count[0][0]-count[0][1]==count[1][0]-count[1][1]
    if lifting and len(samples)<3:samples.append({'W':w,'examples':lifting[:3]})
print(json.dumps({'max_block_dim':maxsize,'exact_polynomial_nilpotence_states':nil,'rational_rank_checks':rankchecks,'records':records,'examples':samples},indent=2))
