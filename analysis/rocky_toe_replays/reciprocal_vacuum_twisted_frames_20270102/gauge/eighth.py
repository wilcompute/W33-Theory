"""First geometry-dependent diagonal order, exact independent cluster coefficients."""
from cluster import qcost,energy_series,native_graph,squares,finite_graph
from itertools import product,combinations
from math import comb
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
from collections import Counter
import numpy as np,json

def forest_energy(edges,bits,order=8):
    # Allows degenerate neutral cycle: for alternating four-cycle use exact
    # Bloch wave operator; all-flipped complement symmetry makes it Hermitian.
    costs={s:qcost(edges,bits,s)for s in range(1<<len(edges))}
    P=[s for s,c in costs.items()if c==0];Q=[s for s,c in costs.items()if c is not None and c]
    if len(P)==1:return energy_series(edges,bits,order)
    assert len(P)==2 and len(edges)==4
    assert P==[0,15]
    A=lambda left,right:np.array([[F(int((x^y).bit_count()==1))for y in right]for x in left],dtype=object)
    apq=A(P,Q);aqp=A(Q,P);aqq=A(Q,Q);r=np.array([1/F(costs[q])for q in Q],dtype=object)
    X={1:r[:,None]*aqp};B=[F(0),F(0),F((-apq@X[1])[0,0])]
    for n in range(2,order):
        v=aqq@X[n-1]
        for i in range(1,n-1):v-=X[i]@(apq@X[n-1-i])
        X[n]=r[:,None]*v;M=-apq@X[n];assert M[0,0]==M[1,1] and M[0,1]==M[1,0]
        B.append(F(M[0,0]))
    return B

def coeff(edges,bits,j=8):
    return coeff_cached(tuple(edges),tuple(bits),j)

@lru_cache(None)
def coeff_cached(edges,bits,j=8):
    # exact monomial support all edges inclusion-exclusion; for 4 edges, t_e² each edge at order8.
    n=len(edges);r=F(0)
    for m in range(1,1<<n):
        ix=[i for i in range(n)if m>>i&1]
        r+=(-1)**(n-len(ix))*forest_energy([edges[i]for i in ix],[bits[i]for i in ix],j)[j]
    return r

PATH=[(0,1),(2,1),(2,3),(4,3)]
CYCLE=[(0,1),(2,1),(2,3),(0,3)]

def rotations(b):return [b[i:]+b[:i]for i in range(len(b))]

def class_id(b):return min(tuple(x)for x in rotations(b)+rotations(b[::-1]))

def regular_constant(d,k,V):
    E=d*V//2;occ=k*V//2
    result=E*coeff([(0,1)],[0])
    for m in (2,3,4):
        for r in range(m+1):
            count=V*comb(k,r)*comb(d-k,m-r)
            if count:result+=count*coeff([(0,i+1)for i in range(m)],[1]*r+[0]*(m-r))
    for n in (3,4):
        edges=[(i,i+1)if i%2==0 else (i+1,i)for i in range(n)]
        for b in product(range(2),repeat=n):
            count=occ if b[0]else E-occ
            for prev,next in zip(b,b[1:]):count*=((k-prev)if next else (d-k-(1-prev)))
            if count:result+=count*coeff(edges,b)
    T=[(0,1),(0,2),(0,3),(4,1)]
    for e in (0,1):
        count0=2*(occ if e else E-occ);p=k-e;q=d-1-p
        for r in (0,1,2):
            count1=comb(p,r)*comb(q,2-r)
            for z in (0,1):
                count=count0*count1*(p if z else q)
                if count:result+=count*coeff(T,[e]+[1]*r+[0]*(2-r)+[z])
    return result

def native_controls(result):
    rng=np.random.default_rng(8115);rows=[]
    for L in (3,4,5,6):
        sites,edges=native_graph((L,)*3);N=len(sites);V=2*N;cyc=squares(edges,V)
        for case in range(5):
            choices=set(rng.choice(7,size=3,replace=False)) if case else {1,2,3}
            bits=[int(i%7 in choices)for i in range(len(edges))]
            changed=0
            if case:
                for j in rng.integers(0,len(cyc),size=10000):
                    l=cyc[j]
                    if [bits[i]for i in l] in ([0,1,0,1],[1,0,1,0]):
                        for i in l:bits[i]^=1
                        changed+=1
            count=Counter(''.join(map(str,class_id(tuple(bits[i]for i in l))))for l in cyc)
            square=sum(z*F(result[w]['square_correction'])for w,z in count.items())
            e8=regular_constant(7,3,V)+square
            rows.append(dict(L=L,case=case,square_counts=dict(count),updates=changed,square_correction_per_cell=str(square/N),diagonal_per_cell=str(e8/N)))
    assert len({row['diagonal_per_cell'] for row in rows if row['L']==6})>1
    return rows

def frozen_profiles(result):
    rng=np.random.default_rng(523);rows=[]
    for L in (6,8,10,12):
        sites,ed=native_graph((L,)*3);N=len(sites);cy=squares(ed,2*N)
        profiles=[('uniform',[[1]*L]*3),('block',[[1]*(L//2)+[-1]*(L//2)]*3),('checker',[[1,-1]*(L//2)]*3)]
        profiles += [('random'+str(i),[list(map(int,rng.permutation([1]*(L//2)+[-1]*(L//2))))for j in range(3)])for i in range(5)]
        for label,s in profiles:
            bits=[0 if i==0 else int(s[(i-1)%3][x[i%3]]==(1 if i<=3 else -1))for x in sites for i in range(7)]
            c=Counter(''.join(map(str,class_id(tuple(bits[i]for i in l))))for l in cy)
            T=sum(sum(a!=b for a,b in zip(sx,sx[1:]+sx[:1]))for sx in s)
            predicted={'0001':3*N+N*T//L,'0111':N*T//L,'0011':6*N-2*N*T//L}
            assert c==Counter({w:q for w,q in predicted.items()if q})
            z=sum(q*F(result[w]['square_correction'])for w,q in c.items())
            val=(regular_constant(7,3,2*N)+z)/N
            assert val==F(-1175,16)-F(19*T,64*L)
            rows.append(dict(L=L,profile=label,transition_count=T,squares=dict(c),diagonal_per_cell=str(val)))
    return rows

def direct_modular(result):
    graphs=[('K22',list(product(range(2),range(2,4))),1,4),('K33',list(product(range(3),range(3,6))),1,6),('cube',[(u,u^(1<<i))for u in range(8)if u.bit_count()%2==0 for i in range(3)],1,8),('K44',list(product(range(4),range(4,8))),3,8)]
    rows=[]
    for name,edges,k,V in graphs:
        states,A,P,Q,cost=finite_graph(edges,k,V);cyc=squares(edges,V)
        aqp=A[Q,:][:,P].toarray();aqq=A[Q,:][:,Q];apq=aqp.T
        v0=regular_constant(2*len(edges)//V,k,V)
        exp=[]
        for n in P:
            bits=states[n];sq=sum(F(result[''.join(map(str,class_id(tuple(bits>>i&1 for i in l))))]['square_correction'])for l in cyc)
            exp.append(v0+sq)
        for mod in (10007,10009):
            inv=np.array([pow(int(c),-1,mod)for c in cost],np.int64)
            X={1:(inv[:,None]*aqp)%mod}
            for j in range(2,8):
                v=(aqq@X[j-1])%mod
                for a in range(1,j-1):v=(v-X[a]@((apq@X[j-1-a])%mod))%mod
                X[j]=(inv[:,None]*v)%mod
            B8=(-apq@X[7])%mod
            predicted=[(q.numerator*pow(q.denominator,-1,mod))%mod for q in exp]
            assert np.array_equal(np.diag(B8),predicted),(name,mod,np.diag(B8),predicted,exp,v0)
        rows.append(dict(graph=name,neutral=len(P),regular_tree_constant=str(v0),diagonal_values=dict(Counter(map(str,exp)))))
    return rows

def main():
    result={}
    for b in product(range(2),repeat=4):
        c=coeff(CYCLE,b);p=sum(coeff(PATH,x)for x in rotations(b));delta=c-p
        cid=''.join(map(str,class_id(b)))
        row=dict(cycle=str(c),path_replacement=str(p),square_correction=str(delta))
        if cid in result:assert result[cid]==row
        result[cid]=row
    obj=dict(classes=result,native_regular_constant_per_cell=str(regular_constant(7,3,2)),native=native_controls(result),frozen_profiles=frozen_profiles(result),finite=direct_modular(result),scope='Exact diagonal eighth-order connected square correction after removing four closed nonbacktracking path embeddings; other regular/count tree terms are scalar.')
    print(result);print('regular E8 constant per cell',obj['native_regular_constant_per_cell']);print('native L6',obj['native'][-5:]);print('direct modular',obj['finite'])
    Path(__file__).with_suffix('.json').write_text(json.dumps(obj,indent=2)+'\n')
if __name__=='__main__':main()
