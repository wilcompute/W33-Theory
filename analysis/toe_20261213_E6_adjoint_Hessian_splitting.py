"""Adjoint Schur completion of full exceptional Higgs Hessian, exact doublet tuning."""
from pathlib import Path
src=Path(__file__).with_name('toe_20261213_E6_adjoint_exact_vacuum.py').read_text()
exec(src.split('\nout=dict')[0])
assert AA==sp.zeros(27) and al0==-be0 and m0==M0==2
# Reuse exact prior Hessian construction with updated VEVs, masses, no adjoint yet.
src=Path(__file__).with_name('toe_20261213_E6_SM_full_Hessian.py').read_text()
exec(src[src.index('# Construct rational basis'):src.index('\nrows=[]')].replace('[[sp.eye(27),C],[C.T,GG]]','[[m0*sp.eye(27),C],[C.T,M0*GG]]'))
# Weight-homogeneous adjoint basis; exact Lie dimension.
WL=defaultdict(list)
for L in lie:
 dd=defaultdict(dict)
 for (i,j),z0 in L.todok().items():
  w=tuple(x-y for x,y in zip(wt[i],wt[j]));dd[w][27*i+j]=z0
 for w,es in dd.items():WL[w].append(sp.SparseMatrix(729,1,{(i,0):z0 for i,z0 in es.items()}))
LB=[];aw=[]
for w,vs in WL.items():
 for x in sp.Matrix.hstack(*vs).columnspace():LB.append(x.reshape(27,27));aw.append(w)
assert len(LB)==78
GA=sp.Matrix(78,78,lambda i,j:sp.trace(LB[i]*LB[j]))
assert GA.det()!=0
# Coupling alpha=+g,beta=-g. At A=0 source cancels at this VEV
# for any g; divide out g in cross Hessian.
assert all(sp.simplify((vv.T*L*vv)[0]-sp.trace(xx*rep(L,xx)))==0 for L in LB)
def coords(X):return sp.Matrix([X[i,j] for i,j in pairs])
CU=[];CD=[]
for L in LB:
 CU.append((L.T*vv).col_join(-Z.T*G0*coords(rep(L.T,xx))))
 CD.append((L*vv).col_join(-Z.T*G0*coords(rep(L,xx))))
U=sp.Matrix.hstack(*CU).col_join(sp.Matrix.hstack(*CD))
for i,j in U.todok():assert all(a+b==0 for a,b in zip(weights[i],aw[j]))
# exact Schur H_eff = H_old - t U GA^-1 U^T, t=g²/mu.
# Cache nonzero block correction, preserving weight structure.
ag=defaultdict(list)
for i,w in enumerate(aw):ag[w].append(i)
blocks={}
for w,inds in groups.items():
 opp=tuple(-x for x in w);js=groups[opp]
 ai=ag.get(opp,[]);aj=ag.get(w,[])
 D=sp.zeros(len(inds),len(js))
 if ai:
  D=U.extract(inds,ai)*GA.extract(aj,ai).inv()*U.extract(js,aj).T
 blocks[w]=(inds,js,D.applyfunc(sp.simplify))
# Broken orbit weight counts.
ur=Counter({(0,0,0,0):4})
for L in sm:
 if L.is_diagonal():continue
 ww={tuple(x-y for x,y in zip(wt[i],wt[j])) for i,j in L.todok()};ur[next(iter(ww))]+=1
br=Counter(aw);br.subtract(ur);assert sum(br.values())==66
selfH=sp.diag(2*xx+HN,HJ);Hfull=sp.BlockMatrix([[selfH,Hmix],[Hmix,selfH]]).as_explicit()
# Use numeric block eigensystems for candidate roots of pencil, quotient by
# constant gauge nullspace. Exact rank at rational candidate via field.
from scipy.linalg import eig
def exactrank(A):return DomainMatrix.from_Matrix(A).convert_to(K).rank()
def nr(A):return np.array(A,float)
def roots(w):
 i,j,D=blocks[w];B=Hfull.extract(i,j);A=nr(B);C=nr(D)
 # quotient gauge directions by SVD of stacked row/col span
 u,s0,_=np.linalg.svd(np.hstack([A,C]),full_matrices=False);r=sum(s0>1e-9)
 _,s1,v=np.linalg.svd(np.vstack([A,C]),full_matrices=False);r1=sum(s1>1e-9)
 assert r==r1
 E=u[:,:r].T@A@v[:r].T;F0=u[:,:r].T@C@v[:r].T
 es=eig(E,F0,right=False)
 return sorted(float(z.real) for z in es if np.isfinite(z) and abs(z.imag)<1e-7 and abs(z.real)>1e-8)
double=(0,0,1,3);trip=(1,0,0,-2)
rd=roots(double);rt=roots(trip)
print('doublet roots',rd,'triplet roots',rt,flush=True)
# test t=1/16 and each rational doublet root using exact ranks
tests=[sp.Rational(1,16)]
for x in rd:
 y=sp.Rational(x).limit_denominator(100000)
 if abs(float(y)-x)<1e-8 and y not in tests:tests.append(y)
rows=[]
for t0 in tests:
 phys={};rank0=0
 for w,(i,j,D) in blocks.items():
  B=Hfull.extract(i,j)-t0*D
  r=exactrank(B);rank0+=r
  n=len(i)-r-br[w]
  assert n>=0
  if n:phys[str(w)]=n
 row=dict(t=str(t0),full_Hessian_rank=rank0+78,physical_massless_dimension=sum(phys.values()),physical_weights=phys)
 rows.append(row);print(row,flush=True)
out=dict(doublet_pencil_roots=rd,triplet_pencil_roots=rt,rows=rows,adjoint_zero_VEV=True,full_dimension=834,scope='Exact adjoint Schur complement at algebraic F/D-flat vacuum, alpha=-beta=g, mu nonzero, t=g²/mu; lambda27=1. Numerical pencil candidate discovery, rational candidates exact rank. No claim all possible parameter choices classified; no physical light-Higgs Yukawa or proton decay analysis.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_adjoint_Hessian_splitting.json').write_text(json.dumps(out,indent=2))
