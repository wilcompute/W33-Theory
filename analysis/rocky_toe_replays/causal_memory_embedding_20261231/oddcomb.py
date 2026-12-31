"""Causal odd-parity two-step qutrit comb: minimal coherent memory restore."""
import json,numpy as np, sympy as sy
I=np.eye(3);P=np.diag([1,1,-1]); Z=np.diag([1,1,1]); d=3
# first outgoing system x, retained memory m, input i
V1=np.zeros((3,2,3))
V1[2,0,0]=V1[2,1,1]=V1[0,0,2]=1
# second outgoing system y, final environment e, fresh system input j, first memory m
V2=np.zeros((3,4,3,2))
V2[0,0,2,0]=V2[1,0,2,1]=V2[2,0,0,0]=1
V2[2,1,0,1]=V2[2,2,1,0]=V2[2,3,1,1]=1
assert np.array_equal(V1.reshape(6,3).T@V1.reshape(6,3),I)
assert np.array_equal(V2.reshape(12,6).T@V2.reshape(12,6),np.eye(6))
assert np.max(abs(np.einsum('oa,ami,ij->omj',P,V1,P)+V1))==0
assert np.max(abs(np.einsum('oa,aeim,ij->oejm',P,V2,P)+V2))==0
# normalized comb ordered O1,I1,O2,I2. Each env label is a Kraus vector.
K=np.einsum('ami,bejm->eaibj',V1,V2).reshape(4,81)
J=K.T@K/9
J1=V1.transpose(1,0,2).reshape(2,9);J1=J1.T@J1/3
red=np.trace(J.reshape(9,3,3,9,3,3),axis1=1,axis2=4).reshape(27,27)
assert np.allclose(red,np.kron(J1,I)/3)
PP=np.diag(np.kron(P,P)); support=PP==-1
both=np.kron(support,support);assert np.max(abs(J[~both,:]))==0
# Interventions represented by a list of Kraus matrices A[j,o1].
def compose(As):
    return [np.einsum('bejm,ja,ami->bei',V2,A,V1)[:,e,:] for A in As for e in range(4)]
def fidelity(k):return sum(abs(np.trace(a))**2/9 for a in k)
def tp(k): return np.max(abs(sum(a.conj().T@a for a in k)-I))
def ch(k):return sum(np.outer(a.ravel(),a.ravel().conj()) for a in k)/3
k=compose([I]);assert tp(k)==0;assert np.max(abs(ch(k)-np.outer(I.ravel(),I.ravel())/3))==0
dephase=compose([(I+P)/2,(I-P)/2]);di=fidelity(dephase);assert abs(di-5/9)<1e-12
replace=compose([np.outer(I[:,2],I[:,j]) for j in range(3)]);f=fidelity(replace);assert abs(f-4/9)<1e-12 and tp(replace)==0
replace_plus=compose([np.outer(I[:,0],I[:,j]) for j in range(3)])
assert abs(fidelity(replace_plus)-1/9)<1e-12
# After causal break, the output/reference Choi still has genuine quantum entanglement.
cb=ch(replace); cbpt=cb.reshape(3,3,3,3).transpose(2,1,0,3).reshape(9,9); cbneg=float(-np.linalg.eigvalsh(cbpt)[np.linalg.eigvalsh(cbpt)<-1e-12].sum()); assert abs(cbneg-1/3)<1e-12
# Compare exact memoryless saturator.
Ks=V1.transpose(1,0,2)
ks=[b@a for a in Ks for b in Ks];sat=fidelity(ks);assert abs(sat-4/9)<1e-12
# All parity-exchange memoryless channels sampled from two independent isometries.
rng=np.random.default_rng(331)
def odd_channel(m=4):
    a=rng.normal(size=(2*m,1))+1j*rng.normal(size=(2*m,1));a=np.linalg.qr(a)[0].reshape(m,2)
    b=rng.normal(size=(m,2))+1j*rng.normal(size=(m,2));b=np.linalg.qr(b)[0]
    out=np.zeros((m,3,3),complex);out[:,:2,2]=a;out[:,2,:2]=b;return out
max_mem=0
for _ in range(160):
    a,b=odd_channel(),odd_channel();ks=[y@x for x in a for y in b]
    assert tp(ks)<1e-12
    max_mem=max(max_mem,float(fidelity(ks)))
    assert fidelity(ks)<=4/9+1e-12
# Conditional pure state protection across memory: 3-input Choi after first step pure, two-step transfer exact.
pt=J.reshape(9,9,9,9).transpose(2,1,0,3).reshape(81,81)
eval=np.linalg.eigvalsh(pt); neg=float(-eval[eval< -1e-12].sum())
# exact integer partial transpose spectrum
M=np.rint(pt*9).astype(int);ids=np.flatnonzero(np.any(M,axis=1));x=sy.Symbol("lambda");cp=sy.factor(sy.Matrix(M[np.ix_(ids,ids)]).charpoly(x).as_expr()*x**(81-len(ids)));assert cp==x**74*(x-4)*(x-2)*(x-1)**2*(x**3-x**2-4*x+2)
# exact spectrum from integer Gram: rank4, diagonal overlaps
G=K@K.T
print(json.dumps(dict(comb_rank=int(np.linalg.matrix_rank(J)),comb_kraus_gram=G.tolist(),comb_prefix_rank=int(np.linalg.matrix_rank(J1)),comb_causality_residual=float(np.max(abs(red-np.kron(J1,I)/3))),partial_transpose_9J_charpoly=str(cp),comb_temporal_negativity=neg,comb_log_negativity=float(np.log2(1+2*neg)),identity_intervention_fidelity=fidelity(k),parity_dephase_fidelity=di,causal_break_retained_choi_negativity=cbneg,causal_break_odd_replacement_fidelity=f,causal_break_even_replacement_fidelity=fidelity(replace_plus),memoryless_saturator_fidelity=sat,max_random_memoryless_fidelity=max_mem,random_tests=160,retained_memory_dimension=2,final_environment_dimension=4),indent=2))
