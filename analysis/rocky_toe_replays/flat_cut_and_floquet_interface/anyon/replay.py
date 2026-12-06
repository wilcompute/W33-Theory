from itertools import permutations,product
from collections import Counter
import numpy as np

def group(quotient):
    P=list(permutations(range(4)))
    A=[a for a in range(16) if (a<8 if quotient else not a.bit_count()%2)]
    def act(p,a): return sum(((a>>j)&1)<<p[j] for j in range(4))
    def canon(a): return a^15 if quotient and a>=8 else a
    E=[(a,p) for p in P for a in A]
    index={g:i for i,g in enumerate(E)}
    one=index[0,P[0]]
    M=[[index[canon(a^act(p,b)),tuple(p[i] for i in q)] for b,q in E] for a,p in E]
    I=[row.index(one) for row in M]
    return E,index,M,I,one,act,canon,A

def classes(M,I,H):
    todo=set(H); out=[]
    while todo:
        a=min(todo); c={M[M[h][a]][I[h]] for h in H}
        todo-=c; out.append(sorted(c))
    return out

def table(gr):
    E,_,M,I,one,*_=gr
    out=[]
    for C in classes(M,I,list(range(len(E)))):
        g=C[0]
        H=[h for h in range(len(E)) if M[h][g]==M[g][h]]
        cs=classes(M,I,H)
        index={x:i for i,S in enumerate(cs) for x in S}
        sizes=np.array(list(map(len,cs)))
        mats=[]
        n=len(cs)
        for K in cs:
            X=np.zeros((n,n))
            for i,S in enumerate(cs):
                for x in K:
                    for y in S: X[index[M[x][y]],i]+=1
            mats.append(X/np.sqrt(sizes[:,None]*sizes[None,:]))
        rng=np.random.default_rng(6211+len(H))
        Q=np.zeros((n,n),complex)
        for X in mats:
            Q+=rng.normal()*(X+X.T)/2+rng.normal()*(X-X.T)/(2j)
        evals,V=np.linalg.eigh(Q)
        assert n==1 or np.min(np.diff(evals))>1e-6
        diag=[]
        for X in mats:
            Y=V.conj().T@X@V
            assert np.max(np.abs(Y-np.diag(Y.diagonal())))<1e-8
            diag.append(Y.diagonal())
        ev=np.array(diag)
        dims=np.rint(np.sqrt(len(H)/np.sum(abs(ev)**2/sizes[:,None],axis=0))).astype(int)
        chars=(ev*dims[None,:]/sizes[:,None]).T
        assert np.max(np.abs((chars*sizes[None,:])@chars.conj().T/len(H)-np.eye(n)))<1e-7
        conj={M[M[h][g]][I[h]]:h for h in range(len(E))}
        assert set(conj)==set(C)
        out.append((C,H,index,chars,conj,dims))
    return out

def maplabels(F,G,FT,GT):
    E,index,M,I,one,act,canon,A=F
    E2,_,_,_,one2,*_=G
    seen=set(); rows=[]
    for i,(C,H,ci,chars,conj,ds) in enumerate(FT):
        fibers={}
        for x in C:
            a,k=E[x]; fibers.setdefault(k,[]).append((a,conj[x]))
        for j,oldchar in enumerate(chars):
            choices=[]
            for ii,(C2,H2,ci2,chars2,conj2,ds2) in enumerate(GT):
                kchi,k=E2[C2[0]]
                if k not in fibers: continue
                ik=tuple(k.index(l) for l in range(4))
                chi=act(ik,kchi)
                def val(hp):
                    mu,l=E2[hp]
                    ans=0j
                    for a,t in fibers[k]:
                        la=act(l,a)
                        for b in A:
                            if canon(la^b^act(k,b))!=a: continue
                            h=index[b,l]
                            ht=M[M[I[t]][h]][t]
                            ans+=(-1)**(((chi&b).bit_count()+(mu&la).bit_count())%2)*oldchar[ci[ht]]
                    return ans/len(A)
                d=val(one2)
                assert abs(d-d.real.round())<1e-7 and d.real>-1e-7
                if abs(d)<1e-7: continue
                values=np.array([val(h) for h in H2])
                candidate=np.array([[ch[ci2[h]] for h in H2] for ch in chars2])
                coef=candidate.conj()@values/len(H2)
                jj=int(np.argmax(coef.real))
                assert np.max(np.abs(coef-np.eye(len(coef))[jj]))<1e-7
                assert ds[j]*len(C)==ds2[jj]*len(C2)
                assert abs(oldchar[ci[C[0]]]/ds[j]-chars2[jj,ci2[C2[0]]]/ds2[jj])<1e-7
                choices.append((ii,jj))
            assert len(choices)==1
            dest=choices[0]
            assert dest not in seen
            seen.add(dest); rows.append(((i,j),dest))
    return rows

if __name__=='__main__':
    F,G=group(True),group(False); FT,GT=table(F),table(G)
    rows=maplabels(F,G,FT,GT)
    rev=maplabels(G,F,GT,FT)
    assert len(rows)==len(rev)==146 and dict((y,x) for x,y in rev)==dict(rows)
    print('146 forward and 146 reverse simple labels; inverse, dimension and twists verified.')
    def kind(gr,T,lab):
        E=gr[0]; i,j=lab
        a,p=E[T[i][0][0]]
        return (p==tuple(range(4)),a==0)
    kinds=Counter((kind(F,FT,x),kind(G,GT,y)) for x,y in rows)
    print(sorted(kinds.items()))
    for x,y in rows: print(*x,*y)
