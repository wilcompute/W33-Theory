"""Actual tetracode boundary, standard boundary, and dual cocycle."""
from itertools import product
import numpy as np
from character_tools import group,table,maplabels

F,G=group(True),group(False)
E,index,M,I,one,act,canon,A=F
P=list(dict.fromkeys(p for a,p in E))
idp=P[0]
T={tuple(q%3 for q in (j,k,k+j,k+2*j)) for j,k in product(range(3),repeat=2)}
def image(p,a):
    return {tuple(((-1)**((a>>i)&1))*x[p.index(i)]%3 for i in range(4)) for x in T}
c={}
for p in P:
    hit=[a for a in A if image(p,a)==T]
    assert len(hit)==1
    c[p]=hit[0]
def pp(p,q): return tuple(p[i] for i in q)
assert all(c[pp(p,q)]==c[p]^canon(act(p,c[q])) for p in P for q in P)
assert not any(all(c[p]==a^canon(act(p,a)) for p in P) for a in A)
FT,GT=table(F),table(G)
mp=dict(maplabels(F,G,FT,GT))
parents=[(i,j,len(C)*int(dd[j])) for i,(C,_,_,ch,_,dd) in enumerate(FT) for j in range(len(ch))]

def branch(section):
    K=[index[section[p],p] for p in P]
    J={g:i for i,g in enumerate(K)}
    Kgr=([E[g] for g in K],None,[[J[M[g][h]] for h in K] for g in K],[J[I[g]] for g in K],J[one])
    KT=table(Kgr)
    children=[(i,j,len(C)*int(dd[j])) for i,(C,_,_,ch,_,dd) in enumerate(KT) for j in range(len(ch))]
    vac=next(k for k,(i,j,d) in enumerate(children) if KT[i][0][0]==J[one] and d==1 and np.allclose(KT[i][3][j],1))
    R=[]
    for i,j,_ in parents:
        _,_,ci,chars,co,_=FT[i]
        row=[]
        for u,v,_ in children:
            C,h,idx,ch,_,_=KT[u]; g=K[C[0]]
            if g not in co: row.append(0); continue
            t=co[g]
            rr=np.array([chars[j,ci[M[M[I[t]][K[x]]][t]]] for x in h])
            z=np.vdot([ch[v,idx[x]] for x in h],rr)/len(h)
            r=int(round(z.real))
            assert abs(z-r)<1e-8 and r>=0
            row.append(r)
        R.append(row)
    R=np.array(R)
    assert np.array_equal(np.array([d for _,_,d in parents])@R,8*np.array([d for _,_,d in children]))
    return R,vac
S,sv=branch(dict.fromkeys(P,0))
R,rv=branch(c)
assert sv==rv
print('branches',np.count_nonzero(S),np.count_nonzero(R),'changed parent rows',sum(np.any(S!=R,axis=1)))
dS=[i for i in range(len(parents)) if S[i,sv]]
dR=[i for i in range(len(parents)) if R[i,rv]]
print('common vacuum parents',[parents[i] for i in set(dS)&set(dR)])
for name,ls in [('standard',dS),('tetracode',dR)]:
    for i in ls:
        f,j,d=parents[i]; u,v=mp[f,j]
        C,_,ci,ch,_,_=GT[u]
        mu,p=G[0][C[0]]
        assert p==idp
        do=[abs(ch[v,ci[g]]-(-1)**((mu&c[G[0][g][1]]).bit_count()%2 if name=='tetracode' else 0))
            for g in ci]
        assert max(do)<1e-8
        print(name,'parent',parents[i],'dual',u,v,'flux',mu,'class size',len(C))

# Exact cocycle identity for the induced dual phase tensorator.
ge,gi,gm,gI,go,gact,_,_=G
B=np.array([[(c[p]&gact(p,nu)).bit_count()%2 for nu,q in ge] for mu,p in ge],dtype=np.int8)
M2=np.asarray(gm)
cols=np.arange(len(ge))
for i,j in product(cols,repeat=2):
    assert np.all((B[i,j]^B[M2[i,j],:])==(B[j,:]^B[i,M2[j,:]]))
# For the all-ones magnetic flux and an adjacent transposition, the two
# commuting elements have phase ratio -1. Coboundaries have ratio +1.
mu=gi[15,idp]; k=gi[0,(1,0,2,3)]
assert gm[mu][k]==gm[k][mu] and (B[mu,k]^B[k,mu])==1
print('dual tensorator: all 192^3 identities; nontrivial commuting phase witness')
# Same physical torus holonomy labels; different Higgs penalties.
seen=set(); reps=[]
for i,j in product(range(len(E)),repeat=2):
    if M[i][j]!=M[j][i] or (i,j) in seen: continue
    reps.append((i,j))
    seen.update((M[M[h][i]][I[h]],M[M[h][j]][I[h]]) for h in range(len(E)))
assert len(reps)==146
def fixed(g,c):
    a,k=E[g]
    return {x for x in A if a^c[k]^canon(act(k,x))==x}
def pen(pair,c):
    f,h=(fixed(i,c) for i in pair)
    return 0 if f&h else 1 if f|h else 2
zero=dict.fromkeys(P,0)
C=np.zeros((3,3),int)
for ij in reps: C[pen(ij,zero),pen(ij,c)]+=1
assert list(C.sum(axis=0))==list(C.sum(axis=1))==[21,55,70]
assert pen((index[0,(1,0,2,3)],one),zero)==0
assert pen((index[0,(1,0,2,3)],one),c)==1
print('confinement joint histogram rows standard columns tetracode',C.tolist())
# Explicit relabeling by the crossed-translation automorphism reconciles rows.
tc=[index[a^c[k],k] for a,k in E]
parent_index={(i,j):r for r,(i,j,_) in enumerate(parents)}
class_index={g:i for i,(C,*_) in enumerate(FT) for g in C}
rng=[]
for row,(i,j,d) in enumerate(parents):
    C,H,ci,ch,co,_=FT[i]
    g=tc[C[0]]; k=class_index[g]
    D,K,ki,kh,kco,_=FT[k]
    t=kco[g]
    values=np.array([ch[j,ci[tc[M[M[t][h]][I[t]]]]] for h in K])
    tests=np.array([[z[ki[h]] for h in K] for z in kh])
    coef=tests.conj()@values/len(K)
    l=int(np.argmax(coef.real))
    assert np.max(abs(coef-np.eye(len(coef))[l]))<1e-8
    im=parent_index[k,l]
    assert np.array_equal(S[row],R[im])
    rng.append(im)
assert len(set(rng))==146
print('all 146 branching rows verified under the crossed-translation automorphism')
