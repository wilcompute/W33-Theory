"""Matrix-group variational metric control and gauge-orbit obstruction.
Temporal congruence gauge, not Einstein gravity. Local graph truncation
not invariant under the full congruence group.
"""
import numpy as np,itertools as it
from scipy.linalg import sqrtm,expm
rng=np.random.default_rng(12879)
for n in [4,5,7,9]:
 e=np.ones(n);I=np.eye(n)
 # Lie algebra A1=0, exact infinitesimal action dG=A^T G+G A.
 E=[np.outer(I[i],I[j]-I[i]) for i,j in it.permutations(range(n),2)]
 X=rng.normal(size=(n,n));G=X.T@X+I
 L=np.stack([(A.T@G+G@A).flatten() for A in E],axis=1)
 rank=np.linalg.matrix_rank(L)
 assert rank==n*(n+1)//2-1
 assert all(abs(e@(A.T@G+G@A)@e)<1e-9 for A in E)
 # Explicit finite orbit equivalence if e^T G e equals e^T H e.
 X=rng.normal(size=(n,n));H=X.T@X+I;H*= (e@G@e)/(e@H@e)
 S=sqrtm(G);T=sqrtm(H);u=T@e;v=S@e
 d=u-v;O=I-2*np.outer(d,d)/(d@d)
 M=np.linalg.solve(S,O@T)
 assert np.allclose(M@e,e) and np.allclose(M.T@G@M,H)
 # If orientation-preserving is required, compose O with reflection
 # in any vector orthogonal to v (leaves v fixed).
 # D_t G=dotG-A^T G-G A, connection A'=M^-1 A M+M^-1 dotM.
 A=sum(rng.normal()*a for a in E);J=sum(rng.normal()*a for a in E);dM=M@J
 dG=rng.normal(size=(n,n));dG=dG+dG.T
 G1=M.T@G@M;dG1=dM.T@G@M+M.T@dG@M+M.T@G@dM
 A1=np.linalg.solve(M,A@M+dM)
 DG=dG-A.T@G-G@A;DG1=dG1-A1.T@G1-G1@A1
 assert np.allclose(DG1,M.T@DG@M)
 # invariant kinetic L=1/4 tr((G^-1 DG)^2)
 def kin(G,D):return np.trace(np.linalg.solve(G,D)@np.linalg.solve(G,D))/4
 assert np.allclose(kin(G,DG),kin(G1,DG1))
 # A variation gives tr(G^-1 DG deltaA)=0 for every row-null deltaA.
 # The annihilator is matrices with all rows equal (trace pairing);
 # hence G^-1 DG=e u^T. Symmetry of DG => u proportional G e.
 # Only the scalar e^T G e carries a gauge-invariant kinetic mode.
 V=np.array([np.trace(np.linalg.solve(G,DG)@a) for a in E])
 assert np.linalg.norm(V)>0
 print('N',n,'SPD dim',n*(n+1)//2,'orbit rank',rank,'stabilizer',len(E)-rank)
 # Local directed nearest-neighbor cycle directions don't close:
 A=E[0];a=np.outer(I[0],I[1]-I[0]);b=np.outer(I[1],I[2]-I[1])
 c=a@b-b@a
 assert np.array_equal(c,np.outer(I[0],I[2]-I[1]))
 assert c[0,2]!=0
print('PASS exact temporal congruence variational model; full group gauges away all but one metric invariant')
