"""Ambient equivariant anomaly in Z[H,u]/(5u), its line transgression, and exact repair bands."""
from pathlib import Path
import itertools as it,json
import sympy as s
P=Path(__file__).resolve().parent
H,u=s.symbols('H u')
# convention: x_i polynomial has deck weight i; maps obey w(poly)+w(target)=w(source)
def c2(plus,minus):
    # c1=0 on ring; 5-primary torsion, 2 invertible there
    c1H=sum(d for d,w in plus)-sum(d for d,w in minus)
    c1u=(sum(w for d,w in plus)-sum(w for d,w in minus))%5
    assert c1H==c1u==0
    h2=-(sum(d*d for d,w in plus)-sum(d*d for d,w in minus))//2
    hu=-(sum(d*w for d,w in plus)-sum(d*w for d,w in minus))%5
    u2=(-3*(sum(w*w for d,w in plus)-sum(w*w for d,w in minus)))%5
    return [h2,hu,u2]
def plus(a,b):return [a[0]+b[0],(a[1]+b[1])%5,(a[2]+b[2])%5]
def band(k,a,c,delta,rank=4):
    size=k+rank//2
    r0=(-3*(a+c+(size-1)*delta))%5
    row=[(r0+i*delta)%5 for i in range(k)]
    col=[(r0+a+j*delta)%5 for j in range(size)]+[(r0+c+j*delta)%5 for j in range(size)]
    X=[(a+i*delta)%5 for i in range(rank//2+1)];Y=[(c+i*delta)%5 for i in range(rank//2+1)]
    # Each band weight, source dual, and symplectic reversal pair exact.
    for i,j in it.product(range(k),range(rank//2+1)):
        assert (X[j]+row[i]-col[i+j])%5==0
        assert (Y[j]+row[i]-col[size+i+j])%5==0
    assert all((col[j]+col[2*size-1-j])%5==0 for j in range(size))
    v=c2([(0,v)for v in col],[(-1,-v)for v in row]+[(1,v)for v in row])
    return dict(k=k,rank=rank,X=X,Y=Y,row=row,col=col,c2=v)
# Tangent Euler sequence virtual restriction for invariant quintic.
tan=c2([(1,-i)for i in range(5)],[(0,0),(5,0)])
# Unique SU4 visible lift: weights g maps from source 0.
vis=c2([(0,-i)for i in range(5)]+[(2,-1)],[(-1,0),(3,-1)])
orig=band(7,0,3,1)
assert tan==[10,0,0]and vis==[3,4,0]and orig['c2']==[7,0,4]
# Riemann determinant line character directly from index on parametrized P1:
# O(d-1) Euler char=d; determinant section character under polynomial eval equals
# sum_negative(d*w)-sum_positive(d*w) in the chosen convention, checked against polynomials below.
# This is c2 HU; at visible = -1, yet polynomial has +1, so char = minus mixed.
# For all 5 possible common twists, mixed c2 and arithmetic determinant section char invariant
# (source twist that spoils det does not modify χ=0; only SU lift allowed physically).
visible_map=[];Z=s.symbols('x0:5')
f=[s.sympify(y)for y in json.loads((P/'source_aligned.json').read_text())['cubics']]
for i,v in enumerate(f):
    idx=(i+1)%5
    weight={sum(j*m0 for j,m0 in enumerate(m))%5 for m,cf in s.Poly(v,*Z).terms()}
    assert weight=={(1-idx)%5}
    visible_map.append([idx,list(weight)[0]])
# Stable rank4 alternatives: retain all five coordinates in two arithmetic three-bands.
alts=[]
for delta,a,c in it.product(range(1,5),range(5),range(5)):
    d=band(7,a,c,delta)
    if len(set(d['X']+d['Y']))!=5:continue
    if d['c2'][1]!=1:continue
    # centralizer Spin11 torus q∈D5 cocharacter lattice; E8 normalized c2 addition -sum(q^2)/2.
    # For each visible Wilson pure coefficient v (unknown actual), choose hidden Wilson q to cancel pure.
    wn=[]
    for wv in range(5):
        choices=[]
        for q in it.product(range(3),repeat=5):
            if sum(q)%2:continue
            w=(-3*sum(x*x for x in q))%5
            if (d['c2'][2]+wv+w)%5==0:choices.append(q)
        q=min(choices,key=lambda q:(sum(x*x for x in q),q));wn.append(dict(visible_wilson_pure=wv,q=q,wilson_c2=(-3*sum(x*x for x in q))%5))
    d['hidden_wilson_choices']=wn;alts.append(d)
assert len(alts)==8
# Rank2 plus rank2 polystable alternatives, exact full ambient match without flat Wilson.
rank2=[]
for k in range(1,7):
    for delta,a,c in it.product(range(1,5),range(5),range(5)):
        d=band(k,a,c,delta,2)
        if len(set(d['X']+d['Y']))==4:rank2.append(d)
solutions=[]
for a,b in it.product(rank2,repeat=2):
    if a['k']+b['k']==7 and plus(plus(a['c2'],b['c2']),vis)==tan:solutions.append([a,b])
assert len(solutions)==608
# Actual aligned rank4 visible polynomial-family characters from Pass13198.
# R3 characters shift by target C3 linearization -1. Spin10 odd chirality.
family={'Q':3,'Uc':1,'Dc':2,'L':0,'Ec':0,'Nc':4}
hy={2:'Q',-8:'Uc',4:'Dc',-6:'L',12:'Ec',0:'Nc'}
spin=list(it.product([-1,1],repeat=5))
spin=[w for w in spin if w.count(-1)%2]
visible_hol=[]
for a,b in it.product(range(5),repeat=2):
 q=[a]*3+[b]*2
 if sum(q)%2:q[0]+=5 # unique odd-order Spin lift, same vector phases
 ok=True
 for w in spin:
  label=hy[-2*sum(w[:3])+3*sum(w[3:])]
  charge=sum(i*j for i,j in zip(q,w))//2
  if (charge+family[label]-1)%5:ok=False;break
 if ok:visible_hol.append(q)
assert visible_hol==[[4,4,4,2,2]]
visible_wilson_pure=(-3*sum(x*x for x in visible_hol[0]))%5
assert visible_wilson_pure==2
actual_hidden=next(v for v in alts[0]['hidden_wilson_choices']if v['visible_wilson_pure']==visible_wilson_pure)
assert actual_hidden['q']==(0,0,1,1,2)
assert (visible_wilson_pure+alts[0]['c2'][2]+actual_hidden['wilson_c2'])%5==0
# Independent E8 quadratic-normalization certificate in doubled root coordinates.
roots=[]
for i,j in it.combinations(range(8),2):
 for a,b in it.product([-2,2],repeat=2):
  v=[0]*8;v[i]=a;v[j]=b;roots.append(tuple(v))
roots.extend(v for v in it.product([-1,1],repeat=8)if v.count(-1)%2==0)
assert len(roots)==240
root_checks=[]
for q in [visible_hol[0]]+[d['q']for d in alts[0]['hidden_wilson_choices']]:
 Q=list(q)+[0,0,0];assert sum(Q)%2==0
 vals=[sum(a*b for a,b in zip(v,Q))for v in roots];assert all(v%2==0 for v in vals)
 trace=sum((v//2)**2 for v in vals)
 assert trace==60*sum(x*x for x in Q)
 root_checks.append(dict(q=q,root_trace=trace,basic_c2_mod5=(-3*sum(x*x for x in Q))%5))

# deck class transverse determinant phase: each ambient term c2 mismatch H u -> u;
# pure u² maps to zero along parametrized P1.
assert [v['c2'][1] for v in alts]==[1]*8
result=dict(c2_order=['H²','H*u mod5','u² mod5'],tangent=tan,visible=vis,original_hidden=orig['c2'],original_residual=[0,1,1],original_line_character=1,visible_map_weights=visible_map,rank4_stable_candidates=alts,rank2_polystable_candidates=len(solutions),first_rank2_pair=solutions[0],solutions_by_split={str(k):sum(a['k']==k for a,b in solutions)for k in range(1,7)},physical_quotient_c2_residual='zero by H4 torsionfree',visible_aligned_family_polynomial_chars=family,actual_visible_wilson=visible_hol[0],actual_visible_wilson_pure=visible_wilson_pure,actual_hidden_wilson=actual_hidden,E8_root_trace_checks=root_checks,full_ambient_c2_residual=[0,0,0],line_transgression='pushforward along degree-one parametrized P1: H*u->u, u²->0')
(P/'equivariance.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
print({k:v for k,v in result.items()if k not in ('rank4_stable_candidates',)})
