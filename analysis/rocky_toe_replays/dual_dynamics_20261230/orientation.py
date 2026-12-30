
import itertools, numpy as np
from functools import reduce
from scipy.linalg import null_space
I=np.eye(2); X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
G=[np.kron(X,I),np.kron(Y,I),np.kron(Z,X),np.kron(Z,Y)]
K=reduce(np.matmul,G)
kron=lambda a:reduce(np.kron,a)
op=lambda inds: kron([inds.get(i,np.eye(4)) for i in range(4)])
A=np.zeros((256,256),complex)
for p in itertools.permutations(range(4)):
 s=(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
 A+=s*op(dict(enumerate(G[j] for j in p)))
J=kron([G[0]]*4)
L=[sum(op({i:1j*G[a]@G[b]}) for i in range(4)) for a,b in itertools.combinations(range(4),2)]
cas=sum(l@l for l in L)
eig,U=np.linalg.eigh(cas)
S=U[:,eig<1e-8]
print('singlet dim',len(S.T), 'A inside', np.linalg.eigvalsh(S.conj().T@A@S))
Aj=S.conj().T@A@S; Jj=S.conj().T@J@S
v,Q=np.linalg.eigh(Jj)
Pe=S@Q[:,v>0]; Po=S@Q[:,v<0]
print('parity dims',Pe.shape,Po.shape,'A²',np.linalg.eigvalsh(Pe.conj().T@A@A@Pe))


from fractions import Fraction
from scipy.linalg import expm
import json,math
Ksum=sum(op({i:K}) for i in range(4));D=16*np.eye(256)-Ksum@Ksum
ca=np.rint(cas.real).astype(np.int64); DD=np.rint(D.real).astype(np.int64); KK=np.rint((Ksum@Ksum).real).astype(np.int64);AA=np.rint(A.real).astype(np.int64)
assert np.count_nonzero(ca@DD-DD@ca)==0
def project(M,val,vals):
 P=np.eye(len(M),dtype=np.int64);d=1
 for w in vals:
  if w!=val:P=P@(M-w*np.eye(len(M),dtype=np.int64));d*=val-w
 return P,d
cvals=[0,12,16,32,36,48]; dvals=[0,12,16]
P0,ss=project(ca,0,cvals)
assert np.count_nonzero((AA@AA-12*KK)@P0)==0
assert np.count_nonzero(ca@P0)==0
blocks=[];labels=[];dims=[];energies=[];nums=[];dens=[]
for c in cvals:
 P,pc=project(ca,c,cvals)
 for d in dvals:
  R,pr=project(DD,d,dvals); B=P@R; den=pc*pr;n=int(np.trace(B)//den)
  assert np.trace(B)==n*den
  if n:
   assert np.count_nonzero((ca-c*np.eye(256,dtype=np.int64))@B)==0
   assert np.count_nonzero((DD-d*np.eye(256,dtype=np.int64))@B)==0
   if den<0:B=-B;den=-den
   factor=math.gcd(den,int(np.gcd.reduce(B.ravel())))
   B=B//factor;den//=factor
   assert np.count_nonzero(B@B-den*B)==0
   nums.append(B);dens.append(den);blocks.append(B/den)
   labels.append((c,d));dims.append(n);energies.append(c+d)
assert sum(dims)==256; assert np.allclose(sum(blocks),np.eye(256))
print('projector denominators',dens)
# Integer gamma conjugation by signed monomial matrix: no floating-point multiplication.
actions=[]
for i in range(4):
 for g in G:
  M=op({i:g}); perm=np.argmax(abs(M),axis=1); phase=M[np.arange(256),perm]
  if np.max(abs(phase.imag))>0: phase=(phase/1j).real
  else:phase=phase.real
  actions.append((perm,phase.astype(np.int64)))
rates=np.empty((len(labels),len(labels)),dtype=object)
for b,B in enumerate(nums):
 T=sum(s[:,None]*s[None,:]*B[np.ix_(p,p)] for p,s in actions)
 # T/dens[b] is exact sum of conjugated projectors. Its block coefficients:
 coeff=[]
 for a,P in enumerate(nums):
  coeff.append(Fraction(int(np.sum(P*T.T)),dens[a]*dens[b]*dims[a]))
  rates[b,a]=coeff[-1]
 common=math.lcm(dens[b],*[d*co.denominator for d,co in zip(dens,coeff)])
 rhs=sum((co.numerator*(common//(co.denominator*d)))*P for co,P,d in zip(coeff,nums,dens))
 assert np.count_nonzero(T*(common//dens[b])-rhs)==0
for a in range(len(labels)):
 assert sum(rates[:,a])==16 and rates[a,a]==0
 for b in range(len(labels)):assert dims[a]*rates[b,a]==dims[b]*rates[a,b]

print('exact rates',rates)
from scipy.sparse import csr_matrix
def family_rates(ops):
 # all ops are Hermitian with Gaussian integer entries. Each returned image is exact.
 mats=[(csr_matrix(np.rint(m.real).astype(np.int64)),csr_matrix(np.rint(m.imag).astype(np.int64))) for m in ops]
 out=np.empty_like(rates)
 for b,B in enumerate(nums):
  T=sum((r@B)@r.toarray()-(i@B)@i.toarray() for r,i in mats)
  # imaginary cross terms cancel in each family; verify
  Ti=sum((r@B)@i.toarray()+(i@B)@r.toarray() for r,i in mats)
  assert np.count_nonzero(Ti)==0
  coeff=[Fraction(int(np.sum(P*T.T)),dens[a]*dens[b]*dims[a]) for a,P in enumerate(nums)]
  common=math.lcm(dens[b],*[d*co.denominator for d,co in zip(dens,coeff)])
  rhs=sum((co.numerator*(common//(co.denominator*d)))*P for co,P,d in zip(coeff,nums,dens))
  assert np.count_nonzero(T*(common//dens[b])-rhs)==0
  out[b,:]=coeff
 for a in range(len(labels)):
  for b in range(len(labels)):assert dims[a]*out[b,a]==dims[b]*out[a,b]
 return out
biv=family_rates([op({i:1j*G[a]@G[b]}) for i in range(4) for a,b in itertools.combinations(range(4),2)])
pairs=family_rates([sum(op({i:g,j:g}) for g in G) for i,j in itertools.combinations(range(4),2)])
print('biv rates',biv)
print('pair rates',pairs)
old_rates=rates.copy(); new_rates=rates+biv+pairs

def bath(beta,rr):
 e=np.array(energies); d=np.array(dims)
 L=np.array(rr,float)*np.exp(-beta*np.maximum(e[:,None]-e[None,:],0))
 L-=np.diag(np.sum(L,axis=0));weights=d*np.exp(-beta*e);weights/=sum(weights)
 assert np.linalg.norm(L@weights)<1e-12
 # Reversible generator similarity
 s=np.sqrt(weights); M=L*s[None,:]/s[:,None]
 assert np.linalg.norm(M-M.T)<1e-12
 gap=-np.linalg.eigvalsh(M)[-2]
 # initial all maximally mixed; exact block probabilities
 times=[0.,.25,1.,4.,16.]
 y0=d/256
 p=[float((expm(t*L)@y0)[0]) for t in times]
 # energy & entropy balance initial state to Gibbs, unitless kB
 Hnew=float(weights@e); Snew=float(-sum(weights*np.log(weights/d)))
 Eold=float(y0@e); Sold=math.log(256)
 return {'beta':beta,'ground_weight':float(weights[0]),'population_gap':float(gap),'time_samples':times,'ground_trajectories':p,
 'heat_to_bath':Eold-Hnew,'system_entropy_reduction':Sold-Snew,'total_entropy_production':beta*(Eold-Hnew)-(Sold-Snew)}
out={'joint_labels':labels,'joint_dimensions':dims,'energy_levels':energies,'projector_denominators':dens,'exact_gamma_rates':[[str(x) for x in row] for row in rates],
'bath':[bath(b,rates) for b in [0,.1,.2,.3,.5,1.]],'enhanced_bath':[bath(b,new_rates) for b in [0,.1,.2,.3,.5,1.,2.]],'bivector_rates':[[str(x) for x in row] for row in biv],'pair_rates':[[str(x) for x in row] for row in pairs],'unconditioned_entropy_floor':math.log(4)}

import sympy as sy
z=sy.symbols('z')
g=sy.Matrix([[sy.Rational(str(x)) for x in row] for row in new_rates])
for i in range(8):
 for j in range(8):
  if energies[i]>energies[j]:g[i,j]=0
for j in range(8):g[j,j]-=sum(g[:,j])
char=g.charpoly(z).as_expr().factor()
expected=z*(z+32)*(2*z+11)*(3*z+16)*(3*z+92)*(z**3+76*z*z+1784*z+12480)/18
assert sy.expand(char-expected)==0
out['enhanced_zero_temperature_charpoly']=str(char)
out['enhanced_zero_temperature_gap']='16/3'
out['gamma_only_activation_prefactor']=float((272-16*np.sqrt(157))/33)
print(json.dumps(out,indent=2))

