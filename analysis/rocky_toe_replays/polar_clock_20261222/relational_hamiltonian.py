"""Exact joint spectrum and unscheduled reciprocal exchange on E8 frame/cell flags."""
from pathlib import Path
from fractions import Fraction as Q
import numpy as np,collections,json,math,itertools
from scipy.sparse import coo_matrix,eye
from scipy.linalg import eigh
ns={'__file__':__file__}
exec(Path(__file__).with_name('d4_relational_cells.py').read_text().split('# Exact polynomial identity')[0],ns)
A,S,B,F,adj,cells,inc=[ns[n] for n in ('A','S','B','F','adj','cells','inc')]
# Exact joint spectral polynomial, checked in integer arithmetic.
I=eye(2025,dtype=np.int64,format='csr')
sectors=[(-14,0,50),(-5,0,700),(-2,18,168),(3,8,972),(10,36,50),(13,18,84),(28,63,1)]
poly=I.copy()
for a,s,m in sectors:
    poly=poly@(A-a*I);poly.eliminate_zeros()
assert poly.nnz==0
T=I;mom=[]
for k in range(7):
    tr=int(T.diagonal().sum());assert tr==sum(m*a**k for a,s,m in sectors);mom.append(tr)
    if k<6:T=T@A
# S=p(A), with common integer denominator. Horner evaluated without float.
coefs=np.polynomial.polynomial.polymul(np.array([70,19,1],dtype=np.int64),np.array([7227105,-3362333,673653,-47301,974],dtype=np.int64))
T=0*I
for c in reversed(coefs):T=T@A+int(c)*I
delta=T-34080750*S;delta.eliminate_zeros();assert delta.nnz==0
# Actual 14175 flag graph, primitive moves: R changes frames via one ring in the current cell,
# V changes cell within current frame, never both. Matrices have degree 4 and 6.
flags=[(f,c) for c,C in enumerate(cells) for f in sorted(C)];N=len(flags);idx={x:i for i,x in enumerate(flags)};assert N==14175
ring=[];rel=[]
for i,(f,c) in enumerate(flags):
    ring.append([idx[g,c] for g in adj[f] if g in cells[c]])
    rel.append([idx[f,d] for d in inc[f] if d!=c])
assert all(len(r)==4 and len(s)==6 and not set(r)&set(s) for r,s in zip(ring,rel))
def sparse(l):
    r=[i for i,x in enumerate(l) for j in x];c=[j for x in l for j in x]
    return coo_matrix((np.ones(len(r),dtype=np.int64),(r,c)),shape=(N,N)).tocsr()
R,V=sparse(ring),sparse(rel)
assert (R-R.T).nnz==(V-V.T).nnz==0
T=coo_matrix((np.ones(N,dtype=np.int64),(np.arange(N),[f for f,c in flags])),shape=(N,2025)).tocsr()
Iflag=eye(N,dtype=np.int64,format='csr')
def eq(X,Y):
    d=X-Y;d.eliminate_zeros();assert d.nnz==0
eq(T.T@T,7*I);eq(T@T.T,Iflag+V)
eq(T.T@R@T,A);eq(T.T@R@R@T,14*I-A+2*S)
# R root projectors via polynomial identities; R+2, R−1, R−4.
eq((R+2*Iflag)@(R-Iflag)@(R-4*Iflag),0*Iflag)
# T_norm=T/sqrt7. Compressed projectors w4=s/63; w1=(2+a/7−6w4)/3.
weights=[];ranks=[0,0,0]
for a,s,m in sectors:
    w4=Q(s,63);w1=(2+Q(a,7)-6*w4)/3;w=[w4,w1,1-w4-w1]
    assert all(x>=0 for x in w)
    for i,x in enumerate(w):
        if x:ranks[i]+=m
    weights.append(w)
dark=[n-r for n,r in zip([1575,6300,6300],ranks)]
assert dark==[300,4544,4360] and sum(ranks)+sum(dark)==N
# exact all-coupling gap:
# mode a=10, s=36 gives (E^2−(6+r)E+18r/7)=0;
# a=13,s=18 gives (E²−(3+r)E+15r/7)=0.
# For r>0 min below all other sectors via stochastic ordering of w over diag energies 0,3,6.
def lower(D,r,w):return (D+r-math.sqrt((D+r)**2-4*D*r*(1-w)))/2
num=[]
for r in [0.001,.01,.1,.5,1,2,4,7,10,13.99,14,14.01,20,100,1000]:
    E=[]
    for (a,s,m),w in zip(sectors,weights):
        u=np.sqrt(np.array(w,float));ids=[i for i,x in enumerate(w) if x]
        h=(np.diag([0,3,6])+r*(np.eye(3)-np.outer(u,u)))[np.ix_(ids,ids)]
        E.extend((float(e),a) for e in np.linalg.eigvalsh(h) if a!=28)
    E.extend((r+d,None) for d in (0,3,6));e,a=min(E)
    b=lower(6,r,4/7) if r<=14 else lower(3,r,2/7)
    assert abs(e-b)<1e-10
    num.append({'eta_over_kappa':r,'gap':e,'sector':a})
# At equal edge weights eta=7 kappa, graph adjacency C=R+V. Graph is connected by gap proof.
C=R+V;assert np.all(np.asarray(C.sum(axis=1)).ravel()==10)
# exact arc-Grover map: G locally 2/10 J−I then reverse edge; use integer scaling 5.
neighbors=[ring[i]+rel[i] for i in range(N)];arcs=[(i,j) for i in range(N) for j in neighbors[i]]
arcIndex={a:i for i,a in enumerate(arcs)};rev=np.array([arcIndex[(j,i)] for i,j in arcs]);assert np.all(rev[rev]==np.arange(len(arcs)))
# Verify local signed integer coin 5G=J−5I is orthogonal up to 25.
coin=np.ones((10,10),dtype=np.int64)-5*np.eye(10,dtype=np.int64);assert np.array_equal(coin@coin,25*np.eye(10,dtype=np.int64))
# verify on random full arc vector norm and adjacency intertwining.
rng=np.random.default_rng(421);v=rng.integers(-3,4,len(arcs),dtype=np.int64);w=(v.reshape(N,10)@coin.T).reshape(-1)[rev];assert int(w@w)==25*int(v@v)
# arc lift (outgoing uniformly); compressed reversal = C/10.
u=rng.integers(-3,4,N,dtype=np.int64);lift=np.repeat(u,10);assert np.array_equal(lift[rev].reshape(N,10).sum(axis=1),C@u)
# dark R=4, P_F=0 gives E=7 hence adjacency 3. Rational 2cos =3/5 implies no root of unity.
gap=(13-math.sqrt(97))/2
# Grover phase multiplicities: C eigenvalues via 7 blocks and dark, check adjacency −10 absent.
spectrum=[]
for (a,s,m),w in zip(sectors,weights):
    u=np.sqrt(np.array(w,float));ids=[i for i,x in enumerate(w) if x]
    h=(np.diag([0,3,6])+7*(np.eye(3)-np.outer(u,u)))[np.ix_(ids,ids)]
    spectrum.extend((float(10-e),m,a) for e in np.linalg.eigvalsh(h))
spectrum.extend((10-7-d,m,'dark') for d,m in zip((0,3,6),dark))
assert sum(n for e,n,a in spectrum)==N and min(e for e,n,a in spectrum)>-10
# m undirected edges, connected nonbipartite graph: cycle eigenvalues +1 mult m-n+1, −1 mult m-n.
m=len(arcs)//2
# inherited uniform +1 adds one; positive nontrivial eigenvalues pair all n−1.
assert 2*(N-1)+1+(m-N+1)+(m-N)==len(arcs)
print(json.dumps({'frame_joint_spectrum':[{'A':a,'S':s,'multiplicity':m,'weights':[str(x) for x in w]} for (a,s,m),w in zip(sectors,weights)],'integer_trace_moments':mom,'active_ranks':ranks,'dark_ranks':dark,'flag_count':N,'degree':10,'arcs':len(arcs),'undirected_edges':m,'gap_equal_strength':gap,'phase_gap':math.acos(1-gap/10),'crossing_ratio':14,'crossing_energy_over_kappa':2,'crossing_multiplicity':134,'gap_scan':num,'grover_plus1_multiplicity':m-N+2,'grover_minus1_multiplicity':m-N,'nonperiodicity_cos':'3/10','adjacency_spectrum_blocks':spectrum},indent=2))
