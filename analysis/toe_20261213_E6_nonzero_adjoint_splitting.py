"""Nonzero adjoint SM vacuum and doublet/triplet pencil."""
from pathlib import Path
src=Path(__file__).with_name('toe_20261213_E6_adjoint_exact_vacuum.py').read_text().split('\nout=dict')[0]
src=src.replace("row=min(rows,key=lambda x:sum(len(y) for y in x['values']))","row=min([x for x in rows if any(sp.Rational(y)!=0 for y in x['values'][4:]) and all(sp.Rational(y)>0 for y in x['values'][:4])],key=lambda x:sum(len(y) for y in x['values']))")
exec(src)
print('nonzero representative',row,flush=True)
assert AA!=sp.zeros(27)
# Rebuild full 756-field Hessian with mass and adjoint terms.
src=Path(__file__).with_name('toe_20261213_E6_SM_full_Hessian.py').read_text()
exec(src[src.index('# Construct rational basis'):src.index('\nrows=[]')])
def coords(X):return sp.Matrix([X[i,j] for i,j in pairs])
# AA diagonal, so symmetric coordinate action diagonal.
Daa=sp.diag(*[AA[i,i]+AA[j,j] for i,j in pairs])
Hmix=sp.BlockMatrix([[m0*sp.eye(27)+al0*AA,C],[C.T,M0*GG+be0*Z.T*G0*Daa*Z]]).as_explicit()
src=Path(__file__).with_name('toe_20261213_E6_adjoint_Hessian_splitting.py').read_text()
prefix=src[src.index('# Weight-homogeneous adjoint basis'):src.index('selfH=sp.diag')]
prefix=prefix.replace('assert all(sp.simplify((vv.T*L*vv)[0]-sp.trace(xx*rep(L,xx)))==0 for L in LB)','assert all(sp.simplify(mu0*sp.trace(AA*L)+al0*(vv.T*L*vv)[0]+be0*sp.trace(xx*rep(L,xx)))==0 for L in LB)')
prefix=prefix.replace('(L.T*vv).col_join(-Z.T*G0*coords(rep(L.T,xx)))','(al0*L.T*vv).col_join(be0*Z.T*G0*coords(rep(L.T,xx)))').replace('(L*vv).col_join(-Z.T*G0*coords(rep(L,xx)))','(al0*L*vv).col_join(be0*Z.T*G0*coords(rep(L,xx)))')
exec(prefix)
from scipy.linalg import eig
S0=sp.diag(2*xx,HJ);H0=sp.BlockMatrix([[S0,Hmix],[Hmix,S0]]).as_explicit()
S1=sp.diag(HN,sp.zeros(351));H1=sp.diag(S1,S1)
def exactrank(B,field=K):return DomainMatrix.from_Matrix(B).convert_to(field).rank()
def pencil(w):
 i,j,D=blocks[w];return H0.extract(i,j)-D/mu0,H1.extract(i,j)
def roots(w):
 A,C=map(lambda v:np.array(v,float),pencil(w))
 u,s0,_=np.linalg.svd(np.hstack([A,C]),full_matrices=False);r=sum(s0>1e-9)
 _,s1,v=np.linalg.svd(np.vstack([A,C]),full_matrices=False);assert r==sum(s1>1e-9)
 E=u[:,:r].T@A@v[:r].T;F0=u[:,:r].T@C@v[:r].T
 es=eig(E,-F0,right=False)
 return sorted(float(z.real) for z in es if np.isfinite(z) and abs(z.imag)<1e-7 and abs(z.real)>1e-8)
double=(0,0,1,3);trip=(1,0,0,-2)
rd,rt=roots(double),roots(trip);print('nonzero adjoint roots',rd,rt,flush=True)
tests=[sp.Integer(1)]
for x in rd:
 # Candidate via rational lambda² or rational lambda. Check exact weight rank.
 y=sp.Rational(x).limit_denominator(10000)
 if abs(float(y)-x)>1e-8:
  y=sp.sign(x)*sp.sqrt(sp.Rational(x*x).limit_denominator(1000000))
 if abs(float(y)-x)<1e-8 and y not in tests:tests.append(y)
rows=[]
for lam in tests:
 field=sp.QQ.algebraic_field(sp.sqrt(a2),sp.sqrt(b2),lam)
 rank0=0;phys={}
 for w in groups:
  A,C=pencil(w);rr=exactrank(A+lam*C,field);rank0+=rr
  n=A.rows-rr-br[w];assert n>=0
  if n:phys[str(w)]=n
 rr=dict(lambda27=str(lam),full_Hessian_rank=rank0+78,physical_massless_dimension=sum(phys.values()),physical_weights=phys)
 rows.append(rr);print(rr,flush=True)
out=dict(selected=row,doublet_roots=rd,triplet_roots=rt,rows=rows,full_dimension=834,scope='Exact nonzero diagonal adjoint F/D-flat representative, full adjoint Schur complement, numerical lambda27 pencil roots and exact rational/square-root candidate tests. Not exhaustive; couplings supplied.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_nonzero_adjoint_splitting.json').write_text(json.dumps(out,indent=2))
