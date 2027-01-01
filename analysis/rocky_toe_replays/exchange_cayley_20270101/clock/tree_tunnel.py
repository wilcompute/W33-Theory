"""Virtual exchange histories = polar graphical-zonotope volume.
Exact rational graph census, tree formula, and tetrahedral response."""
from fractions import Fraction as F
from itertools import combinations,permutations,product
import math,json
from pathlib import Path
import numpy as np
import sympy as sp
from scipy.spatial import ConvexHull,HalfspaceIntersection
P=Path(__file__).resolve().parent

def cut(n,edges,x):
    return sum(J for i,j,J in edges if ((x>>i)^(x>>j))&1)
def connected(n,edges):
    reach={0}
    for _ in range(n):
      for i,j,_ in edges:
        if i in reach or j in reach:reach.update((i,j))
    return len(reach)==n
def coefficient(n,edges):
    # D[S]=sum of orderings reaching S weighted by all intermediate gaps
    # including the current S, except full S (the final ground configuration).
    N=1<<n;D=[F(0)]*N;D[0]=F(1)
    for x in range(1,N-1):
      v=cut(n,edges,x)
      assert v>0
      D[x]=sum(D[x^(1<<i)] for i in range(n) if x>>i&1)/v
    return sum(D[(N-1)^(1<<i)] for i in range(n))

def treepoly(n,edges):
    L=[[F(0)]*(n-1) for _ in range(n-1)]
    for a,b,J in edges:
      if a<n-1:L[a][a]+=J
      if b<n-1:L[b][b]+=J
      if a<n-1 and b<n-1:L[a][b]-=J;L[b][a]-=J
    det=F(1)
    for i in range(n-1):
      d=L[i][i];assert d>0;det*=d
      for j in range(i+1,n-1):
        x=L[j][i]/d
        for k in range(i+1,n-1):L[j][k]-=x*L[i][k]
    return det

def verify(n,edges):
    c=coefficient(n,edges);T=treepoly(n,edges);V=c*T;d=n-1
    assert V>=2**d
    assert (V==2**d)==(len(edges)==d)
    upper=math.factorial(d)*math.pi**d/(2**d*math.gamma(1+d/2)**2)
    assert float(V)<=upper*(1+1e-12)
    return c,T,V
def row(n,edges,**kwargs):
    c,T,V=verify(n,edges)
    return dict(vertices=n,edges=[[i,j,str(J)] for i,j,J in edges],coefficient=str(c),spanning_tree_polynomial=str(T),product=str(V),**kwargs)
def graph_census():
    rows=[]
    for n in range(2,6):
      E=list(combinations(range(n),2));count=0;mins=set();maxs=set();mi=None;ma=None;tree_count=0
      for mask in range(1<<len(E)):
        es=[(i,j,F(1)) for k,(i,j) in enumerate(E) if mask>>k&1]
        if not connected(n,es):continue
        c,T,V=verify(n,es);count+=1;tree_count+=len(es)==n-1
        if mi is None or V<mi:mi=V;mins=set()
        if V==mi:mins.add(len(es))
        if ma is None or V>ma:ma=V;maxs=set()
        if V==ma:maxs.add(len(es))
      assert count==[0,0,1,4,38,728][n] and tree_count==n**(n-2)
      rows.append(dict(vertices=n,connected_graphs=count,tree_count=tree_count,min_product=str(mi),max_product=str(ma),minimizer_edge_counts=sorted(mins),maximizer_edge_counts=sorted(maxs)))
    return rows

def weighted_controls():
    rng=np.random.default_rng(81);rows=[]
    for n in (3,4,5,6,7,8,10,12,16):
      kinds=['path','star','random'] if n<=12 else ['path']
      for kind in kinds:
        E=[(i-1 if kind=='path' else 0 if kind=='star' else int(rng.integers(i)),i,F(int(rng.integers(1,5)),int(rng.integers(1,4)))) for i in range(1,n)]
        c,T,V=verify(n,E);target=F(2**(n-1),1)
        for _,_,J in E:target/=J
        assert c==target
        rows.append(row(n,E,kind=kind))
        # Add arbitrary chord; strict suppression and Mahler product strict increase from tree.
        if n<=8:
          keys={tuple(sorted((i,j))) for i,j,_ in E}
          a,b=next(x for x in combinations(range(n),2) if x not in keys)
          E1=E+[(a,b,F(5,3))]
          c1,T1,V1=verify(n,E1)
          assert c1<c and V1>V
          rows.append(row(n,E1,kind=kind+'+chord'))
    for n in range(3,14):
      es=[(i,(i+1)%n,F(1)) for i in range(n)]
      C,T,V=verify(n,es)
      assert C==F(math.comb(2*n-2,n-1),2**(n-1)) and T==n
      rows.append(row(n,es,kind='cycle'))
    return rows

def volumes():
    rows=[]
    for n in (3,4):
      allE=list(combinations(range(n),2))
      for kind in ('complete','tree','cycle'):
        E=allE if kind=='complete' else [(0,i) for i in range(1,n)] if kind=='tree' else [(i,(i+1)%n) for i in range(n)]
        es=[(i,j,F(k+1,2)) for k,(i,j) in enumerate(E)]
        D=np.array([[float(J)*(int(a==i)-int(b==i)) for a,b,J in es] for i in range(n-1)])
        v=np.array(list(product((-1.,1.),repeat=len(E))))@D.T
        Primal=ConvexHull(v).volume
        polar=HalfspaceIntersection(np.c_[v,-np.ones(len(v))],np.zeros(n-1)).intersections
        Polar=ConvexHull(polar).volume
        c,T,V=verify(n,es);err=max(abs(Primal/float(2**(n-1)*T)-1),abs(Polar/float(c/math.factorial(n-1))-1))
        assert err<1e-10
        rows.append(dict(vertices=n,kind=kind,primal_relative_error=Primal/float(2**(n-1)*T)-1,polar_relative_error=Polar/float(c/math.factorial(n-1))-1))
    return rows

def tetra_response():
    n=4;E=list(combinations(range(n),2));m=len(E)
    G=sp.zeros(m,1);H=sp.zeros(m);C=sp.Rational(0)
    for p in permutations(range(n)):
      cs=[]
      for k in range(1,n):
        S=set(p[:k]);cs.append(sp.Matrix([int((a in S)!=(b in S)) for a,b in E]))
      v=sp.prod(1/sp.Integer(sum(c)) for c in cs)
      l=-sum((c/sp.Integer(sum(c)) for c in cs),sp.zeros(m,1))
      h=sum((c*c.T/sp.Integer(sum(c))**2 for c in cs),sp.zeros(m))
      C+=v;G+=v*l;H+=v*(h+l*l.T)
    LC=H/C-G*G.T/C**2
    D=sp.Matrix([[int(a==i)-int(b==i) for a,b in E] for i in range(n-1)]);L=D*D.T;T=L.det()
    PL=D.T*L.inv()*D;LT=-PL.multiply_elementwise(PL)
    assert G/C==-sp.ones(6,1)/2 and PL.diagonal()==sp.ones(1,6)/2 and T==16 and C==sp.Rational(2,3)
    assert LC.eigenvals()=={sp.Rational(1,2):1,sp.Rational(1,12):2,sp.Rational(5,27):3}
    assert LT.eigenvals()=={sp.Rational(-1,2):1,sp.Rational(-1,8):2,sp.Rational(-1,4):3}
    assert (LC+LT).eigenvals()=={0:1,sp.Rational(-1,24):2,sp.Rational(-7,108):3}
    assert LC*LT==LT*LC
    pairs=[(0,5),(1,4),(2,3)]
    tri=sp.zeros(6,3);dbl=sp.zeros(6,2)
    for i,(a,b) in enumerate(pairs):
      tri[a,i]=1;tri[b,i]=-1
    for i,(a,b) in enumerate(pairs[1:]):
      dbl[a,i]=dbl[b,i]=1;dbl[0,i]=dbl[5,i]=-1
    assert LC*tri==sp.Rational(5,27)*tri and LT*tri==-tri/4
    assert LC*dbl==dbl/12 and LT*dbl==-dbl/8
    return dict(coefficient=str(C),treepoly=str(T),product=str(C*T),logC=[[str(x) for x in r] for r in LC.tolist()],logT=[[str(x) for x in r] for r in LT.tolist()],combined=[[str(x) for x in r] for r in (LC+LT).tolist()],combined_eigenvalues={'uniform':'0','triplet':'-7/108','doublet':'-1/24'})

def optical():
    # Actual Fano point/line incidence graph (points nonzero binary columns,
    # lines nonzero dual vectors, incidence dot=0 over F2).
    es=[(a-1,b+6,F(1)) for a in range(1,8) for b in range(1,8) if (a&b).bit_count()%2==0]
    assert len(es)==21
    adj=[set() for _ in range(14)]
    for a,b,_ in es:adj[a].add(b);adj[b].add(a)
    networks=[]
    for u in range(7):
      for v in range(7,14):
        if v in adj[u]:continue
        paths=[(u,a,b,v) for a in sorted(adj[u]) for b in sorted(adj[a]&adj[v])]
        assert len(paths)==3 and len({z for p in paths for z in p})==8
        E={tuple(sorted((a,b))) for p in paths for a,b in zip(p,p[1:])}
        verts=sorted({z for e in E for z in e});idx={x:i for i,x in enumerate(verts)}
        en=[(idx[a],idx[b],F(1)) for a,b in sorted(E)]
        C,T,V=verify(8,en)
        assert C==F(2270,243) and T==27 and V==F(2270,9)
        networks.append(dict(point=u,line=v,paths=[list(p) for p in paths],coefficient=str(C),treepoly=str(T),dual_product=str(V)))
    assert len(networks)==28
    # Convolution derivation: three hops per branch; kernel K3=e^-|t| (t²+3|t|+3)/2.
    t=sp.symbols('t');poly=sp.Poly((t*t+3*t+3)**3/4,t)
    conv=sum(v*sp.factorial(k[0])/3**(k[0]+1) for k,v in poly.terms())
    assert conv==sp.Rational(2270,243)
    C,T,V=verify(14,es)
    assert T==50421
    return dict(theta_networks=networks,three_hop_convolution=str(conv),heawood=dict(coefficient=str(C),treepoly=str(T),dual_product=str(V)))

def eigpar(n,es,h,parity):
    # Each cell is a two-rail one-charge pair, X = physical rail exchange.
    # Global all-cell SWAP commutes with the actual H. Work in its two sectors.
    N=1<<(n-1);A=np.diag([float(cut(n,es,x)) for x in range(N)])
    for i in range(N):
      for j in range(n):
        x=i^(1<<j);s=1
        if x>=N:x=((1<<n)-1)^x;s=parity
        A[i,x]-=h*s
    return np.linalg.eigvalsh(A)[0]
def tunneling():
    rows=[]
    for n in (2,3,4,5,6):
      for kind in ('path','star','cycle'):
        if n==2 and kind=='cycle':continue
        es=[(i-1 if kind=='path' else 0,i,F(1)) for i in range(1,n)] if kind!='cycle' else [(i,(i+1)%n,F(1)) for i in range(n)]
        C,T,V=verify(n,es)
        r=[]
        for h in (.08,.04,.02):
          a=eigpar(n,es,h,-1);b=eigpar(n,es,h,1);gap=abs(a-b);lead=2*float(C)*h**n
          r.append(dict(h=h,physical_gap=gap,leading=lead,ratio=gap/lead))
        assert abs(r[-1]['ratio']-1)<.02
        rows.append(dict(cells=n,kind=kind,virtual_coefficient=str(C),controls=r))
    return rows

def main():
    out=dict(optical=optical(),census=graph_census(),weighted=weighted_controls(),dual_volumes=volumes(),tetra=tetra_response(),microscopic=tunneling())
    (P/'tree_tunnel.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('PASS',out['census'],out['tetra']['combined_eigenvalues'],out['microscopic'][-1])
if __name__=='__main__':main()
