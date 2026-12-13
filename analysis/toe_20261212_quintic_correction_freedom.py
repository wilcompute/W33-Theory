"""Quintic correction freedom and smooth invariant polynomial certificate."""
from pathlib import Path
exec(Path(__file__).with_name('toe_20261212_cyclic_quintic_dga.py').read_text(encoding='utf-8').split('out=[]\nfor a,b,ker')[0])
import sympy as sp
# A smooth reduction at a prime certifies smoothness over Q by properness.
y=sp.symbols('y:4')
def smooth(p):
    count=0
    for states in product((-1,0,1),repeat=4):
        inds=[i for i,k in enumerate(states) if k==0]
        f=sum(v*prod2(y[i]**(k[i]//2) for i in inds) for k,v in coeff.items()
              if all(states[i]==0 or k[i]==(0 if states[i]==-1 else 2) for i in range(4)))
        if not inds:
            if int(f)%p==0:return False,count
        else:
            vs=[y[i] for i in inds];g=sp.groebner([f]+[sp.diff(f,t) for t in vs],*vs,modulus=p)
            if list(g)!=[1]:return False,count
        count+=1
    return True,count
def prod2(xs):
    v=1
    for x in xs:v*=x
    return v
smooth_result=None
for p in [101,103,107]:
    ok,n=smooth(p)
    if ok:smooth_result=[p,n];break
print('smooth_certificate',smooth_result,flush=True)
# Extract actual first-family fifth obstruction, with canonical lower primitives.
def initial(a,b,rv):
    arrows={}
    for j in (1,2):
        e=coh(line(0,j,2),(E@a).reshape(2,4))
        arrows[0,j]=(add((-1,hom(delta(e),line(0,j)))),e)
        arrows[j,3]=(coh(line(j,3),(F@b).reshape(3,2,2)),{})
    arrows[3,0]=(coh(line(3,0),(R@rv).reshape(3,2,2,3)),{})
    return arrows
def obs_at(order,n):
    obs={}
    for k in range(1,n):
        for ij,v in mulmat(order[k],order[n-k]).items():accum(obs,ij,v)
    return obs
def prim(obs):
    assert all(iszero(D(v)) and iszero(P(v,*ij)) for ij,v in obs.items())
    return {ij:plus((-1,H(v,*ij))) for ij,v in obs.items()}
def vec(obs):
    out={}
    for ij,v in obs.items():
        for k,c in enumerate(P(v,*ij)):
            for l,a in c.items():out[ij,k,l]=a
    return out
def bases(i,j):
    for sh in (0,2):
        K=line(i,j,sh)
        if -1 in K or sum(n<=-2 for n in K)!=1+int(sh==2):continue
        shape=tuple(abs(n+1) for n in K if n!=0)
        for pos in product(*map(range,shape)):
            C=np.zeros(shape,int);C[pos]=1;e=coh(K,C)
            if sh==0:a=(e,{})
            else:
                assert not proj(delta(e),line(i,j))
                a=(add((-1,hom(delta(e),line(i,j)))),e)
            assert iszero(D(a));yield a
def addmat(*args):
    out={}
    for c,A in args:
        for k,v in A.items():accum(out,k,plus((c,v)))
    return out
a,b,ker=cases[0];A1=initial(a,b,ker[0]);order=[{},A1]
for n in range(2,5):order.append(prim(obs_at(order,n)))
obs=vec(obs_at(order,5));assert obs
cols4=[];basis4=[]
for ij in A1:
    for v in bases(*ij):
        B4={ij:v};basis4.append(B4);cols4.append(vec(addmat((1,mulmat(A1,B4)),(1,mulmat(B4,A1)))))
cols3=[];basis3=[]
for ij in [(1,2),(2,1)]:
    for v in bases(*ij):
        B3={ij:v}
        B4=prim(addmat((1,mulmat(A1,B3)),(1,mulmat(B3,A1))))
        basis3.append((B3,B4))
        cols3.append(vec(addmat((1,mulmat(A1,B4)),(1,mulmat(B4,A1)),(1,mulmat(order[2],B3)),(1,mulmat(B3,order[2])))))
keys=sorted(set(obs)|{k for c in cols4+cols3 for k in c})
def rank(cols):
    return int(sp.Matrix([[c.get(k,0) for c in cols] for k in keys]).rank())
r4=rank(cols4);r43=rank(cols4+cols3);aug4=rank(cols4+[obs]);aug43=rank(cols4+cols3+[obs])
assert r4==aug4
mat=sp.Matrix([[c.get(k,0) for c in cols4] for k in keys])
rhs=sp.Matrix([-obs.get(k,0) for k in keys])
sol,pars=mat.gauss_jordan_solve(rhs);sol=sol.subs({x:0 for x in pars})
assert mat*sol==rhs
for v,B4 in zip(sol,basis4):
    if v:order[4]=addmat((1,order[4]),(v,B4))
o5=obs_at(order,5);assert not vec(o5)
order.append(prim(o5))
o6=obs_at(order,6);assert all(iszero(D(v)) for v in o6.values())
v6=vec(o6)
print('explicit fifth correction',[(i,str(x)) for i,x in enumerate(sol) if x], 'sixth projected terms',len(v6),flush=True)
if not v6:order.append(prim(o6))
extra=[]
if not v6:
    for n in (7,8,9):
        o=obs_at(order,n);assert all(iszero(D(v)) for v in o.values())
        vv=vec(o);row=dict(order=n,canonical_projected_terms=len(vv))
        if vv and n==8:
            ks=sorted(set(vv)|{k for c in cols4 for k in c})
            mm=sp.Matrix([[c.get(k,0) for c in cols4] for k in ks])
            rr=sp.Matrix([-vv.get(k,0) for k in ks])
            row['correction_rank']=int(mm.rank());row['augmented_rank']=int(mm.row_join(rr).rank())
            if row['correction_rank']==row['augmented_rank']:
                ss,ps=mm.gauss_jordan_solve(rr);ss=ss.subs({x:0 for x in ps})
                for v,B4 in zip(ss,basis4):
                    if v:order[7]=addmat((1,order[7]),(v,B4))
                o=obs_at(order,n);assert not vec(o);vv={}
                row['order7_correction']=[str(x) for x in ss]
            else:
                ks=sorted(set(vv)|{k for c in cols4+cols3 for k in c})
                mm=sp.Matrix([[c.get(k,0) for c in cols4+cols3] for k in ks])
                rr=sp.Matrix([-vv.get(k,0) for k in ks])
                row['combined_rank']=int(mm.rank());row['combined_augmented_rank']=int(mm.row_join(rr).rank())
                if row['combined_rank']==row['combined_augmented_rank']:
                    ss,ps=mm.gauss_jordan_solve(rr);ss=ss.subs({x:0 for x in ps})
                    for v,B4 in zip(ss[:len(basis4)],basis4):
                        if v:order[7]=addmat((1,order[7]),(v,B4))
                    for v,(B3,B4) in zip(ss[len(basis4):],basis3):
                        if v:
                            order[6]=addmat((1,order[6]),(v,B3))
                            order[7]=addmat((1,order[7]),(v,B4))
                    assert all(iszero(plus((1,D(order[7].get(ij,({},{})))),(1,v))) for ij,v in obs_at(order,7).items())
                    o=obs_at(order,n);assert not vec(o);vv={}
                    row['order6_and7_correction']=[str(x) for x in ss]
        row['remaining_projected_terms']=len(vv);extra.append(row)
        print('higher',n,row['remaining_projected_terms'],flush=True)
        if vv:break
        order.append(prim(o))
result=dict(higher_tests=extra,explicit_order4_correction=[str(x) for x in sol],fifth_equation_verified=True,
            sixth_projection_terms=len(v6),formal_order_on_cover=len(order)-1,
            smooth_mod_prime_certificate=smooth_result,first_family_first_reverse_direction=True,
            correction_variables_order4=len(cols4),correction_variables_order3=len(cols3),
            rank4=r4,augmented4=aug4,rank34=r43,augmented34=aug43,
            fixed_point_free_checks=[sum(coeff.values()),sum(v*(-1)**(sum(k)//2) for k,v in coeff.items())],
            scope='cover, path-supported closed correction freedom; no full equivariant higher-order or Yukawa claim')
print(result,flush=True)
Path(__file__).resolve().parents[1].joinpath('data/toe_20261212_quintic_correction_freedom.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
