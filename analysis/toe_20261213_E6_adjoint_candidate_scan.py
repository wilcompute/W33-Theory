"""Scan exact adjoint-vacuum family for Higgs adjoint lifting and DT tuning."""
from pathlib import Path
src=Path(__file__).with_name('toe_20261213_E6_adjoint_exact_vacuum.py').read_text()
exec(src.split('\n# Choose modest')[0])
candidates=rows.copy()
# Rational tensor basis.
pairs=list(it.combinations_with_replacement(range(27),2));idx2={p:i for i,p in enumerate(pairs)}
D3=sp.MutableSparseMatrix(27,378,{})
for (a0,b0,c0),w0 in d.items():
 if b0<=c0:D3[a0,idx2[b0,c0]]=w0*(1+(b0!=c0))
Z=np.array(sp.Matrix.hstack(*D3.nullspace()),float);assert Z.shape==(378,351)
G0=np.array([1+(i!=j) for i,j in pairs]);GG=Z.T@(G0[:,None]*Z)
cart=[sm[6],sm[7],sm[10],sm[11]]
wt=[tuple(int(M[i,i]) for M in cart) for i in range(27)]
wp=[tuple(a+b for a,b in zip(wt[i],wt[j])) for i,j in pairs]
wz=[wp[np.flatnonzero(Z[:,j])[0]] for j in range(351)]
weights=wt+wz;weights=weights+[tuple(-x for x in w) for w in weights]
groups=defaultdict(list)
for i,w in enumerate(weights):groups[w].append(i)
src=Path(__file__).with_name('toe_20261213_E6_adjoint_Hessian_splitting.py').read_text()
# Use same exact homogeneous basis as earlier, but no expensive symbolic Schur.
exec(src[src.index('# Weight-homogeneous adjoint basis'):src.index('# Coupling alpha')])
L=np.array([np.array(T,float) for T in LB]);ga=np.array(GA.inv(),float)
ur=Counter({(0,0,0,0):4})
for T in sm:
 if T.is_diagonal():continue
 ww={tuple(x-y for x,y in zip(wt[i],wt[j])) for i,j in T.todok()};ur[next(iter(ww))]+=1
br=Counter(aw);br.subtract(ur)
from scipy.linalg import block_diag,eig
bylast=defaultdict(list)
for (i,j,k),w0 in d.items():bylast[k].append((i,j,float(w0)))
S=np.array([np.array(T,float) for T in sing351]);vs=np.array([np.array(T,float).ravel() for T in sing])
def JH(X):
 HD=np.zeros((378,378))
 for c0,f0 in zip(*np.nonzero(X)):
  for a0,b0,sg in bylast[c0]:
   for d0,e0,tg in bylast[f0]:
    HD[idx2[tuple(sorted((a0,d0)))],idx2[tuple(sorted((b0,e0)))]]+=sg*tg*X[c0,f0]
 return Z.T@HD@Z
JHs=np.array([JH(T) for T in S])
def Ccross(v):
 C=np.zeros((27,378))
 for j,(a0,b0) in enumerate(pairs):
  C[a0,j]+=2*v[b0]
  if a0!=b0:C[b0,j]+=2*v[a0]
 return C@Z
def UC(X,dual):
 R=L.transpose(0,2,1) if dual else L
 R=R@X+X@R.transpose(0,2,1)
 return Z.T@(G0[:,None]*R[:,tuple(i for i,j in pairs),tuple(j for i,j in pairs)].T)
UCs=np.array([[UC(T,k) for T in S] for k in [True,False]])
HN0=sum((float(vs[0,j])*np.array(C3[j],float) for j in range(27)),np.zeros((27,27)))
def pencil(row):
 alpha,beta,u2,u4=map(float,map(sp.Rational,[row['alpha'],row['beta'],row['u2'],row['u4']]))
 a2,b2,m0,M0,l0,r0,t0=map(float,map(sp.Rational,row['values']))
 if min(m0,M0)<=0:return None
 v=np.sqrt(a2)*vs[0];co=np.array([np.sqrt(b2),0,u2,0,u4]);X=np.einsum('i,ijk->jk',co,S)
 AA=np.array(l0*np.array(H0[0],float)+r0*np.array(H0[1],float)+t0*np.array(H0[2],float))
 C=Ccross(v);D=np.array([AA[i,i]+AA[j,j] for i,j in pairs])
 mix=np.block([[m0*np.eye(27)+alpha*AA,C],[C.T,M0*GG+beta*Z.T@((D*G0)[:,None]*Z)]])
 Hs=block_diag(2*X,np.einsum('i,ijk->jk',co,JHs))
 H=np.block([[Hs,mix],[mix,Hs]])
 U=np.vstack([np.vstack([alpha*(L.transpose(0,2,1)@v).T,beta*np.einsum('i,ijk->jk',co,UCs[0])]),np.vstack([alpha*(L@v).T,beta*np.einsum('i,ijk->jk',co,UCs[1])])])
 H-=U@ga@U.T
 H1=block_diag(np.sqrt(a2)*HN0,np.zeros((351,351)),np.sqrt(a2)*HN0,np.zeros((351,351)))
 return H,H1
def roots(H,H1,w):
 i=groups[w];j=groups[tuple(-x for x in w)];A=H[np.ix_(i,j)];C=H1[np.ix_(i,j)]
 u,s0,_=np.linalg.svd(np.hstack([A,C]),full_matrices=False);r=sum(s0>1e-8)
 _,s1,v=np.linalg.svd(np.vstack([A,C]),full_matrices=False)
 if r!=sum(s1>1e-8):return []
 E=u[:,:r].T@A@v[:r].T;F=u[:,:r].T@C@v[:r].T
 es=eig(E,-F,right=False)
 return [complex(z) for z in es if np.isfinite(z) and abs(z)>1e-7]
def phys(H,w):
 i=groups[w];j=groups[tuple(-x for x in w)]
 return len(i)-np.linalg.matrix_rank(H[np.ix_(i,j)],tol=1e-8)-br[w]
results=[]
for row in candidates:
 p=pencil(row)
 if p is None:continue
 H,H1=p
 rd=roots(H,H1,(0,0,1,3));rt=roots(H,H1,(1,0,0,-2))
 ad=[int(phys(H+H1,w)) for w in [(2,-1,0,0),(0,0,2,0)]]
 good=[]
 for z in rd:
  if min([abs(z-t) for t in rt]+[100])>1e-5:
   q=H+z*H1
   good.append(dict(root=[z.real,z.imag],physical_doublet=int(phys(q,(0,0,1,3))),physical_triplet=int(phys(q,(1,0,0,-2))),physical_total=int(sum(phys(q,w) for w in groups))))
 results.append(dict(candidate=row,adjoint_nullities=ad,doublet_roots=[[z.real,z.imag] for z in rd],triplet_roots=[[z.real,z.imag] for z in rt],split_candidates=good))
 if good or ad!=[1,1]:print(results[-1],flush=True)
out=dict(number_candidates=len(results),rows=results,scope='Numerical scan of rational F-flat equal-real adjoint candidates constructed by linear singlet equations, positive m,M. Full numeric Schur pencil per Cartan block; not an exact rank certificate, candidates require verification. No full parameter classification.')
print('summary',len(results),sum(bool(r['split_candidates']) for r in results),sum(r['adjoint_nullities']!=[1,1] for r in results),flush=True)
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_E6_adjoint_candidate_scan.json').write_text(json.dumps(out,indent=2))
