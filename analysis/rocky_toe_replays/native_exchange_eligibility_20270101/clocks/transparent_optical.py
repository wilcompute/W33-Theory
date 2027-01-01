"""Sign-indefinite error-transparent native optical logical Pauli operators.
Exact signed rational primal/dual LP certificates and lower-locality obstruction.
"""
import itertools as it,json,collections
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
from scipy.linalg import qr
import sympy as sp
import optical_codes as oc

def all_codes():
    forms,A,B,LL,PL,missing,opt,g=oc.stabilizer_geometry()
    C={a|(b<<8) for a,b in it.product(A,B)}
    signsA={0:1,255:-1,**{oc.mask(S):-v for S,v in forms[0].items()}}
    signsB={0:1,255:1,**{oc.mask(S):-v for S,v in forms[1].items()}}
    signs={a|(b<<8):sa*sb for (a,sa),(b,sb) in it.product(signsA.items(),signsB.items())}
    good={oc.syn_pair(a,b)for a,b in missing}
    sub2=sorted({tuple(sorted((x,y,x^y)))for x,y in it.combinations(sorted(good),2)if (x^y)in good})
    for U in [(x,)for x in sorted(good)]+sub2:
        R=sorted(c for c in C if all(oc.dot(s,oc.coeff_vector(c))==0 for s in U))
        yield U,R,signs

E=[0]+[x for i in range(8)for x in (1<<i,1<<(i+8),(1<<i)|(1<<(i+8)))]

def rank_controls(M):
    # solve least support using exact dual obstruction and exact feasible solution.
    if M.shape[1]==0:return False,[1]+[0]*24
    _,r,p=qr(M.astype(float),pivoting=True,mode='economic')
    diag=np.abs(np.diag(r));rank=int(np.sum(diag>1e-8))
    B=sp.Matrix(M[:,p[:rank]].tolist());b=sp.ones(25,1)
    try:
        x=B.gauss_jordan_solve(b)[0]
        assert B*x==b
        return True,None
    except ValueError:
        for y in B.T.nullspace():
            if y.dot(b) and all(v==0 for v in (y.T*sp.Matrix(M.tolist()))):
                return False,[str(t/y.dot(b))for t in y]
        raise AssertionError('exact infeasibility certificate missing')

def dotf(v,w):return sum(x*y for x,y in zip(v,w))
def solve_class(l,R):
    reps=[l^s for s in R];weights=np.array([oc.cellweight(q)for q in reps])
    M=np.array([[(-1)**oc.dot(e,m)for m in reps]for e in E],dtype=int)
    lowest=int(min(weights))
    for d in range(lowest,9):
        ids=np.where(weights<=d)[0];Md=M[:,ids]
        good,obs=rank_controls(Md)
        if good:break
        lower_obs=obs
    assert good
    if d==lowest:
        # Empty lower coset by definition.
        lower_obs=[1]+[0]*24
    n=len(ids);lp=linprog(np.ones(2*n),A_eq=np.c_[Md,-Md],b_eq=np.ones(25),bounds=(0,None),method='highs')
    assert lp.success
    coeff=[F(float(x-y)).limit_denominator(100000)for x,y in zip(lp.x[:n],lp.x[n:])]
    dual=[F(float(x)).limit_denominator(100000)for x in lp.eqlin.marginals]
    assert all(dotf(row,coeff)==1 for row in Md)
    assert all(abs(dotf(col,dual))<=1 for col in Md.T)
    optimum=sum(abs(x)for x in coeff)
    assert optimum==sum(dual)
    assert sum(coeff)==1
    assert sum(x*int(weights[j])for x,j in zip(coeff,ids))==0
    if d>lowest:
        bound=F(d+lowest,d-lowest);assert optimum>=bound
    pareto={str(d):str(optimum)}
    for wmax in range(d+1,9):
        jj=np.where(weights<=wmax)[0];Mp=M[:,jj];z=len(jj)
        fit=linprog(np.ones(2*z),A_eq=np.c_[Mp,-Mp],b_eq=np.ones(25),bounds=(0,None),method='highs')
        assert fit.success
        cc=[F(float(x-y)).limit_denominator(100000)for x,y in zip(fit.x[:z],fit.x[z:])]
        dd=[F(float(x)).limit_denominator(100000)for x in fit.eqlin.marginals]
        assert all(dotf(row,cc)==1 for row in Mp) and all(abs(dotf(col,dd))<=1 for col in Mp.T)
        value=sum(abs(a)for a in cc);assert value==sum(dd)
        assert value<=F(pareto[str(wmax-1)])
        pareto[str(wmax)]=str(value)
    return dict(representative=l,min_logical_cells=lowest,max_transparent_cells=d,pareto=pareto,
                coeffs={str(int(reps[j])):str(a)for j,a in zip(ids,coeff)if a},
                min_l1=str(optimum),dual=[str(x)for x in dual],lower_nonexistence_left_null=lower_obs)

def symp_basis(R,classes):
    rem=set(classes);out=[];comm=[]
    while len(out)<int(np.log2(len(R)*0+len(classes)+1)//2):
        x=min(rem,key=lambda q:(oc.cellweight(q),q))
        z=min((q for q in rem if oc.dot(x,q)),key=lambda q:(oc.cellweight(q),q))
        out.append([x,z]);rem={q for q in rem if q not in (x,z) and not oc.dot(x,q) and not oc.dot(z,q)}
    assert all(oc.dot(x,z) for x,z in out)
    assert all(not oc.dot(a,b) for p,q in it.combinations(out,2) for a,b in it.product(p,q))
    return out

def main():
    rows=[];basis_example=None
    # Precompute syndrome mask groups once.
    by=collections.defaultdict(list)
    for x in range(1<<16):by[oc.synd(x)].append(x)
    for U,R,signs in all_codes():
        normal={x for s in (0,*U)for x in by[s]}
        rest=normal-set(R);classes=[]
        while rest:
            l=min(rest,key=lambda q:(oc.cellweight(q),q));classes.append(l)
            rest-={l^s for s in R}
        assert len(classes)==(3 if len(U)==1 else 15)
        cases=[solve_class(l,R)for l in classes]
        summar=collections.Counter((c['min_logical_cells'],c['max_transparent_cells'],c['min_l1'])for c in cases)
        rows.append(dict(omission=list(U),stabilizers=len(R),classes=len(classes),summary={str(k):n for k,n in sorted(summar.items())},cases=[{k:c[k]for k in ("representative","min_logical_cells","max_transparent_cells","min_l1","pareto")}for c in cases]))
        if basis_example is None and len(U)==3:
            basis_example=dict(omission=list(U),basis=symp_basis(R,classes),R=R)
        print(U,dict(summar),flush=True)
    examples=json.loads(Path(__file__).with_name('transparent_examples.json').read_text())
    count_examples=0
    for U,R,_ in all_codes():
        for key in ('edge','theta'):
            record=examples[key]
            if list(U)!=record['omission']:continue
            for c in record['cases']:
                l=c['representative'];d=c['max_transparent_cells'];lowest=c['min_logical_cells']
                reps=[l^s for s in R];ids=[q for q in reps if oc.cellweight(q)<=d]
                coeff={int(k):F(v)for k,v in c['coeffs'].items()}
                dual=list(map(F,c['dual']))
                assert set(coeff)<=set(ids)
                assert all(sum(a*(-1)**oc.dot(e,q)for q,a in coeff.items())==1 for e in E)
                assert all(abs(sum(a*(-1)**oc.dot(e,q)for e,a in zip(E,dual)))<=1 for q in ids)
                assert sum(abs(a)for a in coeff.values())==sum(dual)==F(c['min_l1'])
                w=list(map(F,c['lower_nonexistence_left_null']))
                assert sum(w)!=0 and all(sum(a*(-1)**oc.dot(e,q)for e,a in zip(E,w))==0 for q in reps if oc.cellweight(q)<d)
                count_examples+=1
    assert count_examples==18
    aggregate=collections.Counter((c['min_logical_cells'],c['max_transparent_cells'],c['min_l1'])for r in rows for c in r['cases'])
    pareto_aggregate=collections.Counter(str((c['max_transparent_cells'],tuple(c['pareto'].values())))for r in rows for c in r['cases'])
    assert len(rows)==49 and sum(aggregate.values())==483
    out=dict(codes=49,logical_classes=483,aggregate={str(k):n for k,n in sorted(aggregate.items())},
             rows=rows,pareto_aggregate=dict(sorted(pareto_aggregate.items())),theta_example=basis_example,frozen_primal_dual_and_lower_certificates=count_examples,operator_convention='L_rep=L times signed stabilizer with same logical restriction')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':main()
