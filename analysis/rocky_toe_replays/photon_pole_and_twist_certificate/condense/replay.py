"""Replay branching through electric Fun(G/K) and its Fourier dual."""
import numpy as np
from collections import Counter
from character_tools import group,table,maplabels

F,G=group(True),group(False)
FT,GT=table(F),table(G)
E,index,M,I,one,*_=F
K=sorted(j for j,(a,p) in enumerate(E) if a==0)
J={g:i for i,g in enumerate(K)}
Kgr=([E[g] for g in K],None,[[J[M[g][h]] for h in K] for g in K],[J[I[g]] for g in K],J[one])
KT=table(Kgr)
assert sum(len(x[3]) for x in KT)==21
mp=dict(maplabels(F,G,FT,GT))
rd=[(i,j,len(C)*int(ds[j])) for i,(C,_,_,chars,_,ds) in enumerate(KT) for j in range(len(chars))]
dims2=np.array([d for _,_,d in rd])
pd=[(i,j,len(C)*int(ds[j])) for i,(C,_,_,chars,_,ds) in enumerate(FT) for j in range(len(chars))]
B=[]
for i,j,_ in pd:
    C,H,ci,chars,co,ds=FT[i]
    row=[]
    for u,v,_ in rd:
        c,h,idx,ch,cc,dims=KT[u]
        g=K[c[0]]
        if g not in co:
            row.append(0); continue
        t=co[g]
        restricted=np.array([chars[j,ci[M[M[I[t]][K[x]]][t]]] for x in h])
        child=np.array([ch[v,idx[x]] for x in h])
        a=np.vdot(child,restricted)/len(h)
        r=int(round(a.real))
        assert abs(r-a)<1e-8 and r>=0
        row.append(r)
    B.append(row)
B=np.array(B)
dims1=np.array([d for _,_,d in pd])
assert np.array_equal(dims1@B,8*dims2)
vac=next(k for k,(i,j,d) in enumerate(rd) if KT[i][0][0]==J[one] and d==1 and
         np.allclose(KT[i][3][j],1))
condensate=[(i,j,d) for k,(i,j,d) in enumerate(pd) if B[k,vac]]
assert sorted(d for _,_,d in condensate)==[1,1,6]
for i,j,d in condensate:
    ii,jj=mp[i,j]
    C=GT[ii][0]
    assert len(C)==d and all(G[0][g][1]==tuple(range(4)) for g in C)
    assert np.allclose(GT[ii][3][jj],1)
print("parents, residual labels, nonzero branches:",len(pd),len(rd),int(np.count_nonzero(B)))
print("restriction counts by number of summands:",sorted(Counter(B.sum(axis=1)).items()))
print("largest branching multiplicity:",B.max())
print("electric-to-magnetic vacuum constituents:",[(x,mp[x[0],x[1]]) for x in condensate])
print("residual labels (class, irrep, dimension):",rd)
for k,(i,j,d) in enumerate(pd):
    print((i,j),mp[i,j],d,[(rd[v][:2],int(B[k,v])) for v in np.flatnonzero(B[k])])
