"""Exact graph path integrals, all-tree coefficient, finite geometry bounds."""
from fractions import Fraction as F
from math import factorial
from itertools import combinations,product
import networkx as nx
import json

def coeff(G):
    n=len(G);G=nx.convert_node_labels_to_integers(G);adj=[sum(1<<j for j in G[i]) for i in range(n)]
    N=1<<n;cuts=[0]*N;w=[F(0)]*N;w[0]=F(1)
    for s in range(1,N-1):
        b=s&-s;i=b.bit_length()-1;r=s^b
        cuts[s]=cuts[r]+G.degree(i)-2*(adj[i]&r).bit_count()
        assert cuts[s]>0
        w[s]=sum(w[s^(1<<i)] for i in range(n) if s>>i&1)/cuts[s]
    return sum(w[(N-1)^(1<<i)] for i in range(n))

def run():
    ntrees=0
    for n in range(2,10):
        for g in nx.nonisomorphic_trees(n):
            assert coeff(g)==2**(n-1);ntrees+=1
    cases=[('K4',nx.complete_graph(4)),('K7',nx.complete_graph(7)),('Q3',nx.hypercube_graph(3)),('Q4',nx.hypercube_graph(4)),
           ('Petersen',nx.petersen_graph()),('K3,3',nx.complete_bipartite_graph(3,3)),('3x3 torus',nx.grid_2d_graph(3,3,periodic=True))]
    # W(3,3) collinearity graph; edge-transitive by symplectic action.
    P=[a for a in product(range(3),repeat=4) if next((x for x in a if x),0)==1]
    W=nx.Graph();W.add_nodes_from(range(40))
    W.add_edges_from((i,j) for i,j in combinations(range(40),2) if sum(P[i][k]*P[j][k+2]-P[i][k+2]*P[j][k] for k in range(2))%3==0)
    assert len(W)==40 and W.number_of_edges()==240 and set(dict(W.degree()).values())=={12}
    rows=[]
    for name,g in cases+[('W33',W)]:
        n=len(g);m=g.number_of_edges();d=max(dict(g.degree()).values())
        # Upper via generalized Holder over uniformly distributed spanning trees
        # of edge-transitive graph: each edge used p=(n-1)/m.
        upper=(F(2*(n-1),m))**(n-1)
        # Degree and edge count upper bound each cut. Sum n! identical lower bounds.
        lower=F(factorial(n))
        for k in range(1,n):lower/=min(m,d*min(k,n-k),k*(n-k))
        # Jensen on log cut along uniformly random flip permutation:
        # E cut_k=2m*k*(n-k)/(n*(n-1)).
        jensen=F(n,factorial(n-1))*F(n*(n-1),2*m)**(n-1)
        lower=max(lower,jensen)
        x=coeff(g) if n<=16 else None
        if x is not None:assert lower<=x<=upper
        if name.startswith('K') and ',' not in name:assert x==F(n,factorial(n-1))
        rows.append(dict(graph=name,n=n,m=m,exact=None if x is None else str(x),lower=str(lower),upper=str(upper),
            lower_float=float(lower),upper_float=float(upper),exact_float=None if x is None else float(x)))
    # Articulation gluing theorem exact check: join graphs at a single vertex.
    G=nx.disjoint_union(nx.cycle_graph(4),nx.complete_graph(4));G=nx.contracted_nodes(G,0,4,self_loops=False)
    assert coeff(G)==coeff(nx.cycle_graph(4))*coeff(nx.complete_graph(4))
    return dict(trees_verified=ntrees,rows=rows,articulation_gluing='exact multiplicativity under one-vertex join',
        formula='integral over n-1 anchored real coordinates exp(-sum_edges |x_i-x_j|); time-order chambers recover cut denominator sum',
        scope='positive uniform flip amplitude, graph cut excitation energy, leading Feshbach coefficient; not physical mass spectrum')
if __name__=='__main__':print(json.dumps(run(),indent=2))
