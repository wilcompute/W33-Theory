"""Exact rational tests on Life 0.191 cubic, with the two neutral regularity options."""
from pathlib import Path
import sympy as s,json
p=Path(__file__).resolve().parent
src=p.parent/'equal_cost_links_20270101/matter'
read=lambda n:json.loads((src/(n+'.json')).read_text())
d=read('exact')
rows={tuple(tuple(x)for x in t):s.Rational(v)for t,v in zip(d['triples'],d['modular'][0]['values'])}
dims=[4,3,3,4,4]
def Y(v,a,b):
    c=(-a-b)%5
    return s.Matrix(dims[b],dims[c],lambda j,k:sum(t*rows.get(tuple(sorted(((a,i),(b,j),(c,k)))),0) for i,t in enumerate(v)))
h=[s.Matrix(list(map(s.Rational,r['h']))) for r in read('split')]
unit=sum(h,s.zeros(4,1))
out=[]
for x in [1,2]:
    n=5-x
    for i in [0,1]:
        S=unit-h[i]
        K=Y(h[i],0,n).T.nullspace()
        assert Y(S,0,0).rank()==3
        N=sum(((j+1)*v for j,v in enumerate(K)),s.zeros(4,1))
        weak=Y(S,0,0).row_join(Y(N,n,0))
        col=Y(S,0,n).row_join(Y(N,n,n))
        L=s.Matrix.hstack(*Y(S,0,n).T.nullspace())
        leakage=[L.T*Y(v,n,n) for v in K]
        up=Y(h[i],0,(-2*x)%5)
        z=dict(x=x,omit=i,weak=weak.rank(),colour=col.rank(),up=up.rank(),N=list(map(str,N)),leak=s.Matrix.hstack(*leakage).rank())
        print(z)
        out.append(z)
Y0=Y(unit,0,0)
M=Y0.inv()*Y(s.eye(4)[:,1],0,0)
z=s.Symbol('z')
roots=s.solve(717242645*z**2+123928497*z+3824739)
reg=[h[1],((M-roots[1]*s.eye(4))*h[2]/(roots[0]-roots[1])).applyfunc(s.radsimp)]
def zero(m):return all(s.simplify(x)==0 for x in m)
cert=[]
for x in (1,2):
    n=5-x
    assert Y(h[0],0,(-2*x)%5).rank()==0
    assert Y(h[0],0,n).rank()==0 and Y(unit,0,n).rank()==3
    for i,hh in enumerate(reg):
        assert zero(Y(hh,0,0)*Y0.inv()*Y(hh,0,0)-Y(hh,0,0))
        assert Y(hh,0,0).rank()==1
        L=Y(unit-hh,0,n).T.nullspace()
        K=Y(hh,0,n).T.nullspace()
        assert (len(L),len(K))==(2,3)
        passed=False
        for v in L:
            if not all(zero(v.T*Y(k,n,n)) for k in K):continue
            assert not zero(v.T*Y(hh,0,n))
            # For all other neutral directions, follows from the direct row/column sums.
            passed=True
            cert.append(dict(x=x,regular=i,colour_kernel=list(map(str,v))))
            break
        assert passed
# Minimal change: the isolated neutral projector maps to the regular unit
# only for charged pairs. Use the same turns as Life 0.191.
fix=[]
for x in (1,2):
    n=5-x
    N=s.Matrix([1,2,3,4])
    S=unit-h[0]
    proj=Y0.inv()*Y(h[0],0,0)
    def ell(v):return (proj*v)[0]
    assert ell(S)==0 and ell(h[0])==1
    for singlet in [S,s.eye(4)[:,1]]:
        assert ell(singlet)==0
        assert Y(singlet,0,0).rank()==3
        for nv in [N,s.Matrix([s.Rational(r) for r in read('radical')['radicals'][str(n)]])]:
            weak=Y(singlet,0,0).row_join(Y(nv,n,0))
            col=Y(singlet,0,n).row_join(Y(nv,n,n))
            assert weak.rank()==3 and col.rank()==4 and zero(h[0].T*weak)
            for dest in [h[1],unit-h[0]]:
                up=Y(h[0]+ell(h[0])*dest,0,(-2*x)%5)
                # The same correction acts on the N block of the weak matrix.
                lifted_N=Y(nv,n,0)+proj[0,:].T*dest.T*Y(nv,n,0)
                corrected=Y(singlet,0,0).row_join(lifted_N)
                expected=3 if zero(dest.T*Y(nv,n,0)) else 4
                assert corrected.rank()==expected
                if nv!=N: assert expected==3
                if nv==N and dest==unit-h[0]: assert expected==4
                fix.append([x,corrected.rank(),col.rank(),up.rank()])
                assert up.rank()==(1 if dest==h[1] else 3)
    # Exact selection for the full-rank deformation and this S locus
    rn=s.Matrix([s.Rational(r) for r in read('radical')['radicals'][str(n)]])
    assert Y(unit-h[0],0,n).T.nullspace()==[rn]
    # An insertion in the other direction has no effect on the S-colour
    # block since S has zero isolated coordinate.
print('certificates',len(cert),'repair',fix)
(p/'branch.json').write_text(json.dumps(dict(samples=out,certificates=cert,repair=fix),indent=1)+'\n')
