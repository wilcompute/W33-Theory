"""Five anomaly-free Weyl charge species: onsite quartic symmetric mirror-gapping comparator."""
import numpy as np, scipy.sparse as sp, scipy.linalg as la
from scipy.sparse.linalg import eigsh, LinearOperator
import itertools,json,math
from sympy import Matrix,ZZ
from sympy.matrices.normalforms import smith_normal_form
q=np.array([-9,-5,-1,7,8]);assert q.sum()==(q**3).sum()==0
moves=[]
for d in itertools.product(range(-2,3),repeat=5):
 if 0<sum(map(abs,d))<=4 and sum(map(abs,d))%2==0 and np.dot(q,d)==0 and next(x for x in d if x)<0:moves.append(d)
assert len(moves)==5
S=smith_normal_form(Matrix(moves),domain=ZZ)
smith=[abs(int(S[i,i])) for i in range(5)]
assert smith==[1,1,1,2,0]
N=1024;states=np.arange(N);bits=(states[:,None]>>np.arange(10))&1
Q=bits@np.repeat(q,2);parity=bits.sum(axis=1)%2
def annih(j):
 cols=states[bits[:,j]==1];rows=cols^(1<<j);sign=np.array([(-1)**(int(x & ((1<<j)-1)).bit_count()) for x in cols])
 return sp.csr_matrix((sign,(rows,cols)),shape=(N,N),dtype=complex)
c=[annih(j) for j in range(10)]
def singlet(i,j):return c[2*i]@c[2*j+1]-c[2*i+1]@c[2*j]
def pair(i):return c[2*i+1]@c[2*i]
def hop(i,j):return sum((c[2*i+s].conj().T@c[2*j+s] for s in range(2)),sp.csr_matrix((N,N)))
Os=[singlet(0,1)@pair(3),hop(3,0)@pair(4),pair(2).conj().T@singlet(0,3),pair(1).conj().T@singlet(0,2),pair(2)@singlet(1,3)]
Pdest=[];Psign=[]
for n in states:
 y=int(n);s=1
 for i in range(5):
  d=(n>>(2*i))&3
  if d in (0,3):y^=3<<(2*i);s*=(-1 if d==3 else 1)
 Pdest.append(y);Psign.append(s)
PH=sp.csr_matrix((Psign,(Pdest,states)),shape=(N,N),dtype=complex)
def maxabs(A):return float(np.max(abs(A.data))) if sp.issparse(A) and A.nnz else (float(np.max(abs(A))) if not sp.issparse(A) else 0.)
sz=sp.diags((bits[:,0::2]-bits[:,1::2]).sum(axis=1)/2)
plus=sum((c[2*i].conj().T@c[2*i+1] for i in range(5)),sp.csr_matrix((N,N)))
qmat=sp.diags(Q)
terms=[];phsign=[];symerr=[]
for O in Os:
 a=PH@O@PH.conj().T
 s=1 if maxabs(a-O.conj().T)<1e-12 else -1
 assert maxabs(a-s*O.conj().T)<1e-12
 phsign.append(s)
 T=(O+O.conj().T) if s==1 else 1j*(O-O.conj().T)
 terms.append(T)
 symerr.extend([maxabs(T@qmat-qmat@T),maxabs(T@sz-sz@T),maxabs(T@plus-plus@T),maxabs(PH@T@PH.conj().T-T)])
assert max(symerr)<1e-12
# choose generic supplied nonzero coefficients (exact rational) to avoid accidental degeneracy
weights=[1,1,1,1,1]
# Sixth-order PH-invariant imaginary term: spectator even density is PH-odd.
N4=sp.diags(bits[:,8]+bits[:,9]-1)
T6=1j*N4@(Os[0]-Os[0].conj().T)
assert maxabs(T6@qmat-qmat@T6)<1e-12 and maxabs(T6@plus-plus@T6)<1e-12 and maxabs(PH@T6@PH.conj().T-T6)<1e-12
Hint=sum((w*T for w,T in zip(weights,terms)),sp.csr_matrix((N,N),dtype=complex))
quarticHint=Hint.copy();Hint=Hint+T6
def spec_atomic(G):
 H=Hint+sp.diags(G*Q**2)
 alllevels=[]
 for charge in sorted(set(Q)):
  for p in [0,1]:
   ix=np.flatnonzero((Q==charge)&(parity==p))
   if not len(ix):continue
   vals,vs=np.linalg.eigh(H[ix][:,ix].toarray())
   for k,v in enumerate(vals):alllevels.append((float(v),int(charge),p,k))
 alllevels.sort()
 ix=np.flatnonzero((Q==alllevels[0][1])&(parity==alllevels[0][2]))
 vals,vs=np.linalg.eigh(H[ix][:,ix].toarray())
 psi=np.zeros(N,complex);psi[ix]=vs[:,0]
 occ=np.array([np.vdot(psi,bits[:,j]*psi).real for j in range(10)])
 spin=np.linalg.norm(plus@psi);ph=abs(np.vdot(psi,PH@psi))
 return H,psi,alllevels,occ,spin,ph
G=2.
H,psi,levels,occ,spin,ph=spec_atomic(G)
assert levels[0][1:3]==(0,0) and levels[1][0]-levels[0][0]>1e-3
assert np.max(abs(occ-.5))<1e-10
assert spin<1e-10 and abs(ph-1)<1e-10
# exact atomic spectral Green functions for every flavor/spin
E0=levels[0][0];green=[];minExc=1e9
for j in range(10):
 out=[]
 for side,op in [(1,c[j].conj().T),(-1,c[j])]:
  vec=op@psi;ix=np.flatnonzero((Q==side*np.repeat(q,2)[j])&(parity==1))
  vals,vs=np.linalg.eigh(H[ix][:,ix].toarray());d=vals-E0;w=abs(vs.conj().T@vec[ix])**2
  minExc=min(minExc,float(np.min(d[w>1e-10])))
  out.append((d,w))
 dp,wp=out[0];dm,wm=out[1]
 zero=-np.dot(wp,1/dp)+np.dot(wm,1/dm)
 assert abs(zero)<1e-11
 slope=np.dot(wp,1/dp**2)+np.dot(wm,1/dm**2)
 vv=[]
 for om in [.001,.01,.1,1]:
  f=np.dot(wp,1/(1j*om-dp))+np.dot(wm,1/(1j*om+dm))
  vv.append([om,float(f.real),float(f.imag)])
 green.append(dict(mode=j,zero=float(zero),slope=float(slope),spectral=vv,additionWeight=float(wp.sum()),removalWeight=float(wm.sum())))
# neutral singlet occupancy graph and actual singlet Hamiltonian
neutral=np.flatnonzero((Q==0)&(parity==0))
nv=bits.reshape(N,5,2).sum(axis=2)
singlets=[];occupancies=[]
for n in sorted(set(tuple(x) for x in nv[neutral])):
 ix=np.flatnonzero((Q==0)&(parity==0)&np.all(nv==n,axis=1)&(sz.diagonal()==0))
 if not len(ix):continue
 splus=plus[:,ix].toarray();mat=splus.conj().T@splus
 vals,vs=np.linalg.eigh(mat);ks=np.flatnonzero(abs(vals)<1e-10)
 assert len(ks)==1
 v=np.zeros(N,complex);v[ix]=vs[:,ks[0]];singlets.append(v);occupancies.append(n)
B=np.column_stack(singlets);Hsing=B.conj().T@(H@B);Hs=np.linalg.eigvalsh(Hsing)
# two-cell effective second order energy shift for arbitrary states of fresh free cell B.
# H0=H_A⊗I_B, T= sum c_A† parity_A ⊗ c_B + parity_A c_A ⊗ c_B†, ordering convention.
PA=sp.diags(1-2*parity)
# T acting on |psi>⊗|state>: coefficients v_l on A, and operators B_l.
vecA=[];opsB=[]
for j in range(10):
 vecA.extend([c[j].conj().T@(PA@psi),PA@(c[j]@psi)]);opsB.extend([c[j],c[j].conj().T])
# compute R_A=(H_A-E0)^-1 on charge sectors only.
RA=[]
for k,v in enumerate(vecA):
 ch=int(np.repeat(q,2)[k//2])*(1 if k%2==0 else -1)
 ix=np.flatnonzero((Q==ch)&(parity==1))
 out=np.zeros(N,complex);out[ix]=np.linalg.solve(H[ix][:,ix].toarray()-E0*np.eye(len(ix)),v[ix]);RA.append(out)
M=np.array([[np.vdot(v,r) for r in RA] for v in vecA])
K2=sp.csr_matrix((N,N),dtype=complex)
for i,j in itertools.product(range(20),repeat=2):
 if abs(M[i,j])>1e-14:K2-=M[i,j]*(opsB[i].conj().T@opsB[j])
shift=K2.diagonal().mean().real
k2def=maxabs(K2-shift*sp.eye(N))
assert k2def<1e-10
# Fourth-order resolvent on neighbor, independent of finite hopping approximation.
# R_A projected to excited states in all charge sectors, Vectors grouped by charge/parity.
RAop=[]
for j in range(10): RAop.extend([c[j].conj().T@PA,PA@c[j]])
words=[];W=[]
for j,i in itertools.product(range(20),repeat=2):
 bb=opsB[j]@opsB[i]
 if bb.nnz==0:continue
 aa=RAop[j]@RA[i]
 if np.linalg.norm(aa)<1e-13:continue
 words.append(bb);W.append(aa)
W=np.stack(W,axis=1);RW=np.zeros_like(W)
for ch in sorted(set(Q)):
 ix=np.flatnonzero((Q==ch)&(parity==0))
 if not len(ix) or np.max(abs(W[ix]))<1e-13:continue
 vals,vs=np.linalg.eigh(H[ix][:,ix].toarray());ds=vals-E0;rr=np.zeros(len(ds));rr[ds>1e-10]=1/ds[ds>1e-10]
 RW[ix]=vs@(rr[:,None]*(vs.conj().T@W[ix]))
G4=W.conj().T@RW
K4=sp.csr_matrix((N,N),dtype=complex);paircount=0
for i,j in np.argwhere(abs(G4)>1e-13):
 K4-=G4[i,j]*(words[i].conj().T@words[j]);paircount+=1
B2=sp.csr_matrix((N,N),dtype=complex);NB=np.array(RA).conj()@np.array(RA).T
for i,j in np.argwhere(abs(NB)>1e-14):B2+=NB[i,j]*(opsB[i].conj().T@opsB[j])
K4+=(-shift)*B2
assert maxabs(K4-K4.conj().T)<1e-10
r4=[maxabs(K4@qmat-qmat@K4),maxabs(K4@plus-plus@K4),maxabs(PH@K4@PH.conj().T-K4),maxabs(K4.imag)]
assert max(r4)<1e-9
lev4=[]
for ch in sorted(set(Q)):
 for p in [0,1]:
  ix=np.flatnonzero((Q==ch)&(parity==p))
  if not len(ix):continue
  vals=np.linalg.eigvalsh(K4[ix][:,ix].toarray())
  for k,v in enumerate(vals):lev4.append((float(v),int(ch),p))
lev4.sort()
assert abs(lev4[1][0]-lev4[0][0])<1e-9
fourth=dict(wordCount=len(words),nonzeroGram=paircount,symmetryResidual=r4,firstLevels=lev4[:20],gap=lev4[1][0]-lev4[0][0])

# Sixth-order split of K4 ground doublet: only A6 can split this Kramers pair.
# Other folded Feshbach terms contain at most four neighbor fermion operators
# and obey the same PH/spin/gauge symmetries, so are K invariant and scalar in pair.
ix=np.flatnonzero((Q==0)&(parity==0))
vals,vs=np.linalg.eigh(K4[ix][:,ix].toarray())
assert abs(vals[0]-vals[1])<1e-12
ground4=np.zeros((N,2),complex);ground4[ix]=vs[:,:2]
Rfull=sp.lil_matrix((N,N),dtype=complex)
for ch in sorted(set(Q)):
 for p in [0,1]:
  jj=np.flatnonzero((Q==ch)&(parity==p))
  if not len(jj):continue
  ev,uu=np.linalg.eigh(H[jj][:,jj].toarray());d=ev-E0;rr=np.zeros(len(d));rr[d>1e-10]=1/d[d>1e-10]
  Rfull[np.ix_(jj,jj)]=(uu*rr)@uu.conj().T
Rfull=Rfull.tocsr()
def Tfull(vec):
 # Array is indexed A row, B column.
 out=np.zeros_like(vec)
 for Aop,Bop in zip(RAop,opsB):
  w=Aop@vec
  out+=(Bop@w.T).T
 return out
V=[]
for j in range(2):
 w=np.outer(psi,ground4[:,j])
 for k in range(3):
  w=Tfull(w)
  if k<2:w=Rfull@w
 V.append(w)
A6=np.array([[np.vdot(v,Rfull@w) for w in V] for v in V])
eig6=np.linalg.eigvalsh(A6);split6=eig6[1]-eig6[0]
sixth=dict(A6Real=A6.real.tolist(),A6Imag=A6.imag.tolist(),rawEigenvalues=eig6.tolist(),leadingGapCoefficient=float(split6),hermiticity=float(np.max(abs(A6-A6.conj().T))))

# Exact Gaussian-integer neutral matrix characteristic polynomial; rigorous charged Gershgorin lower bound.
import sympy as sym
NN=H[neutral][:,neutral].toarray()
assert np.max(abs(NN.real-np.rint(NN.real)))<1e-12 and np.max(abs(NN.imag-np.rint(NN.imag)))<1e-12
NNexact=sym.Matrix([[int(round(z.real))+sym.I*int(round(z.imag)) for z in row] for row in NN])
p=sym.factor(NNexact.charpoly().as_expr());x=list(p.free_symbols)[0]
assert sym.expand(p-(x*x-2)**6*(x*x-8)*(x+2)*x*(x*x-2*x-4))==0
off=(abs(Hint.real)+abs(Hint.imag)).sum(axis=1).A1
assert np.max(abs(off-np.rint(off)))<1e-12
rowMax=int(np.max(off));rowOne=int(np.max(off[abs(Q)==1]))
assert 2-rowOne>=-2 and 8-rowMax>=-2
odd0=np.flatnonzero((Q==0)&(parity==1))
assert H[odd0][:,odd0].nnz==0
atomicCert=dict(neutralEvenPolynomial=str(p),maxIntegerRowSum=rowMax,chargeOneIntegerRowSum=rowOne,oddNeutralDim=len(odd0))

print(json.dumps(dict(atomicCertificate=atomicCert,neighborSixthOrder=sixth,neighborFourthOrder=fourth,charges=q.tolist(),moves=moves,smith=smith,particleHoleSigns=phsign,symmetryResidual=max(symerr),atomic=dict(G=G,firstLevels=levels[:25],gap=levels[1][0]-E0,occupations=occ.tolist(),spinRaisingNorm=spin,particleHoleOverlap=ph,neutralOccupancy=[list(map(int,x)) for x in occupancies],singletMatrixReal=Hsing.real.tolist(),singletMatrixImag=Hsing.imag.tolist(),singletEnergies=Hs.tolist(),minChargedProbeGap=minExc,green=green),neighborSecondOrder=dict(energyShift=shift,scalarResidual=k2def)),indent=2))