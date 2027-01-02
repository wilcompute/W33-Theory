"""Exact neutral diagonal cluster energy and fourth-order Wilson dynamics.

Only charge penalty Delta=1 and real uniform link toggles. A physical
configuration fixes all untouched links; a set of <=3 active links is a
forest in a simple bipartite graph. Its unique neutral state gives exact
multivariate diagonal coefficients by inclusion-exclusion. No large-volume
spectral assumption.
"""
from itertools import combinations,product
from fractions import Fraction as F
from math import comb
from collections import Counter, defaultdict
from pathlib import Path
import json, numpy as np
from scipy.sparse import coo_matrix,csr_matrix,diags

def qcost(edges,bits,mask):
    q=defaultdict(int)
    for i,(a,b) in enumerate(edges):
        if mask>>i&1:
            sign=1-2*bits[i];q[a]+=sign;q[b]-=sign
    return None if any(abs(a)>1 for a in q.values()) else sum(a*a for a in q.values())

def energy_series(edges,bits,order=8):
    """Exact normalized Rayleigh series for a forest with only one neutral state."""
    n=len(edges); costs={s:qcost(edges,bits,s) for s in range(1<<n)}
    costs={s:c for s,c in costs.items() if c is not None}
    assert costs[0]==0 and all(c>0 for s,c in costs.items() if s)
    adj={s:[s^(1<<i) for i in range(n) if s^(1<<i) in costs] for s in costs}
    # V=-adj. x_0=e_0, x_j(0)=0, E_n=<0|V|x_(n-1)>.
    x=[{s:F(s==0) for s in costs}]; e=[F(0)]
    for j in range(1,order+1):
        e.append(-sum(x[j-1][s] for s in adj[0]))
        new={0:F(0)}
        for s,c in costs.items():
            if s:new[s]=(sum(x[j-1][y] for y in adj[s])+sum(e[k]*x[j-k][s] for k in range(1,j)))/c
        x.append(new)
    return e

def cluster(edges,bits):
    n=len(edges); out=[F(0)]*7
    for mask in range(1<<n):
        ix=[i for i in range(n) if mask>>i&1]
        E=energy_series([edges[i] for i in ix],[bits[i] for i in ix],6) if ix else [0]*7
        for j,v in enumerate(E):out[j]+=(-1)**(n-len(ix))*v
    assert all(not out[j] for j in range(2*n))
    return out[2*n:]

def combinations_by_shape():
    out={}
    shapes={'edge':[(0,1)],'adjacent':[(0,1),(0,2)],'star':[(0,1),(0,2),(0,3)],'path':[(0,1),(2,1),(2,3)]}
    for name,ed in shapes.items():
        out[name]={''.join(map(str,b)): [str(x)for x in cluster(ed,b)] for b in product(range(2),repeat=len(ed))}
    return out

def predicted(deg,k,nv):
    """Uniform regular bipartite Gauss count, no parallel edges."""
    E=deg*nv//2; occ=k*nv//2
    order2=F(-E,2);order4=F(E,8);order6=F(-E,16)
    adj=[[(0,1),(0,2)],[(0,1),(2,1)]]
    for r in range(3):
        bits=[1]*r+[0]*(2-r);count=nv*comb(k,r)*comb(deg-k,2-r)
        c=cluster(adj[0],bits);order4+=count*c[0];order6+=count*c[2]
    star=[(0,1),(0,2),(0,3)]
    for r in range(4):
        count=nv*comb(k,r)*comb(deg-k,3-r)
        if count:order6+=count*cluster(star,[1]*r+[0]*(3-r))[0]
    path=[(0,1),(2,1),(2,3)]
    for b in product(range(2),repeat=3):
        middle=b[1]; p=k-middle; q=deg-1-p
        count=(occ if middle else E-occ)*(p if b[0] else q)*(p if b[2] else q)
        if count:order6+=count*cluster(path,b)[0]
    explicit4=F(E,8)+F(nv*comb(deg,2),4)-F(nv*k*(deg-k),2)
    assert explicit4==order4
    return [order2,order4,order6]

def observed(edges,bits,V):
    """Actual cluster enumeration through 3 distinct edges, no neutral-sector projection."""
    inc=[[]for _ in range(V)]
    for i,(a,b) in enumerate(edges):inc[a].append(i);inc[b].append(i)
    cache={}
    def cc(shape,indices,pp):
        b=tuple(bits[i] for i in indices);key=(shape,b)
        if key not in cache:cache[key]=cluster(pp,b)
        return cache[key]
    E=len(edges);o2=F(-E,2);o4=F(E,8);o6=F(-E,16)
    adj_n=star_n=path_n=0
    for ge in inc:
        for pair in combinations(ge,2):
            c=cc('adj',pair,[(0,1),(0,2)]);o4+=c[0];o6+=c[2];adj_n+=1
        for triple in combinations(ge,3):
            o6+=cc('star',triple,[(0,1),(0,2),(0,3)])[0];star_n+=1
    for i,(a,b) in enumerate(edges):
        for j in inc[a]:
            if j==i:continue
            for k in inc[b]:
                if k==i:continue
                o6+=cc('path',(j,i,k),[(0,1),(2,1),(2,3)])[0];path_n+=1
    return [o2,o4,o6],dict(adjacent_pairs=adj_n,stars=star_n,paths=path_n)

def native_graph(shape):
    offsets=((0,0,0),(1,0,0),(0,1,0),(0,0,1),(-1,0,0),(0,-1,0),(0,0,-1))
    sites=list(product(*map(range,shape)));idx={x:i for i,x in enumerate(sites)};N=len(sites)
    edges=[(idx[x],N+idx[tuple((a+b)%L for a,b,L in zip(x,d,shape))]) for x in sites for d in offsets]
    assert len(set(edges))==len(edges)
    return sites,edges

def squares(edges,V):
    nb=[{} for _ in range(V)]
    for i,(u,v) in enumerate(edges):nb[u][v]=i
    aux=defaultdict(list)
    for u,n in enumerate(nb):
        for pair in combinations(sorted(n),2):aux[pair].append(u)
    return [tuple(nb[a][x]for a,x in ((u,p),(u,q),(v,q),(v,p))) for (p,q),aa in aux.items() for u,v in combinations(aa,2)]

def native():
    result=[];rng=np.random.default_rng(150018)
    for L in (3,4,5,6):
        sites,edges=native_graph((L,)*3);N=len(sites);V=2*N;cyc=squares(edges,V)
        for var in range(4):
            # cyclic balanced stripe; any independent directional sign profile gives degree=3 at both sublattices.
            signs=rng.integers(0,2,size=(3,L)) if var else np.ones((3,L),int)
            bits=[0 if i==0 else int(signs[(i-1)%3,x[i%3]]==(i<=3))for x in sites for i in range(7)]
            deg=np.zeros(V,int)
            for (a,b),bit in zip(edges,bits):deg[a]+=bit;deg[b]+=bit
            assert np.all(deg==3)
            # random legal alternating-square updates diversify beyond stripes.
            nflip=0
            if var>1:
                # stripe may itself be frozen; start from generic uniform subset of 3 directions.
                choices=set(rng.choice(7,size=3,replace=False).tolist())
                bits=[int(i%7 in choices)for i in range(7*N)]
                for j in rng.integers(0,len(cyc),size=10000):
                    loop=cyc[j];word=[bits[i] for i in loop]
                    if word in ([0,1,0,1],[1,0,1,0]):
                        for i in loop:bits[i]^=1
                        nflip+=1
            o,counts=observed(edges,bits,V);p=predicted(7,3,V)
            assert o==p
            nflippable=sum([bits[i]for i in l] in ([0,1,0,1],[1,0,1,0])for l in cyc)
            result.append(dict(L=L,case=var,square_count=len(cyc),applied_flips=nflip,flippable=nflippable,**counts,energy_per_cell=[str(z/N)for z in o]))
    return result

def finite_graph(edges,k,V):
    E=len(edges);A={u for u,v in edges};costs={}
    for m in range(1<<E):
        q=np.full(V,k,dtype=int)
        for u in A:q[u]=-k
        for i,(u,v) in enumerate(edges):
            if m>>i&1:q[u]+=1;q[v]-=1
        if max(abs(q))<=1:costs[m]=int(q@q)
    states=sorted(costs);idx={m:i for i,m in enumerate(states)};P=np.array([i for i,m in enumerate(states)if not costs[m]],int);Q=np.array([i for i,m in enumerate(states)if costs[m]],int)
    row=[];col=[]
    for i,m in enumerate(states):
        for j in range(E):
            n=m^(1<<j)
            if n in idx:row.append(i);col.append(idx[n])
    Adj=coo_matrix((np.ones(len(row),np.int64),(row,col)),shape=(len(states),len(states))).tocsr()
    Rcost=np.array([costs[states[i]]for i in Q],int)
    return states,Adj,P,Q,Rcost

def finite_modular(name,edges,k,V):
    E=len(edges);states,A,P,Q,cost=finite_graph(edges,k,V)
    pp=A[P,:][:,P];assert pp.nnz==0
    aqp=A[Q,:][:,P].toarray();aqq=A[Q,:][:,Q];apq=aqp.T
    neutral=[states[i] for i in P]
    p=predicted(2*E//V,k,V)
    expected4=np.diag(np.full(len(P),int(p[1]*8),int))
    for i,m in enumerate(neutral):
        for j,n in enumerate(neutral):
            if (m^n).bit_count()==4:expected4[i,j]=-20 # −5/2 * 8 
    output=[]
    for mod in (10007,10009):
        inv=np.array([pow(int(c),-1,mod)for c in cost],np.int64)
        X={1:(inv[:,None]*aqp)%mod}; coeff={2:(-apq@X[1])%mod}
        for j in range(2,7):
            v=(aqq@X[j-1])%mod
            for a in range(1,j-1):
                v=(v-X[a]@((apq@X[j-1-a])%mod))%mod
            X[j]=(inv[:,None]*v)%mod;coeff[j+1]=(-apq@X[j])%mod
        for j in (3,5,7):assert not np.any(coeff[j])
        for j,exp in zip((2,4,6),p):
            target=(exp.numerator*pow(exp.denominator,-1,mod))%mod
            assert np.all(np.diag(coeff[j])==target)
        assert np.array_equal((expected4*pow(8,-1,mod))%mod,coeff[4])
        # E2 scalar; X1†X1 and E2 commute with all; H6 Bloch equals Hermitian coefficient at order <=6.
        assert np.array_equal(coeff[6],coeff[6].T)
        output.append(dict(prime=mod,diagonal=[int(np.diag(coeff[j])[0])for j in (2,4,6)],sixth_nonzero_offdiag=int(np.count_nonzero(coeff[6])-np.count_nonzero(np.diag(coeff[6])))))
    return dict(graph=name,states=len(states),neutral_states=len(P),coefficients=[str(z)for z in p],modular=output)

def main():
    graphs=[('K22',list(product(range(2),range(2,4))),1,4),('K33',list(product(range(3),range(3,6))),1,6),('cube',[(u,u^(1<<i))for u in range(8)if u.bit_count()%2==0 for i in range(3)],1,8),('K44',list(product(range(4),range(4,8))),3,8)]
    obj=dict(cluster_coefficients=combinations_by_shape(),native=native(),finite=[finite_modular(*g)for g in graphs])
    Path(__file__).with_suffix('.json').write_text(json.dumps(obj,indent=2)+'\n')
    print('native per cell',obj['native'][0]['energy_per_cell']);print('finite',obj['finite'])
if __name__=='__main__':main()
